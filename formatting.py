import subprocess
import tempfile
from pathlib import Path
from PIL import Image
from functools import lru_cache




@lru_cache(maxsize=256)
def render_latex(latex, dpi=200):
    document = r"""
\documentclass[border=2pt]{standalone}
\usepackage{amsmath}
\usepackage{xcolor}
\usepackage{fix-cm}
\begin{document}
\fontsize{24}{23}\selectfont
\(
%s
\)
\end{document}
""" % latex

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)

        tex_file = tmp / "expression.tex"
        tex_file.write_text(document)

        subprocess.run(
            [
                "pdflatex",
                "-interaction=nonstopmode",
                "-halt-on-error",
                "-output-directory", str(tmp),
                str(tex_file)
            ],
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )

        subprocess.run(
            [
                "pdftocairo",
                "-png",
                "-transp",
                "-singlefile",
                "-r", str(dpi),
                str(tmp / "expression.pdf"),
                str(tmp / "expression")
            ],
            check=True
        )

        return Image.open(tmp / "expression.png").convert("RGBA").copy()