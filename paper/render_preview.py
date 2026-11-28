"""Render a local PDF preview from the LaTeX text with ReportLab.

The LaTeX manuscript is the source for the typeset edition. This preview is
available when the local Tectonic resource cache is incomplete.
"""
import re
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

HERE = Path(__file__).resolve().parent
TITLE = "An 840 × 6 shorthand universal torus for seven-symbol permutations"


def render_inline(value):
    value = value.replace("$", "").replace("~", " ")
    value = value.replace(r"\times", "×").replace(r"\in", " in ")
    value = value.replace(r"\mid", "|")
    value = value.replace(r"\mapsto", " → ").replace(r"\pm", "±")
    value = value.replace(r"\{", "{").replace(r"\}", "}")
    value = value.replace(r"\ ", " ")
    value = value.replace(r"\ldots", "…").replace(r"\mathbb Z", "Z")
    value = re.sub(r"_\{([^}]+)\}", r"<sub>\1</sub>", value)
    value = re.sub(r"_([LRC63])", r"<sub>\1</sub>", value)
    value = re.sub(r"\\texttt\{([^}]+)\}", r'<font face="Courier">\1</font>', value)
    value = re.sub(r"\\emph\{([^}]+)\}", r"<i>\1</i>", value)
    value = re.sub(r"\\href\{([^}]+)\}\{([^}]+)\}", r'<a href="\1" color="#244b71">\2</a>', value)
    value = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}",
                   lambda match: "[" + {"twori":"1", "problems":"2", "generator":"3"}[match[2]]
                   + (", " + match[1] if match[1] else "") + "]", value)
    return value.replace("--", "–")


def footer(canvas, document):
    width, _ = document.pagesize
    canvas.setStrokeColor(HexColor("#c6d0dc"))
    canvas.line(54, 46, width - 54, 46)
    canvas.setFillColor(HexColor("#42546a"))
    canvas.setFont("Helvetica", 8)
    canvas.drawString(54, 33, "DannyExperiments  /  Permutation torus  /  Manuscript preview")
    canvas.drawRightString(width - 54, 33, str(document.page))


def build():
    source = (HERE / "manuscript.tex").read_text()
    sample = getSampleStyleSheet()
    style = {
        "title": ParagraphStyle("TitleCustom", parent=sample["Title"], fontName="Times-Bold",
                                fontSize=28, leading=31, textColor=HexColor("#17263d"), alignment=TA_CENTER),
        "byline": ParagraphStyle("Byline", fontName="Helvetica", fontSize=10, leading=15,
                                 textColor=HexColor("#46566a"), alignment=TA_CENTER),
        "heading": ParagraphStyle("HeadingCustom", parent=sample["Heading2"], fontName="Times-Bold",
                                  fontSize=16, leading=19, textColor=HexColor("#244b71"), keepWithNext=True),
        "body": ParagraphStyle("BodyCustom", fontName="Times-Roman", fontSize=11.0, leading=14.0,
                               spaceAfter=7, textColor=HexColor("#17263d")),
        "math": ParagraphStyle("Math", fontName="Times-Italic", fontSize=11.0, leading=14.0,
                               alignment=TA_CENTER, spaceBefore=1, spaceAfter=10),
    }
    content = [Paragraph(TITLE, style["title"]), Spacer(1, 10),
               Paragraph("DannyExperiments · November 2026", style["byline"]), Spacer(1, 12)]
    begin = source.index(r"\begin{abstract}") + len(r"\begin{abstract}")
    end = source.index(r"\end{document}")
    body = source[begin:end]
    body = body.replace(r"\end{abstract}", "")
    body = re.sub(r"\\begin\{theorem\}\s*(.*?)\s*\\end\{theorem\}",
                  r"<b>Theorem 1.</b> \1", body, flags=re.S)
    math_blocks = iter([
        "(A<sub>i,j</sub>, A<sub>i,j+1</sub>, A<sub>i,j+2</sub>, A<sub>i+1,j</sub>, A<sub>i+1,j+1</sub>, A<sub>i+1,j+2</sub>).",
        "row 839: 5, 6, 4; row 0: 3, 1, 2; missing symbol: 7.",
    ])
    body = re.sub(r"\\\[(.*?)\\\]", lambda _: "\n\nMATH " + next(math_blocks) + "\n\n", body, flags=re.S)
    body = body.replace(r"\begin{thebibliography}{9}", r"\section{References}")
    body = body.replace(r"\end{thebibliography}", "")
    body = re.sub(r"\\bibitem\{[^}]+\}", "\n\nREF ", body)
    body = re.sub(r"(\\section\{[^}]+\})", r"\1" + "\n", body)
    for index, block in enumerate(re.split(r"\n\s*\n", body.strip())):
        block = block.strip()
        match = re.match(r"\\section\{([^}]+)\}\s*(.*)", block, re.S)
        if match:
            content.append(Paragraph(match[1], style["heading"]))
            block = match[2]
        if not block:
            continue
        if block.startswith("MATH "):
            content.append(Paragraph(block[5:], style["math"]))
        else:
            prefix = "<b>Abstract.</b> " if index == 0 else ""
            text = render_inline(" ".join(block.removeprefix("REF ").split()))
            if "\\" in text:
                raise ValueError(f"Unhandled source markup {text}")
            content.append(Paragraph(prefix + text, style["body"]))
    preview = SimpleDocTemplate(str(HERE / "manuscript.pdf"), title=TITLE, author="DannyExperiments",
                                leftMargin=54, rightMargin=54, topMargin=57, bottomMargin=59,
                                invariant=True)
    preview.build(content, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    build()
