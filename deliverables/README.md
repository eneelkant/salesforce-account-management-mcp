# Paradigm° Enterprise SEO Strategy Deliverables

Research compiled **3 December 2026** for 66degrees / Paradigm°.

## Files

| File | Description |
|------|-------------|
| `Paradigm_Enterprise_SEO_Competitor_and_Content_Strategy.docx` | Full executive research report (22 sections) |
| `Paradigm_Enterprise_SEO_Analytics_and_Content_Roadmap.xlsx` | 16-sheet analytics & execution workbook |
| `Paradigm_SEO_and_Content_Strategy_Executive_Summary.pptx` | 12-slide leadership summary |
| `charts/` | 28 evidence charts referenced in the report |
| `data/` | Research JSON (Ahrefs, HypeStat, Solorai, strategy model) |

## Regenerating

```bash
python3 scripts/generate_excel.py
python3 scripts/generate_pptx.py
python3 scripts/generate_docx.py
```

## Important data limitations

- **Ubersuggest was not available** (cursor-origin MCP authentication declined).
- Authority metrics: **Ahrefs free checkers** (2026-12-03).
- Organic traffic/keyword estimates: **HypeStat** where freshness allows.
- Keyword volumes: **Solorai (GKP)** + **KWS Trends** for retrieved terms; many commercial terms remain *Data required*.
- Backlink gap: **Ahrefs free samples**, not a full competitor gap crawl.
