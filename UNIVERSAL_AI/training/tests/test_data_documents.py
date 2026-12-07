import unittest
import torch
from training.data import split_document_corpus

class DocumentSplitTests(unittest.TestCase):
    def test_document_partitions_are_separate_and_fingerprinted(self):
        train_docs = [b"train alpha unique", b"train beta unique"]
        validation_docs = [b"validation gamma unique"]
        first = split_document_corpus(train_docs, validation_docs)
        second = split_document_corpus(train_docs, validation_docs)
        self.assertTrue(torch.equal(first.train, second.train))
        self.assertTrue(torch.equal(first.validation, second.validation))
        self.assertEqual(first.sha256, second.sha256)
        self.assertNotIn(b"validation", bytes(first.train.tolist()))
        self.assertNotIn(b"train alpha", bytes(first.validation.tolist()))

    def test_rejects_missing_partition_and_empty_documents(self):
        with self.assertRaises(ValueError):
            split_document_corpus([b"only train"], [])
        with self.assertRaises(ValueError):
            split_document_corpus([b"train", b""], [b"validation"])

if __name__ == "__main__":
    unittest.main()
