**English** · [Português (Brasil)](CONTRIBUTING.pt-BR.md)

# Contributing

Thanks for helping keep this list accurate. Corrections, categories that
Registro.br opened, changed or closed, and rule changes are welcome
through [GitHub Issues](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/issues)
or a pull request.

## Inclusion criteria

A category or a rule enters the list only if all of this is true:

1. It is a **.br domain category** listed by Registro.br as open to
   registration.
2. The rule can be **read in an official source**: registro.br, nic.br or
   cgi.br.
3. Each document or restriction is backed by **an official page**. When
   the official page says nothing, the list says so.

Blog posts, hosting company guides and reseller pages are not accepted as
the source of a rule.

## How to suggest a change

Open an issue or a pull request with:

- the category;
- the official page and what it says;
- what changed and since when.

## Pull requests

1. Edit only `data/categorias.json`. The README tables and the CSV are
   generated.
2. Use a new kebab-case `id` for a new category. Existing ids do not
   change.
3. Write every text in all three languages (`pt`, `en`, `es`), with no `|`
   character.
4. Run `python scripts/build.py` and commit the files it changes.

## Rules for notes

- Say what the official page says. Mark any interpretation as this list's
  reading.
- Do not promise rankings, AI citation or any other result.
- No affiliate, registrar, agency or consultant links.
