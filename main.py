# Restart Required — honest one-liner (G2, 179 chars)
import os

LINE = "Restart required. Your 40 tabs are unsaved, your document is 'Untitled (47)', and your deadline is in 20 minutes. The update has no 'Remind me later' button, because later is now."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
