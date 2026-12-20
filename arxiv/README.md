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

The output is `manuscript.pdf` in this directory. `make arxiv` generates a
flattened submission copy of `manuscript.tex`, copies the referenced images, and
creates `references.bib`/`manuscript.bbl` locally. Upload `manuscript.tex`,
`arxiv.sty`, `references.bib`, `manuscript.bbl`, and `images/`; no `orcid.pdf`,
upstream template, or `../paper/` path is required.
