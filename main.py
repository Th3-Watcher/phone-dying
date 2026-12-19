"""Entry: one comedy line, make.fun competition entry."""
import os
from pathlib import Path
LINE = """You have watched my battery drop from 40 to 2 percent for three hours. We both knew this ending. Do not act surprised."""
out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE, encoding="utf-8")
