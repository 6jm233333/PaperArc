# Synthetic examples

These values demonstrate the file schema only; they are not empirical results and should never enter a manuscript. Run from the repository root:

```bash
python skills/paperarc-evidence/scripts/paired_delta.py examples/paired-synthetic.csv
python skills/paperarc-visuals/scripts/interval_plot.py examples/interval-synthetic.csv --output /tmp/paperarc_demo --xlabel "Synthetic difference" --reference 0
```

The second command needs Matplotlib. For the bibliography utility, compile the actual BibTeX document first, then pass its .aux file:

```bash
python skills/paperarc-discovery/scripts/bib_order.py supplement.aux
```
