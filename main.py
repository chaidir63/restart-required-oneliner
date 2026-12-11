# Restart Required — honest one-liner (G2, 179 chars)
from pathlib import Path
Path("/output").mkdir(parents=True, exist_ok=True)
Path("/output/entry.txt").write_text("Restart required. Your 40 tabs are unsaved, your document is 'Untitled (47)', and your deadline is in 20 minutes. The update has no 'Remind me later' button, because later is now.", encoding="utf-8")
# entry: exactly one line, 179 chars
