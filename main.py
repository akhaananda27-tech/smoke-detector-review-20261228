import os
from pathlib import Path

text = (Path(__file__).parent / "entry.txt").read_text(encoding="utf-8").strip()
output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(text + "\n", encoding="utf-8")
print(text)
