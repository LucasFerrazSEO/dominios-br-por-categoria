"""Build and validate the list of .br domain categories.

Reads data/categorias.json (the only source of truth) and:

- validates every group and category (unique id, required fields, allowed
  holder values, official https link, texts in three languages);
- writes data/categorias.csv (one row per category);
- rewrites the generated blocks inside README.md, README.pt-BR.md and
  README.es.md, between the markers <!-- BEGIN:<name> --> and <!-- END:<name> -->.

Usage:
    python scripts/build.py           # validate and write
    python scripts/build.py --check   # validate and fail if anything is out of date

Standard library only. MIT license (see LICENSE-CODE).
"""

from __future__ import annotations

import csv
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "categorias.json"
CSV_OUT = ROOT / "data" / "categorias.csv"
READMES = {"en": ROOT / "README.md", "pt": ROOT / "README.pt-BR.md", "es": ROOT / "README.es.md"}
LANGS = ("en", "pt", "es")

HOLDER = {
    "cpf": {"en": "Individual (CPF)", "pt": "Pessoa física (CPF)", "es": "Persona física (CPF)"},
    "cnpj": {"en": "Legal entity (CNPJ)", "pt": "Pessoa jurídica (CNPJ)", "es": "Persona jurídica (CNPJ)"},
    "cpf_cnpj": {"en": "CPF or CNPJ", "pt": "CPF ou CNPJ", "es": "CPF o CNPJ"},
}
REQUIRED = ("id", "domain", "group", "holder", "meaning", "document", "restrictions", "rule_url", "checked")

HEAD = {
    "summary": {
        "en": "| Group | Categories | Who can register |",
        "pt": "| Grupo | Categorias | Quem pode registrar |",
        "es": "| Grupo | Categorías | Quién puede registrar |",
    },
    "table": {
        "en": "| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |",
        "pt": "| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |",
        "es": "| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |",
    },
    "link": {"en": "official", "pt": "oficial", "es": "oficial"},
    "excluded": {
        "en": "| Category or item | Why it is not in the list |",
        "pt": "| Categoria ou item | Por que ficou de fora |",
        "es": "| Categoría o elemento | Por qué quedó fuera |",
    },
}


def fail(msg: str) -> None:
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def check_text(where: str, obj: dict) -> None:
    if not isinstance(obj, dict):
        fail(f"{where}: text must be an object with en, pt and es")
    for lang in LANGS:
        if not obj.get(lang):
            fail(f"{where}: missing text in {lang}")
        if "|" in obj[lang]:
            fail(f"{where}: text in {lang} contains a pipe")


def load() -> dict:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    groups = data["groups"]
    for g in groups:
        check_text(f"group {g.get('id')}", g["name"])
        check_text(f"group {g['id']} holder note", g["who"])
    group_ids = {g["id"] for g in groups}
    seen: set[str] = set()
    domains: set[str] = set()
    for c in data["categories"]:
        cid = c.get("id", "?")
        for key in REQUIRED:
            if key not in c:
                fail(f"{cid}: missing field {key}")
        if cid in seen:
            fail(f"duplicate id {cid}")
        seen.add(cid)
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", cid):
            fail(f"{cid}: id must be kebab-case")
        if not re.fullmatch(r"[a-z0-9]+\.br", c["domain"]):
            fail(f"{cid}: domain must look like xxx.br")
        if c["domain"] in domains:
            fail(f"{cid}: duplicate domain {c['domain']}")
        domains.add(c["domain"])
        if c["group"] not in group_ids:
            fail(f"{cid}: group {c['group']!r} not declared")
        if c["holder"] not in HOLDER:
            fail(f"{cid}: holder {c['holder']!r} not in {sorted(HOLDER)}")
        if not c["rule_url"].startswith("https://"):
            fail(f"{cid}: rule_url must start with https://")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", c["checked"]):
            fail(f"{cid}: checked must be YYYY-MM-DD")
        for key in ("meaning", "document", "restrictions"):
            check_text(f"{cid} {key}", c[key])
    for e in data["excluded"]:
        check_text(f"excluded {e['name']}", e["reason"])
        if "|" in e["name"]:
            fail(f"excluded {e['name']}: name contains a pipe")
    return data


def build_csv(data: dict) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(["id", "domain", "group", "holder",
                "meaning_pt", "meaning_en", "meaning_es",
                "document_pt", "document_en", "document_es",
                "restrictions_pt", "restrictions_en", "restrictions_es",
                "rule_url", "checked"])
    for c in data["categories"]:
        w.writerow([c["id"], c["domain"], c["group"], c["holder"],
                    c["meaning"]["pt"], c["meaning"]["en"], c["meaning"]["es"],
                    c["document"]["pt"], c["document"]["en"], c["document"]["es"],
                    c["restrictions"]["pt"], c["restrictions"]["en"], c["restrictions"]["es"],
                    c["rule_url"], c["checked"]])
    return buf.getvalue()


def blocks(data: dict, lang: str) -> dict[str, str]:
    out: dict[str, str] = {}
    by_group: dict[str, list] = {g["id"]: [] for g in data["groups"]}
    for c in data["categories"]:
        by_group[c["group"]].append(c)

    lines = [HEAD["summary"][lang], "|---|---|---|"]
    for g in data["groups"]:
        cats = by_group[g["id"]]
        if not cats:
            continue
        names = ", ".join(f"`{c['domain']}`" for c in cats)
        lines.append(f"| {g['name'][lang]} ({len(cats)}) | {names} | {g['who'][lang]} |")
    out["summary"] = "\n".join(lines)

    for g in data["groups"]:
        cats = by_group[g["id"]]
        parts = [HEAD["table"][lang], "|---|---|---|---|---|---|---|"]
        for c in cats:
            parts.append(
                f"| `{c['domain']}` | {c['meaning'][lang]} | {HOLDER[c['holder']][lang]} | "
                f"{c['document'][lang]} | {c['restrictions'][lang]} | "
                f"[{HEAD['link'][lang]}]({c['rule_url']}) | {c['checked']} |"
            )
        out[f"group-{g['id']}"] = "\n".join(parts)

    lines = [HEAD["excluded"][lang], "|---|---|"]
    for e in data["excluded"]:
        lines.append(f"| {e['name']} | {e['reason'][lang]} |")
    out["excluded"] = "\n".join(lines)
    return out


def render_readme(text: str, parts: dict[str, str], path: Path) -> str:
    for name, body in parts.items():
        pattern = re.compile(rf"(<!-- BEGIN:{re.escape(name)} -->\n).*?(<!-- END:{re.escape(name)} -->)", re.S)
        if not pattern.search(text):
            fail(f"{path.name}: markers for {name} not found")
        text = pattern.sub(lambda m: m.group(1) + body + "\n" + m.group(2), text)
    return text


def main() -> None:
    check = "--check" in sys.argv
    data = load()
    outputs = {CSV_OUT: build_csv(data)}
    for lang, path in READMES.items():
        outputs[path] = render_readme(path.read_text(encoding="utf-8"), blocks(data, lang), path)
    stale = []
    for path, content in outputs.items():
        current = path.read_text(encoding="utf-8") if path.exists() else ""
        if current != content:
            stale.append(path.name)
            if not check:
                path.write_text(content, encoding="utf-8", newline="\n")
    if check and stale:
        fail("out of date, run python scripts/build.py: " + ", ".join(stale))
    print(f"ok: {len(data['groups'])} groups, {len(data['categories'])} categories, "
          f"{len(data['excluded'])} excluded" + ("" if check else f", updated: {', '.join(stale) or 'nothing'}"))


if __name__ == "__main__":
    main()
