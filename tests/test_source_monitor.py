import json
import sys
import tempfile
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import knowledge_refresh

class SourceMonitorTests(unittest.TestCase):
    def test_visible_text_skips_script_and_style(self):
        parser = knowledge_refresh.VisibleText()
        parser.feed("<html><head><title>Title</title><style>hidden</style></head><body>Visible<script>secret</script></body></html>")
        self.assertIn("Visible", " ".join(parser.parts))
        self.assertNotIn("secret", " ".join(parser.parts))
        self.assertNotIn("hidden", " ".join(parser.parts))

if __name__ == "__main__":
    unittest.main()
