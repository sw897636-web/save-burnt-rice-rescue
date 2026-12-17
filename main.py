import os
from pathlib import Path

TEXT = (
    "1. Off the burner, lid off, don't stir: that spreads the burn.\n"
    "2. Spoon pale top rice shallowly into a bowl, stopping well above the scorch; leave dark bits behind, don't pack down.\n"
    "3. Lay a bread slice on top, cover 5 minutes to absorb the burnt smell, discard, fluff gently."
)

out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(TEXT, encoding="utf-8")
