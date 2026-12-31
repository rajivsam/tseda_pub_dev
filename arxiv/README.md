# Arxiv build

The manuscript body has one canonical source: `../paper/manuscript.tex`.

The Arxiv layout uses the MIT-licensed `kourgeorge/arxiv-style` template:

- `arxiv.sty` - template layout, title, header, and typography;
- `template.tex` - downloaded upstream template example;
- `License.txt` - upstream MIT license.

Build the Arxiv PDF from the repository root:

```bash
make arxiv
```

The output is `manuscript.pdf` in this directory. `make arxiv` generates an
article-only submission copy of `manuscript.tex`, removes JSS-only branches, copies
the referenced images, and creates `references.bib`/`manuscript.bbl` locally.

For arXiv upload, use `manuscript.tex`, `arxiv.sty`, `references.bib`,
`manuscript.bbl`, and `images/`. Do not upload JSS class/style files, auxiliary
LaTeX files, the PDF, or any `../paper/` paths.
