# MPSG-Control Project Website

Dependency-free bilingual project website for MPSG-Control.

- English: `index.html`
- Chinese: `zh/index.html`
- Public URL: <https://cheng9911.github.io/PhaseAct-Website/>
- Code: <https://github.com/cheng9911/mpsg_control>

## Local preview

```bash
python3 -m http.server 8000
```

Open <http://localhost:8000/> or <http://localhost:8000/zh/>.

## Validation

```bash
python3 scripts/validate_site.py
```

The validator checks bilingual section parity, local links and assets, image
alternative text, result values, and draft-metadata confidentiality rules.

## Content policy

The site may publish approved method diagrams, task images, aggregate results,
and selected demonstrations. Do not add the manuscript PDF, draft author
metadata, placeholder DOI, journal-review fields, or an unfinished citation.

## License

MIT
