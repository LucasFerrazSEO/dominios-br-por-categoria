# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses
[Semantic Versioning](https://semver.org/): patch for text, document or link
fixes, minor for new categories or rule changes, major for changed ids,
fields or file formats.

## [1.0.0] - 2026-12-18

### Added

- 146 .br domain categories open to registration, in 11 groups, each with
  holder type (CPF, CNPJ or both), document or proof required,
  restrictions and the official link, with texts in Portuguese, English
  and Spanish.
- General registration rules, notes for local SEO and brand identity, and
  a list of categories evaluated and left out, with the reason.
- `data/categorias.json` as the single source, `data/categorias.csv`
  generated from it, and `scripts/build.py`, which validates the data and
  writes the tables of the three READMEs.
- A GitHub Actions workflow that runs `python scripts/build.py --check` on
  every push and pull request.
