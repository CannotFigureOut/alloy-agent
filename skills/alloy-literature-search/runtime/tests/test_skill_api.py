"""The skill returns ranked quotations and never performs answer generation."""
import copy
import hashlib
import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock,patch

from semantic_db import skill_api

ROOT=Path(__file__).resolve().parents[1]


def response(mode='rerank'):
    text='Original source with numbers, not an interpreted answer.\n'
    hit={'score':7.5 if mode=='rerank' else .8,'score_type':'reranker_logit' if mode=='rerank' else 'cosine',
         'embedding_score':.8,'rerank_score':7.5 if mode=='rerank' else None,
         'paper_id':'P006','title':'Source title','language':'en','text':text,
         'chunk_id':'chunk-1','citation':'P006 · Source title · PDF物理页码1',
         'source_path':'sources/P006.md','source_sha256':'a'*64,'start_char':10,'end_char':10+len(text),
         'start_line':2,'end_line':2,'text_sha256':hashlib.sha256(text.encode()).hexdigest(),
         'pdf_page_start':1,'pdf_page_end':1,'quality_notes':['Review units.'],
         'document_metadata':{'metadata_status':'unreviewed_import'}}
    return {'query':'test question','model_id':'test','score_type':hit['score_type'],'language_filter':None,
            'retrieval':{'mode':mode},'evidence':[hit]}


class SkillApiTests(unittest.TestCase):
    def tearDown(self):
        skill_api._engine.cache_clear()

    def test_projection_preserves_quotes_and_exposes_distinct_scores(self):
        raw=response();original=copy.deepcopy(raw)
        result=skill_api.project_evidence(raw,top_k=5,paper_id=None)
        self.assertEqual(result['status'],'ok')
        self.assertEqual(result['evidence'][0]['text'],raw['evidence'][0]['text'])
        self.assertEqual(result['evidence'][0]['score'],7.5)
        self.assertEqual(result['evidence'][0]['similarity_score'],.8)
        self.assertEqual(result['data']['ranking']['primary_score_type'],'reranker_logit')
        self.assertEqual(result['evidence'][0]['quality_notes'],['Review units.'])
        self.assertNotIn('answer',result)
        self.assertNotIn('summary',result)
        self.assertNotIn('document_metadata',result['evidence'][0])
        self.assertEqual(raw,original)

    def test_invalid_input_does_not_load_models(self):
        with patch.object(skill_api,'_engine') as engine:
            for args in [dict(query=' '),dict(query='q',top_k=True),dict(query='q',top_k=21),
                         dict(query='q',language='auto'),dict(query='q',mode='llm')]:
                with self.assertRaises(ValueError):skill_api.search(**args)
            engine.assert_not_called()

    def test_model_reuse_does_not_introduce_answer_step(self):
        kb=Mock()
        kb.search.return_value=response()
        with patch.object(skill_api,'SemanticKnowledgeBase',return_value=kb) as constructor:
            for _ in range(2):
                result=skill_api.search('test question',top_k=3)
                self.assertEqual(result['evidence'][0]['rank'],1)
            constructor.assert_called_once_with(retrieval_mode='rerank')
            self.assertEqual(kb.search.call_count,2)

    def test_rejects_unsorted_engine_output(self):
        raw=response()
        raw['evidence'].append(dict(raw['evidence'][0],score=9))
        with self.assertRaises(RuntimeError):skill_api.project_evidence(raw,top_k=5,paper_id=None)

    def test_empty_evidence_stays_empty(self):
        raw=response();raw['evidence']=[]
        result=skill_api.project_evidence(raw,top_k=5,paper_id=None)
        self.assertEqual(result['evidence'],[])
        self.assertEqual(result['data']['result_count'],0)


class PortableSkillTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path=ROOT.parent/'alloy_literature_search.py'
        spec=importlib.util.spec_from_file_location('portable_test_skill',path)
        cls.module=importlib.util.module_from_spec(spec);spec.loader.exec_module(cls.module)

    def test_exactly_one_retrieval_tool_is_exposed(self):
        tools=self.module.get_tools()
        self.assertEqual([fn.__name__ for fn in tools],['search_alloy_literature'])
        self.assertEqual(self.module.TOOL_SPECS[0]['parameters']['required'],['query'])

    def test_host_cannot_inject_script_or_database_paths_via_payload(self):
        for key in ('library_root','python','script','db_path','api_key'):
            with self.assertRaises(ValueError):
                self.module.validate_payload({'query':'q',key:'arbitrary'})

    def test_validation_error_is_structured_without_resolving_backend(self):
        with patch.object(self.module,'resolve_library') as resolve:
            result=self.module.search_alloy_literature(' ',top_k=0)
            self.assertEqual(result['status'],'error')
            self.assertEqual(result['evidence'],[])
            resolve.assert_not_called()

    def test_framework_adapter_maps_message_without_rewriting_it(self):
        import asyncio
        result={'status':'ok','evidence':[]}
        with patch.object(self.module,'search_alloy_literature',return_value=result) as search:
            actual=asyncio.run(self.module.handle({'message':'原始query','scenario':'other',
                                                  'goals':{'target':100},'round':1,'previous':[]}))
            self.assertEqual(actual,result)
            search.assert_called_once_with(query='原始query',top_k=5,language=None,paper_id=None,mode='rerank')

    def test_framework_error_fails_stage_instead_of_marking_it_complete(self):
        import asyncio
        error=self.module.error_result(FileNotFoundError('missing local database'))
        with patch.object(self.module,'search_alloy_literature',return_value=error):
            with self.assertRaisesRegex(RuntimeError,'FileNotFoundError'):
                asyncio.run(self.module.handle({'query':'q'}))

    def test_framework_invalid_payload_does_not_start_retrieval(self):
        import asyncio
        with patch.object(self.module,'search_alloy_literature') as search:
            for payload in (None,{'query':' '},{'query':'q','script':'anything'}):
                with self.assertRaises(ValueError):
                    asyncio.run(self.module.handle(payload))
            search.assert_not_called()

    def test_bundled_runtime_takes_priority_over_ancestor_library(self):
        import os
        from tempfile import TemporaryDirectory
        with TemporaryDirectory(prefix='alloy skill 中文 ') as temporary:
            parent=Path(temporary)
            folder=parent/'skills/alloy-literature-search'
            bundled=folder/'runtime'
            external=parent/'alloy-literature-semantic-db'
            for root in (bundled,external):
                (root/'semantic_db').mkdir(parents=True)
                (root/'data').mkdir()
                (root/'semantic_db/skill_api.py').touch()
                (root/'data/alloy_literature.sqlite').touch()
            with patch.object(self.module,'SKILL_DIR',folder),patch.object(self.module,'_settings',return_value={}),patch.dict(os.environ,{},clear=True):
                self.assertEqual(self.module.resolve_library(),bundled.resolve())

    def test_incomplete_bundle_does_not_silently_use_another_library(self):
        import os
        from tempfile import TemporaryDirectory
        with TemporaryDirectory() as temporary:
            parent=Path(temporary)
            folder=parent/'skills/alloy-literature-search'
            (folder/'runtime').mkdir(parents=True)
            external=parent/'alloy-literature-semantic-db'
            (external/'semantic_db').mkdir(parents=True)
            (external/'data').mkdir()
            (external/'semantic_db/skill_api.py').touch()
            (external/'data/alloy_literature.sqlite').touch()
            with patch.object(self.module,'SKILL_DIR',folder),patch.object(self.module,'_settings',return_value={}),patch.dict(os.environ,{},clear=True):
                with self.assertRaisesRegex(FileNotFoundError,'runtime'):
                    self.module.resolve_library()

    def test_lfs_pointer_runtime_returns_actionable_error(self):
        from tempfile import TemporaryDirectory
        pointer=('version https://git-lfs.github.com/spec/v1\n'
                 'oid sha256:0123456789abcdef\n'
                 'size 210333696\n')
        with TemporaryDirectory() as temporary:
            root=Path(temporary)
            (root/'data').mkdir()
            (root/'data/alloy_literature.sqlite').write_text(pointer,encoding='utf-8')
            issues=self.module.runtime_issues(root)
            self.assertTrue(any('Git LFS' in issue for issue in issues))
            with patch.object(self.module,'resolve_library',return_value=root):
                result=self.module.search_alloy_literature('query')
            self.assertEqual(result['status'],'error')
            self.assertIn('git lfs pull',result['error']['message'])
            self.assertIn('alloy_literature.sqlite',result['error']['message'])


if __name__=='__main__':
    unittest.main()
