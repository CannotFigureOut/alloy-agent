import unittest

from semantic_db.evidence import evidence_window, select_distinct_windows


class PairBudget:
    max_tokens=1000

    def pair_token_count(self,query,passage):
        return len(query)+len(passage)


class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.source='第一段\n\nSecond paragraph with 3500 rpm.\n\n结论\n'
        a=self.source.index('Second')
        b=self.source.index('结论')
        self.chunks=[{'chunk_id':str(i),'paper_id':'paper','chunk_index':i,
                      'start_char':start,'end_char':end,'text':self.source[start:end],
                      'start_line':1,'end_line':1,'pdf_page_start':99,'pdf_page_end':99}
                     for i,(start,end) in enumerate([(0,a),(a,b),(b,len(self.source))])]
        self.document={'title':'Aluminium','page_map':[
            {'page_number':1,'start_char':0,'end_char':a},
            {'page_number':2,'start_char':a,'end_char':len(self.source)}]}

    def test_window_is_exact_source_and_recomputes_lines_pages(self):
        hit=evidence_window(self.chunks[1],self.chunks,self.source,self.document,'参数',PairBudget())
        self.assertEqual(hit['text'],self.source)
        self.assertEqual(hit['start_line'],1)
        self.assertEqual(hit['end_line'],5)
        self.assertEqual((hit['pdf_page_start'],hit['pdf_page_end']),(1,2))
        self.assertEqual(hit['anchor_text'],self.chunks[1]['text'])
        self.assertEqual(hit['supporting_chunk_ids'],['0','1','2'])
        self.assertNotIn('Title:',hit['text'])

    def test_pair_budget_never_discards_the_anchor(self):
        budget=PairBudget()
        budget.max_tokens=len(self.chunks[1]['text'])+2
        hit=evidence_window(self.chunks[1],self.chunks,self.source,self.document,'q',budget)
        self.assertEqual(hit['text'],self.chunks[1]['text'])
        self.assertLessEqual(budget.pair_token_count('q',hit['reranker_text']),budget.max_tokens)

    def test_distinct_windows_keep_different_documents(self):
        hits=[{'paper_id':'one','start_char':0,'end_char':100},
              {'paper_id':'one','start_char':5,'end_char':105},
              {'paper_id':'two','start_char':0,'end_char':100},
              {'paper_id':'one','start_char':120,'end_char':200}]
        self.assertEqual(select_distinct_windows(hits,3),[hits[0],hits[2],hits[3]])

    def test_invalid_chunk_alignment_rejected(self):
        bad=dict(self.chunks[1],chunk_id='incorrect')
        with self.assertRaises(ValueError):
            evidence_window(bad,self.chunks,self.source,self.document,'q',PairBudget())


if __name__=='__main__':
    unittest.main()
