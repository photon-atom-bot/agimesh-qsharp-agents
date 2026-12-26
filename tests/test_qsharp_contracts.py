from pathlib import Path
import unittest
ROOT = Path(__file__).resolve().parents[1] / "upstream/AGIMesh.QSharp/Agents"
class QSharpContractTests(unittest.TestCase):
    def test_readiness_thresholds_are_explicit(self):
        text = (ROOT / "AgentReadiness.qs").read_text(encoding="utf-8")
        self.assertIn("reasoning >= 70.0", text)
        self.assertIn("memory >= 70.0", text)
    def test_rag_requires_indexed_and_searchable(self):
        text = (ROOT / "RagCompatibility.qs").read_text(encoding="utf-8")
        self.assertIn("indexed", text.lower())
        self.assertIn("searchable", text.lower())
        self.assertIn("and", text)
    def test_expected_source_set_is_complete(self):
        self.assertEqual(len(list(ROOT.glob("*.qs"))), 6)
        self.assertTrue((ROOT / "ConsensusAgent.qs").is_file())
if __name__ == "__main__": unittest.main()
