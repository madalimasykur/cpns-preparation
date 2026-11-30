#!/usr/bin/env python3
"""Convert the four TWK Markdown summary chapters to a XeLaTeX source file."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHAPTERS = ROOT / "skd-cpns-materi"


def tex_escape(value: str) -> str:
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(char, char) for char in value)


def inline(value: str) -> str:
    value = value.replace("—", "-").replace("–", "-").replace("‑", "-")
    pattern = r"\[([^\]]+)\]\(([^)]+)\)|\*\*(.+?)\*\*|`([^`]+)`"
    output = []
    end = 0
    for match in re.finditer(pattern, value):
        output.append(tex_escape(value[end : match.start()]))
        if match.group(1) is not None:
            label, url = match.group(1, 2)
            if url.startswith("https://"):
                safe_url = url.replace("%", r"\%").replace("#", r"\#")
                output.append(r"\href{" + safe_url + "}{" + tex_escape(label) + "}")
            else:
                output.append(tex_escape(label))
        elif match.group(3) is not None:
            output.append(r"\textbf{" + tex_escape(match.group(3)) + "}")
        else:
            output.append(r"\texttt{" + tex_escape(match.group(4)) + "}")
        end = match.end()
    output.append(tex_escape(value[end:]))
    return "".join(output)


HEADER = r"""\documentclass[10pt,a4paper]{article}
\usepackage[margin=18mm]{geometry}
\usepackage{fontspec}
\setmainfont{Liberation Sans}
\usepackage{longtable,array,xcolor,hyperref,fancyhdr,needspace}
\hypersetup{colorlinks=true,urlcolor=blue,linkcolor=blue,pdftitle={Ringkasan TWK: Ketatanegaraan dan Sejarah}}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.25}
\pagestyle{fancy}\fancyhf{}\fancyhead[L]{\small CPNS Preparation - TWK}\fancyfoot[R]{\thepage}
\setlength{\headheight}{15pt}\setlength{\emergencystretch}{3em}
\begin{document}
{\Huge\bfseries Ringkasan TWK}\par
{\Large Ketatanegaraan dan Sejarah Indonesia}\par
\vspace{6mm}
Lembaga negara, perjalanan pembentukan Indonesia, presiden, serta pokok wawasan kebangsaan.\par
\textbf{Bahan belajar susunan sendiri. Bukan naskah UUD, buku resmi BKN, atau prediksi soal.}\par
Disusun dari empat bab Markdown dalam folder skd-cpns-materi. Naskah sumber pasal dan peraturan tetap menjadi rujukan utama.\par
\setcounter{tocdepth}{1}\tableofcontents
"""


def render_chapter(path: Path) -> list[str]:
    lines = path.read_text(encoding="utf-8").splitlines()
    output = []
    index = 0
    while index < len(lines):
        line = lines[index]
        if not line.strip() or line.startswith("[Daftar isi]"):
            index += 1
            continue
        if line.startswith("# "):
            output.append(r"\clearpage\section{" + inline(line[2:]) + "}")
            index += 1
            continue
        if line.startswith("## "):
            following = next((item for item in lines[index + 1 :] if item.strip()), "")
            spacing = "12" if following.startswith("|") else "5"
            output.append(
                r"\Needspace{" + spacing + r"\baselineskip}\subsection{" + inline(line[3:]) + "}"
            )
            index += 1
            continue
        if line.startswith("|"):
            rows = []
            while index < len(lines) and lines[index].startswith("|"):
                row = lines[index].strip().strip("|").split("|")
                if not all(re.fullmatch(r"\s*:?-+:?\s*", cell) for cell in row):
                    rows.append(row)
                index += 1
            if rows:
                columns = len(rows[0])
                width = 0.92 / columns
                spec = "".join(
                    r">{\raggedright\arraybackslash}p{" + f"{width:.3f}" + r"\linewidth}"
                    for _ in range(columns)
                )
                output.append(r"{\footnotesize\begin{longtable}{" + spec + r"}\hline")
                for row_number, row in enumerate(rows):
                    cells = [inline(cell.strip()) for cell in row]
                    cells.extend([""] * (columns - len(cells)))
                    output.append(" & ".join(cells) + r"\\\hline")
                    if row_number == 0:
                        output.append(r"\endhead")
                output.append(r"\end{longtable}}")
            continue
        if re.match(r"^(- |\d+\. )", line):
            output.append(r"\begin{itemize}")
            while index < len(lines) and re.match(r"^(- |\d+\. )", lines[index]):
                item = re.sub(r"^(- |\d+\. )", "", lines[index]).replace("[ ]", "\u2610")
                output.append(r"\item " + inline(item))
                index += 1
            output.append(r"\end{itemize}")
            continue
        paragraph = [line]
        index += 1
        while index < len(lines) and lines[index].strip() and not re.match(
            r"^(#|\||- |\d+\. )", lines[index]
        ):
            paragraph.append(lines[index])
            index += 1
        output.append(inline(" ".join(paragraph)) + r"\par")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path, help="Generated .tex output path")
    args = parser.parse_args()
    chapters = sorted(CHAPTERS.glob("1[4-7]-*.md"))
    if len(chapters) != 4:
        raise SystemExit(f"Expected four TWK chapters 14-17; found {len(chapters)}")
    document = [HEADER]
    for chapter in chapters:
        document.extend(render_chapter(chapter))
    document.append(r"\end{document}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(document), encoding="utf-8")


if __name__ == "__main__":
    main()
