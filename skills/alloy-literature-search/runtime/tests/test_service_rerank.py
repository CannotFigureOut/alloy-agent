"""End-to-end ranking/provenance contracts with deterministic local scorers."""
import hashlib
from pathlib import Path
import tempfile
import unittest
from unittest.mock import Mock

from semantic_db.service import SemanticKnowledgeBase
from semantic_db.store import SemanticStore


class FakeReranker:
    max_tokens=1000

    def pair_token_count(self,query,passage):
        return len(query)+len(passage)

    def score(self,query,passages):
        return [5.0 if 'speed = 4' in passage else -2.0 for passage in passages]

    def metadata(self):
        return {'model_id':'fake-relevance'}


class RerankServiceTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory()
        self.path=Path(self.temp.name)/'test.sqlite'
        with SemanticStore(self.path) as store:
            store.register_model({'model_id':'test','dimensions':2})
            for pid,lang,title,text,vec in (
                ('ZH','zh','6061铝合金连接','泛相关的中文连接参数，不是所需工艺。\n',[1.,0.]),
                ('EN','en','AA6063-T6 friction stir welding','The best parameters: speed = 4 m/min; rotation = 3500 rpm.\n',[0.,1.])):
                meta={'paper_id':pid,'language':lang,'title':title,'source_path':pid+'.md',
                      'quality_notes':['Check the source'],'authors':None,'year':None}
                if lang=='en':
                    meta.update(original_pdf_path='original.pdf',page_map=[{'page_number':1,'start_char':0,'end_char':len(text)}])
                store.upsert_document(meta,text,hashlib.sha256(text.encode()).hexdigest())
                store.put_chunks(pid,[{'chunk_index':0,'text':text,'embedding_text':text,
                    'start_char':0,'end_char':len(text),'start_line':1,'end_line':1,
                    'token_count':10}])
                store.put_embeddings(pid,'test',[vec])
        self.kb=SemanticKnowledgeBase.__new__(SemanticKnowledgeBase)
        self.kb.db_path=self.path
        self.kb.encoder=Mock()
        self.kb.encoder.metadata.return_value={'model_id':'test'}
        self.kb.encoder.encode_query.return_value=[1.,0.]
        self.kb.retrieval_mode='rerank'
        self.kb._candidate_index=None
        self.kb._reranker=FakeReranker()

    def tearDown(self):
        self.temp.cleanup()

    def test_cross_language_answer_can_outrank_higher_cosine(self):
        response=self.kb.search('AA6063-T6铝板的焊接参数？',top_k=2)
        hits=response['evidence']
        self.assertEqual([h['paper_id'] for h in hits],['EN','ZH'])
        self.assertLess(hits[0]['embedding_score'],hits[1]['embedding_score'])
        self.assertEqual(hits[0]['score_type'],'reranker_logit')
        self.assertIn('PDF物理页码1',hits[0]['citation'])
        self.assertEqual(hits[0]['text_sha256'],hashlib.sha256(hits[0]['text'].encode()).hexdigest())
        self.assertEqual(hits[0]['quality_notes'],['Check the source'])
        self.assertEqual(response['retrieval']['score_type'],'reranker_logit')
        self.assertNotIn('reranker_text',hits[0])

    def test_filters_apply_before_and_after_reranking(self):
        self.assertEqual([h['paper_id'] for h in self.kb.search('参数',language='zh')['evidence']],['ZH'])
        self.assertEqual(self.kb.search('参数',paper_id='EN',language='zh')['evidence'],[])

    def test_dense_mode_is_available_for_comparison(self):
        self.kb.retrieval_mode='dense'
        hits=self.kb.search('参数')['evidence']
        self.assertEqual(hits[0]['paper_id'],'ZH')

    def test_invalid_limit_fails_before_model_inference(self):
        for k in (0,True,101):
            with self.assertRaises(ValueError):self.kb.search('参数',top_k=k)
        self.kb.encoder.encode_query.assert_not_called()


if __name__=='__main__':
    unittest.main()
