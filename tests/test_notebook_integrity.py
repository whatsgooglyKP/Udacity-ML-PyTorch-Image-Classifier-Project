"""Verify CIFAR-10 notebook structure, reproducibility seed, and reported metrics."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
NB_PATH = ROOT / "CIFAR-10_Image_Classifier-STARTER.ipynb"


class TestNotebookIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nb = json.loads(NB_PATH.read_text(encoding="utf-8"))
        cls.all_source = "\n".join(
            "".join(c.get("source", [])) for c in cls.nb.get("cells", [])
        )
        outputs = []
        for c in cls.nb.get("cells", []):
            for o in c.get("outputs", []):
                outputs.append("".join(o.get("text", [])))
                data = o.get("data", {})
                if "text/plain" in data:
                    outputs.append("".join(data["text/plain"]))
        cls.all_outputs = "\n".join(outputs)

    def test_notebook_has_cells_and_reproducibility_seed(self):
        self.assertGreater(len(self.nb.get("cells", [])), 10)
        self.assertIn("SEED = 42", self.all_source)

    def test_reported_metrics_match_executed_outputs(self):
        self.assertIn("88.40%", self.all_outputs)
        self.assertIn("88.98%", self.all_outputs)

    def test_readme_has_no_local_workspace_paths(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("/workspace/", readme)
        self.assertNotIn("On this box", readme)


if __name__ == "__main__":
    unittest.main()
