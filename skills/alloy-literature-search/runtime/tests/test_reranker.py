from types import SimpleNamespace
import unittest
from unittest.mock import Mock

import numpy as np

from semantic_db.reranker import PassageReranker


def encoding(ids):
    return SimpleNamespace(ids=ids,attention_mask=[1]*len(ids),type_ids=[0]*len(ids))


class RerankerTests(unittest.TestCase):
    def model(self, pairs=None):
        model=PassageReranker.__new__(PassageReranker)
        model.max_tokens=512
        model.pad_id=1
        model.input_names={'input_ids','attention_mask'}
        model.tokenizer=Mock()
        model.tokenizer.encode_batch.return_value=pairs or [encoding([0,4,2])]
        model.session=Mock()
        return model

    def test_question_and_passage_are_a_pair_not_independent_vectors(self):
        model=self.model([encoding([0,3,2]),encoding([0,4,5,2])])
        model.session.run.return_value=[np.array([[2.5],[-3.2]])]
        result=model.score('中文问题',['English evidence','中文干扰'])
        model.tokenizer.encode_batch.assert_called_once_with(
            [('中文问题','English evidence'),('中文问题','中文干扰')],add_special_tokens=True)
        np.testing.assert_allclose(result,[2.5,-3.2])
        feed=model.session.run.call_args.args[1]
        np.testing.assert_array_equal(feed['attention_mask'],[[1,1,1,0],[1,1,1,1]])
        self.assertNotIn('token_type_ids',feed)

    def test_over_budget_fails_before_inference(self):
        model=self.model([encoding(list(range(513)))])
        with self.assertRaisesRegex(ValueError,'512 token'):
            model.score('q',['long'])
        model.session.run.assert_not_called()

    def test_invalid_logits_rejected(self):
        for values in (np.array([[np.nan]]),np.array([[1.,2.]])):
            model=self.model()
            model.session.run.return_value=[values]
            with self.assertRaises(ValueError):
                model.score('q',['p'])

    def test_empty_cases(self):
        model=self.model()
        self.assertEqual(model.score('q',[]).shape,(0,))
        with self.assertRaises(ValueError):model.score(' ',['p'])
        with self.assertRaises(ValueError):model.score('q',['p'],batch_size=0)


if __name__=='__main__':
    unittest.main()
