#!/usr/bin/env python3
import re
import sys
from pathlib import Path

source = Path(sys.argv[1])
destination = Path(sys.argv[2])
text = source.read_text(encoding="utf-8")

def flatten_arxiv_conditionals(source_text: str) -> str:
    token_pattern = re.compile(r"\\(?:if[a-zA-Z]*|if[0-9]+|else|fi)\b")

    while True:
        marker = re.search(r"\\ifdefined\\ARXIVBUILD\b", source_text)
        if not marker:
            break

        position = marker.end()
        depth = 1
        else_position = None
        end_position = None

        while position < len(source_text):
            token = token_pattern.search(source_text, position)
            if not token:
                raise RuntimeError("Unmatched \\ifdefined\\ARXIVBUILD in manuscript")

            lexeme = token.group(0)
            if lexeme == r"\else" and depth == 1:
                else_position = token.end()
            elif lexeme == r"\fi":
                depth -= 1
                if depth == 0:
                    end_position = token.start()
                    break
            elif lexeme.startswith(r"\if"):
                depth += 1

            position = token.end()

        if end_position is None:
            raise RuntimeError("Malformed \\ifdefined\\ARXIVBUILD block")

        branch_end = else_position if else_position is not None else end_position
        arxiv_branch = source_text[marker.end():branch_end]
        arxiv_branch = re.sub(r"\s*\\else\s*$", "", arxiv_branch)
        source_text = (
            source_text[:marker.start()] + arxiv_branch + source_text[end_position + 3 :]
        )

    return source_text

text = flatten_arxiv_conditionals(text)

text = text.replace(r"\graphicspath{{./}}", r"\graphicspath{{./images/}}")
for image in (
    "Fig1.png",
    "Fig2.png",
    "Fig3.pdf",
    "coffee_stl_default.png",
    "synthetic_stl_tseda_3h_11h_24h.png",
):
    text = text.replace(
        "]{" + image + "}",
        "]{images/" + image + "}",
    )

text = re.sub(r"^\\def\\ARXIVBUILD\{1\}\n", "", text)
destination.write_text("\\def\\ARXIVBUILD{1}\n" + text, encoding="utf-8")
