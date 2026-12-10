"""Inference contract tests without downloading or opening model weights."""
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

import numpy as np

from semantic_db.minilm_encoder import MiniLMEncoder


def fake_encoding(ids, mask=None):
    return SimpleNamespace(ids=ids, attention_mask=mask or [1] * len(ids),
                           type_ids=[0] * len(ids))


def mock_encoder(encodings=None):
    encoder = MiniLMEncoder.__new__(MiniLMEncoder)
    encoder.dimensions = 384
    encoder.max_tokens = 128
    encoder.pad_id = 1
    encoder.input_names = {"input_ids", "attention_mask"}
    encoder.tokenizer = Mock()
    encoder.tokenizer.encode_batch.return_value = encodings or [fake_encoding([0, 4, 2])]
    encoder.session = Mock()
    return encoder


class MiniLMEncoderTests(unittest.TestCase):
    def test_query_preserves_language_and_has_no_prefix(self):
        encoder = mock_encoder()
        vector = np.ones((1, 384), dtype=np.float32)
        encoder.encode = Mock(return_value=vector)
        np.testing.assert_array_equal(encoder.encode_query("  铝合金 heat treatment  "),
                                      vector[0])
        encoder.encode.assert_called_once_with(["铝合金 heat treatment"])

    def test_empty_query_rejected(self):
        with self.assertRaisesRegex(ValueError, "查询不能为空"):
            mock_encoder().encode_query(" \n\t ")

    def test_over_budget_raises_before_inference(self):
        encoder = mock_encoder([fake_encoding(list(range(129)))])
        with self.assertRaisesRegex(ValueError, "128 token"):
            encoder.encode(["long text"])
        encoder.session.run.assert_not_called()
        encoder.tokenizer.encode_batch.assert_called_once_with(
            ["long text"], add_special_tokens=True)

    def test_masked_mean_ignores_padding_and_l2_normalizes(self):
        encoder = mock_encoder([fake_encoding([0, 2]), fake_encoding([0, 4, 2])])
        hidden = np.zeros((2, 3, 384), dtype=np.float32)
        hidden[0, 0, :2] = [2, 0]
        hidden[0, 1, :2] = [0, 2]
        hidden[0, 2, :] = 1e6  # Padding must not affect the embedding.
        hidden[1, :, 2] = 3
        encoder.session.run.return_value = [hidden]
        vectors = encoder.encode(["中文", "English"])
        self.assertEqual(vectors.shape, (2, 384))
        self.assertEqual(vectors.dtype, np.float32)
        np.testing.assert_allclose(vectors[0, :2], [2 ** -0.5, 2 ** -0.5])
        np.testing.assert_array_equal(vectors[0, 2:], np.zeros(382))
        self.assertEqual(vectors[1, 2], 1)
        np.testing.assert_allclose(np.linalg.norm(vectors, axis=1), [1, 1])
        feed = encoder.session.run.call_args.args[1]
        np.testing.assert_array_equal(feed["attention_mask"], [[1, 1, 0], [1, 1, 1]])
        self.assertNotIn("token_type_ids", feed)

    def test_nonfinite_vectors_are_rejected(self):
        encoder = mock_encoder()
        encoder.session.run.return_value = [np.full((1, 3, 384), np.nan)]
        with self.assertRaisesRegex(ValueError, "无效向量"):
            encoder.encode(["a"])

    def test_empty_input_and_invalid_batch_size(self):
        encoder = mock_encoder()
        self.assertEqual(encoder.encode([]).shape, (0, 384))
        encoder.session.run.assert_not_called()
        with self.assertRaises(ValueError):
            encoder.encode(["a"], batch_size=0)

    def test_token_count_includes_special_tokens(self):
        encoder = mock_encoder()
        encoder.tokenizer.encode.return_value = fake_encoding([0, 4, 2])
        self.assertEqual(encoder.token_count("中文"), 3)
        encoder.tokenizer.encode.assert_called_once_with("中文", add_special_tokens=True)


if __name__ == "__main__":
    unittest.main()
