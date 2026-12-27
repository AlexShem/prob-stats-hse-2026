# Builds book/downloads/normal-table.pdf (standalone one-page Phi table). Run: uv run python scripts/normal_table_pdf.py
import pathlib, subprocess, tempfile
from scipy.stats import norm
OUT=tempfile.mkdtemp()
cols=[j/100 for j in range(10)]
rows=[i/10 for i in range(40)]
L=[r"""\documentclass[11pt,a4paper]{article}
\usepackage[margin=2cm]{geometry}
\usepackage{amsmath}
\usepackage[T1]{fontenc}
\usepackage{lmodern}
\pagestyle{empty}
\begin{document}
\begin{center}{\Large\bfseries Standard normal table}\\[3pt]
$\Phi(z)=\mathrm{P}(Z\le z)$, \ $Z\sim\mathrm{N}(0,1)$\end{center}
\vspace{4pt}
\noindent\textbf{How to use.} The table gives the area under the standard normal density to the left of $z$. The row gives $z$ to one decimal, the column adds the second decimal. Example: $\Phi(1.64)$ is in row 1.6, column 0.04, so $\Phi(1.64)=0.9495$.

\noindent For negative $z$ use the symmetry $\Phi(-z)=1-\Phi(z)$. Example: $\Phi(-1.64)=1-0.9495=0.0505$. For $\mathrm{N}(\mu,\sigma^2)$ standardise first: $\mathrm{P}(X\le x)=\Phi\!\left(\frac{x-\mu}{\sigma}\right)$.
\begin{center}\small\setlength{\tabcolsep}{4pt}
\begin{tabular}{c|"""+"c"*10+r"""}
$z$ & """+" & ".join(f"{c:.2f}" for c in cols)+r" \\ \hline"]
for i,r in enumerate(rows):
    sep=r" \\[3pt]" if i%5==4 else r" \\"
    L.append(rf"\textbf{{{r:.1f}}} & "+" & ".join(f"{norm.cdf(round(r+c,2)):.4f}" for c in cols)+sep)
L.append(r"\end{tabular}\end{center}"+"\n"+r"\end{document}")
open(OUT+"/normal-table.tex","w").write("\n".join(L))
subprocess.run(["pdflatex","-interaction=batchmode","-output-directory",OUT,OUT+"/normal-table.tex"],check=True,stdout=subprocess.DEVNULL)
dest=pathlib.Path(__file__).resolve().parent.parent/"book"/"downloads"/"normal-table.pdf"
dest.parent.mkdir(exist_ok=True)
dest.write_bytes(open(OUT+"/normal-table.pdf","rb").read())
print("wrote",dest)
