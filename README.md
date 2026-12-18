**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md)

# dominios-br-por-categoria

[![Content: CC BY 4.0](https://img.shields.io/badge/Content-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Code: MIT](https://img.shields.io/badge/Code-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/actions/workflows/validate.yml)

A curated list of the **.br domain categories** (com.br, adv.br, med.br,
eng.br, arq.br, odo.br, org.br, ind.br, blog.br and the other 137), checked
against Registro.br, the registry of the .br domain. For each of the 146
categories open to registration it gives who can register it (individual
with a CPF, company with a CNPJ, or both), the document or proof required,
the restrictions, the link to the official rule and the date of the check,
plus practical notes for local SEO and brand identity.

Created and maintained by [Lucas Ferraz](https://lucasferraz.com), SEO and Generative Engine Optimization specialist in Brazil, with content under CC BY 4.0 and code under the MIT license. To cite it, use **Cite this repository** on GitHub (`CITATION.cff`).

> **This is not an official list.** The rules belong to Registro.br and
> CGI.br, which can change them at any time. Check the linked official
> page before registering a domain.

## At a glance

| | |
|---|---|
| What it is | Curated list of the 146 .br domain categories open to registration, with holder type, required document, restrictions and the official link |
| Who it is for | SEO professionals, web developers, agencies and professionals or companies choosing a .br domain in Brazil |
| Problem it solves | Knowing, before buying a domain, which .br category fits a profession or business, who can register it and what Registro.br asks for |
| What it includes | 11 groups, 146 categories with notes in Portuguese, English and Spanish, general registration rules, notes for local SEO and brand identity, and the same content in CSV and JSON |
| Content language | Brazilian Portuguese, with English and Spanish versions |
| Related surfaces | Google Search, Google Business Profile, Google Maps, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitations | Registro.br changes its categories and rules. See [Limitations](#limitations) |
| License | Content CC BY 4.0, code MIT |
| Author | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), founder of [Lucas Ferraz SEO](https://lucasferrazseo.com), an SEO and GEO agency based in Belo Horizonte, Brazil, that serves companies across Brazil and Brazilians with a business in any country |
| How to cite | `Cite this repository` (`CITATION.cff`), stable ids such as `adv-br` or `com-br` |

## Contents

- [At a glance](#at-a-glance)
- [Categories by group](#categories-by-group)
- [Rules for every category](#rules-for-every-category)
- [Local SEO and brand identity](#local-seo-and-brand-identity)
- [Categories](#categories)
- [Evaluated and left out](#evaluated-and-left-out)
- [FAQ](#faq)
- [Limitations](#limitations)
- [Method](#method)
- [File formats](#file-formats)
- [Related repositories](#related-repositories)
- [Contributing](#contributing)
- [Author](#author)
- [License](#license)

## Categories by group

<!-- BEGIN:summary -->
| Group | Categories | Who can register |
|---|---|---|
| Generic (6) | `com.br`, `net.br`, `social.br`, `xyz.br`, `wiki.br`, `etc.br` | CPF or CNPJ for most; wiki.br CPF only and etc.br CNPJ only |
| Professionals (40) | `adm.br`, `adv.br`, `arq.br`, `ato.br`, `bib.br`, `bio.br`, `bmd.br`, `cim.br`, `cng.br`, `cnt.br`, `coz.br`, `des.br`, `det.br`, `ecn.br`, `enf.br`, `eng.br`, `eti.br`, `fnd.br`, `fot.br`, `fst.br`, `geo.br`, `ggf.br`, `jor.br`, `lel.br`, `mat.br`, `med.br`, `mus.br`, `not.br`, `ntr.br`, `odo.br`, `ppg.br`, `pro.br`, `psc.br`, `rep.br`, `slg.br`, `taxi.br`, `teo.br`, `trd.br`, `vet.br`, `zlg.br` | Individuals only (CPF) |
| Personal (2) | `blog.br`, `nom.br` | Individuals only (CPF) |
| Business (14) | `eco.br`, `log.br`, `emp.br`, `leilao.br`, `agr.br`, `far.br`, `imb.br`, `ind.br`, `inf.br`, `srv.br`, `tmp.br`, `tur.br`, `psi.br`, `b.br` | CNPJ for most; eco.br, log.br and emp.br accept CPF or CNPJ; leilao.br CPF only |
| Technology (6) | `api.br`, `app.br`, `dev.br`, `ia.br`, `seg.br`, `tec.br` | CPF or CNPJ |
| Non-profit sector (3) | `coop.br`, `ong.br`, `org.br` | coop.br and org.br CNPJ only; ong.br CPF or CNPJ |
| Culture (6) | `art.br`, `rec.br`, `tv.br`, `am.br`, `fm.br`, `radio.br` | CNPJ for most; art.br accepts CPF or CNPJ |
| Entertainment (5) | `bet.br`, `esp.br`, `flog.br`, `qsl.br`, `vlog.br` | bet.br and esp.br CNPJ only; flog.br, qsl.br and vlog.br CPF only |
| Education (2) | `edu.br`, `g12.br` | CNPJ only, with proof sent to Registro.br |
| Public sector (7) | `gov.br`, `mil.br`, `def.br`, `jus.br`, `leg.br`, `mp.br`, `tc.br` | Only the body's CNPJ, with authorization from the competent body |
| Cities and regions (55) | `9guacu.br`, `abc.br`, `aju.br`, `anani.br`, `aparecida.br`, `barueri.br`, `belem.br`, `bhz.br`, `boavista.br`, `bsb.br`, `campinagrande.br`, `campinas.br`, `caxias.br`, `contagem.br`, `cuiaba.br`, `curitiba.br`, `feira.br`, `floripa.br`, `fortal.br`, `foz.br`, `goiania.br`, `gru.br`, `jab.br`, `jampa.br`, `jdf.br`, `joinville.br`, `londrina.br`, `macapa.br`, `maceio.br`, `manaus.br`, `maringa.br`, `morena.br`, `natal.br`, `niteroi.br`, `osasco.br`, `palmas.br`, `poa.br`, `pvh.br`, `recife.br`, `ribeirao.br`, `rio.br`, `riobranco.br`, `riopreto.br`, `salvador.br`, `sampa.br`, `santamaria.br`, `santoandre.br`, `saobernardo.br`, `saogonca.br`, `sjc.br`, `slz.br`, `sorocaba.br`, `the.br`, `udi.br`, `vix.br` | CPF or CNPJ |
<!-- END:summary -->

## Rules for every category

These rules come from Registro.br and CGI.br and apply on top of each
category's own rule:

- **Holder.** An individual over 18 with a CPF, or a company with a CNPJ,
  with a contact in Brazil. A foreign company needs an attorney in Brazil
  ([who can register](https://registro.br/ajuda/registro-de-novos-dominios/quem-pode-registrar/)).
- **Price.** R$ 40 per year, or R$ 76 for two years, on
  [registro.br](https://registro.br/dominio/processo-de-liberacao/).
- **Name.** 2 to 26 characters: letters a to z, numbers, hyphen and the
  accented letters à á â ã é ê í ó ô õ ú ü ç. Not numbers only, and it
  cannot start or end with a hyphen
  ([Resolution CGI.br 2008/008, art. 3](https://cgi.br/resolucoes/documento/2008/CGI.br_Resolucao_2008_008.pdf)).
- **Accents.** A name with accents or ç can be registered if the version
  without them belongs to the same holder or is free. Registro.br
  recommends registering both
  ([official FAQ](https://registro.br/ajuda/registro-de-novos-dominios/dominio-com-acentos-ou-cedilha/)).
- **First come, first served.** The domain goes to the first applicant who
  meets the requirements.
- **DNS.** The holder has two weeks from the request to set up the DNS
  servers. Some categories cannot use Registro.br's own DNS and need a
  provider; the tables say which.
- **CNPJ check.** In some categories Registro.br checks the CNPJ with the
  Federal Revenue (legal name, trade name and economic activities
  compatible with the category). The official page does not say which
  categories.
- **Individual and company do not mix.** A domain registered by an
  individual or a professional cannot be transferred to a company, and the
  other way round.
- **Expired domains.** A domain that is not renewed is frozen and later
  goes back to the public through the
  [release process](https://registro.br/dominio/processo-de-liberacao/).

## Local SEO and brand identity

These are the author's notes for choosing a category. None of them
promises ranking or AI citation.

- **.br is a country signal.** Google's
  [documentation on multi-regional sites](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
  says country-code domains such as .br are tied to a country and give
  users and search engines a strong signal that the site is meant for it.
  .br is not on Google's list of country codes treated as generic (such as
  .io, .co or .tv). For a business that sells only in Brazil this fits;
  for one that sells abroad, a generic domain with hreflang may fit
  better.
- **The category is not a city or profession signal.** Google's
  documentation talks about the country code. It says nothing about
  categories such as bhz.br or adv.br, so a city or profession category
  is a choice of name and identity, not a documented local ranking
  factor. Local relevance comes from the Google Business Profile, the
  address, the content and citations.
- **Professional categories show who is behind the site.** adv.br, med.br,
  odo.br, arq.br and the other 36 are registered under the professional's
  CPF. They make the profession clear in the address, but they belong to
  the person, not to the firm, and cannot be moved to a CNPJ later. A
  firm that plans to grow under its own brand usually registers under its
  CNPJ, in com.br or another business category.
- **Protect the brand name.** Registering the same name in com.br and in
  the category used avoids losing type-in traffic and confusion. Keep one
  main domain and redirect the others with 301 to it.
- **Use the same domain everywhere.** The domain in the Google Business
  Profile, in directories, in social profiles and in the `url` and `sameAs`
  of the JSON-LD should be the same, so search engines and AI connect the
  business to one entity.
- **Check the council's rules.** For regulated professions, the council's
  advertising rules also apply to the website. See
  [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).

## Categories

Holder: "Individual (CPF)" accepts only a person's taxpayer number; "Legal
entity (CNPJ)" accepts only a company's; "CPF or CNPJ" accepts both.

### Generic

<!-- BEGIN:group-genericos -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `com.br` | Commercial activities | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `net.br` | Commercial activities | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `social.br` | Social networks (open since 2025-09-01) | CPF or CNPJ | No document listed on the official page | Open since 2025-09-01 to any individual or company | [official](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `xyz.br` | Miscellaneous (open since 2025-09-01) | CPF or CNPJ | No document listed on the official page | Open since 2025-09-01 to any individual or company | [official](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `wiki.br` | Wiki pages | Individual (CPF) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `etc.br` | Companies that fit no other category | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-genericos -->

### Professionals

Registro.br lists these 40 categories for individuals only. The official
page does not ask for council registration, but the registration contract
allows Registro.br to ask the holder for documents at any time.

<!-- BEGIN:group-profissoes -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `adm.br` | Business administrators | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `adv.br` | Lawyers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `arq.br` | Architects | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ato.br` | Actors | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bib.br` | Librarians | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bio.br` | Biologists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bmd.br` | Biomedical scientists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cim.br` | Brokers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cng.br` | Set designers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cnt.br` | Accountants | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `coz.br` | Culinary professionals | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `des.br` | Designers and draftspeople | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `det.br` | Private detectives and investigators | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ecn.br` | Economists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `enf.br` | Nursing professionals | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `eng.br` | Engineers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `eti.br` | Information technology specialists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fnd.br` | Speech therapists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fot.br` | Photographers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fst.br` | Physiotherapists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `geo.br` | Geologists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ggf.br` | Geographers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jor.br` | Journalists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `lel.br` | Auctioneers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `mat.br` | Mathematicians and statisticians | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `med.br` | Physicians | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `mus.br` | Musicians | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `not.br` | Notaries | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ntr.br` | Nutritionists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `odo.br` | Dentists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ppg.br` | Advertising and marketing professionals | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `pro.br` | Teachers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `psc.br` | Psychologists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rep.br` | Sales representatives | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `slg.br` | Sociologists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `taxi.br` | Taxi drivers | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `teo.br` | Theologians | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `trd.br` | Translators | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vet.br` | Veterinarians | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `zlg.br` | Zoologists | Individual (CPF) | No document listed; the official page does not require council registration, and the contract lets Registro.br ask the holder for documents | CPF only; cannot be transferred to a CNPJ | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-profissoes -->

### Personal

<!-- BEGIN:group-pessoais -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `blog.br` | Blogs | Individual (CPF) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `nom.br` | Individuals | Individual (CPF) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-pessoais -->

### Business

<!-- BEGIN:group-negocios -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `eco.br` | Environmental activities | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `log.br` | Transport and logistics | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `emp.br` | Small and micro businesses | CPF or CNPJ | No document listed on the official page | Registration only through service providers; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `leilao.br` | Auctions | Individual (CPF) | Authorization from the Federation of Commercial Registries (no document sent to Registro.br) | Registro.br's statistics panel lists leilao.br among professions; auctioneers also have lel.br | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `agr.br` | Agricultural companies and farms | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `far.br` | Pharmacies and drugstores | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `imb.br` | Real estate agencies | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ind.br` | Manufacturing companies | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `inf.br` | Information media, such as radio, newspapers and libraries | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `srv.br` | Service companies | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tmp.br` | Temporary events, such as fairs and exhibitions | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tur.br` | Tourism companies | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `psi.br` | Internet service providers | Legal entity (CNPJ) | Proof that the company is an internet access provider, sent to doc@registro.br | None beyond the holder type | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `b.br` | Banks | Legal entity (CNPJ) | Authorization from the Central Bank of Brazil (no document sent to Registro.br) | DNSSEC required; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-negocios -->

### Technology

<!-- BEGIN:group-tecnologia -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `api.br` | Application interfaces (open since 2025-09-01) | CPF or CNPJ | No document listed on the official page | Open since 2025-09-01 to any individual or company | [official](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `app.br` | Apps | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `dev.br` | Developers and development platforms | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ia.br` | Artificial intelligence (open since 2025-09-01) | CPF or CNPJ | No document listed on the official page | Open since 2025-09-01 to any individual or company | [official](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `seg.br` | Security | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tec.br` | Technology | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-tecnologia -->

### Non-profit sector

<!-- BEGIN:group-terceiro-setor -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `coop.br` | Cooperatives | Legal entity (CNPJ) | Proof that the holder is a cooperative, sent to doc@registro.br | None beyond the holder type | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `ong.br` | Non-governmental activities, individual or associative | CPF or CNPJ | No document listed on the official page | An informal association is registered under a member's CPF; if the name already exists under org.br, only its holder can register it | [official](https://registro.br/ajuda/registro-de-novos-dominios/dominio-ong-br/) | 2026-12-18 |
| `org.br` | Non-governmental non-profit institutions | Legal entity (CNPJ) | Document proving it is a non-governmental non-profit institution, sent to doc@registro.br | None beyond the holder type | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-terceiro-setor -->

### Culture

<!-- BEGIN:group-cultura -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `art.br` | Arts, such as music, painting and folklore | CPF or CNPJ | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rec.br` | Recreation, entertainment and games | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tv.br` | Broadcasting or online transmission of sound and images | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `am.br` | AM radio stations | Legal entity (CNPJ) | ANATEL proof of AM broadcasting, sent to doc@registro.br | None beyond the holder type | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `fm.br` | FM radio stations | Legal entity (CNPJ) | ANATEL proof of FM broadcasting, sent to doc@registro.br | None beyond the holder type | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `radio.br` | Companies that stream audio online | Legal entity (CNPJ) | No document listed on the official page | If the name already exists under am.br or fm.br, only its holder can register it | [official](https://registro.br/ajuda/registro-de-novos-dominios/dominio-radio-br/) | 2026-12-18 |
<!-- END:group-cultura -->

### Entertainment

<!-- BEGIN:group-entretenimento -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `bet.br` | Fixed-odds betting | Legal entity (CNPJ) | Approval by the Secretariat of Prizes and Betting of the Ministry of Finance (no document sent to Registro.br) | DNSSEC required; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `esp.br` | Sports in general | Legal entity (CNPJ) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `flog.br` | Photo logs | Individual (CPF) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `qsl.br` | Amateur radio operators | Individual (CPF) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vlog.br` | Video logs | Individual (CPF) | No document listed on the official page | None beyond the holder type | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-entretenimento -->

### Education

<!-- BEGIN:group-educacao -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `edu.br` | Higher education institutions | Legal entity (CNPJ) | Ministry of Education (MEC) document proving the activity and a document showing the name is not generic, sent to doc@registro.br | Higher education institutions only; the name cannot be generic and must relate to the legal name or acronym of the institution or its sponsor; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/dominio-edu-br/) | 2026-12-18 |
| `g12.br` | Primary and secondary schools | Legal entity (CNPJ) | Document proving it is a primary or secondary school, sent to doc@registro.br | None beyond the holder type | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-educacao -->

### Public sector

<!-- BEGIN:group-poder-publico -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `gov.br` | Federal government bodies | Legal entity (CNPJ) | Proof that the body belongs to the federal government (no document sent to Registro.br) | Federal bodies only; states and municipalities request a subdomain under their state code (uf.gov.br); Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/registrar-minha-cidade-gov-br/) | 2026-12-18 |
| `mil.br` | Brazilian Armed Forces | Legal entity (CNPJ) | Authorization from the Ministry of Defense (no document sent to Registro.br) | None beyond the holder type | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `def.br` | Public defender offices | Legal entity (CNPJ) | Authorization from the National College of Public Defenders General (no document sent to Registro.br) | DNSSEC required; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `jus.br` | Judiciary | Legal entity (CNPJ) | Authorization from the National Council of Justice (no document sent to Registro.br) | DNSSEC required; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `leg.br` | Legislature | Legal entity (CNPJ) | Proof that the institution belongs to the Legislature (no document sent to Registro.br) | DNSSEC required; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `mp.br` | Public Prosecutor's Office | Legal entity (CNPJ) | Authorization from the National Council of the Public Prosecutor's Office (no document sent to Registro.br) | DNSSEC required; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `tc.br` | Audit courts | Legal entity (CNPJ) | Authorization from the TC.BR Management Council (no document sent to Registro.br) | DNSSEC required; Registro.br DNS is not offered, a provider is needed | [official](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-poder-publico -->

### Cities and regions

<!-- BEGIN:group-localidades -->
| Category | For | Holder | Document or proof | Restrictions | Rule | Checked |
|---|---|---|---|---|---|---|
| `9guacu.br` | City of Nova Iguaçu | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `abc.br` | ABC Paulista region | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `aju.br` | City of Aracaju | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `anani.br` | City of Ananindeua | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `aparecida.br` | City of Aparecida | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `barueri.br` | City of Barueri | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `belem.br` | City of Belém | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bhz.br` | City of Belo Horizonte | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `boavista.br` | City of Boa Vista | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bsb.br` | City of Brasília | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `campinagrande.br` | City of Campina Grande | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `campinas.br` | City of Campinas | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `caxias.br` | City of Caxias | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `contagem.br` | City of Contagem | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cuiaba.br` | City of Cuiabá | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `curitiba.br` | City of Curitiba | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `feira.br` | City of Feira de Santana | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `floripa.br` | City of Florianópolis | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fortal.br` | City of Fortaleza | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `foz.br` | City of Foz do Iguaçu | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `goiania.br` | City of Goiânia | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `gru.br` | City of Guarulhos | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jab.br` | City of Jaboatão dos Guararapes | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jampa.br` | City of João Pessoa | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jdf.br` | City of Juiz de Fora | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `joinville.br` | City of Joinville | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `londrina.br` | City of Londrina | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `macapa.br` | City of Macapá | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `maceio.br` | City of Maceió | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `manaus.br` | City of Manaus | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `maringa.br` | City of Maringá | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `morena.br` | City of Campo Grande | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `natal.br` | City of Natal | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `niteroi.br` | City of Niterói | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `osasco.br` | City of Osasco | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `palmas.br` | City of Palmas | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `poa.br` | City of Porto Alegre | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `pvh.br` | City of Porto Velho | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `recife.br` | City of Recife | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ribeirao.br` | City of Ribeirão | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rio.br` | City of Rio de Janeiro | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `riobranco.br` | City of Rio Branco | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `riopreto.br` | City of São José do Rio Preto | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `salvador.br` | City of Salvador | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sampa.br` | City of São Paulo | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `santamaria.br` | City of Santa Maria | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `santoandre.br` | City of Santo André | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `saobernardo.br` | City of São Bernardo do Campo | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `saogonca.br` | City of São Gonçalo | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sjc.br` | City of São José dos Campos | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `slz.br` | City of São Luis | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sorocaba.br` | City of Sorocaba | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `the.br` | City of Teresina | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `udi.br` | City of Uberlândia | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vix.br` | City of Vitória | CPF or CNPJ | No document listed on the official page | The official page does not require an address in the city | [official](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-localidades -->

## Evaluated and left out

Categories that were researched but are not open to registration, with
the reason.

<!-- BEGIN:excluded -->
| Category or item | Why it is not in the list |
|---|---|
| can.br | Category for candidates during election campaigns in CGI.br Resolution 2008/008 (art. 14). It is not in Registro.br's current list, and no official source gives the reason it was removed. |
| .br direto (nome.br) | Not a category open to registration. Registro.br's statistics panel counts domains directly under .br, but no official page says registration is open to the public. |
<!-- END:excluded -->

## FAQ

**Which .br domain should a lawyer use?**
adv.br is the category for lawyers, registered under the lawyer's CPF.
A law firm with a CNPJ cannot hold an adv.br and usually registers in
com.br or another business category. The OAB's advertising rules apply to
the site either way.

**Does Registro.br check council registration for adv.br, med.br or eng.br?**
The official page lists no document for professional categories and does
not say whether Registro.br checks the council. The registration contract
lets Registro.br ask the holder for documents, so the domain should match
the holder's real profession.

**Does a city category such as bhz.br help local SEO?**
Google's documentation describes .br as a country signal and says nothing
about city categories. A city category can make the address clear to
people, but local relevance comes from the Business Profile, the address,
content and citations.

**Can I use this list with my clients?**
Yes, commercially too, as long as you credit the source (CC BY 4.0).

## Limitations

- This is not an official list. Registro.br and CGI.br can create, change
  or close categories at any time.
- The category list and the holder types were read on registro.br on the
  check date. The page is built in JavaScript, so the text was read from
  the files the page loads.
- Registro.br's statistics panel groups a few categories differently from
  the category page (for example leilao.br and qsl.br). This list follows
  the category page.
- The official page does not say whether Registro.br checks council
  registration in professional categories, nor in which categories it
  checks the CNPJ. The list says so instead of guessing.
- The SEO notes are the author's reading of Google's documentation, not a
  statement by Google about any category.

## Method

1. The list of categories, groups and holder types was read on
   [registro.br/dominio/categorias](https://registro.br/dominio/categorias/)
   and cross-checked with the
   [statistics file](https://registro.br/nicstats.json) of the same day.
2. Documents and restrictions came from Registro.br's help pages and from
   CGI.br resolutions
   [2008/008](https://cgi.br/resolucoes/documento/2008/CGI.br_Resolucao_2008_008.pdf)
   and
   [2017/031](https://cgi.br/resolucoes/documento/2017/CGI.br_Resolucao_2017_031.pdf).
   Since 2017 the list of categories lives on Registro.br's site, so the
   site prevails over the older resolution.
3. Anything that could not be confirmed in an official source was left
   out or written in cautious language, and is listed in
   [Evaluated and left out](#evaluated-and-left-out) or in
   [Limitations](#limitations).
4. The SEO notes were checked against Google Search Central on the same
   date.

Last check: 2026-12-18.

## File formats

| File | What it holds |
|---|---|
| [`data/categorias.json`](data/categorias.json) | Single source of the list: groups, categories, documents, restrictions and what was left out, in Portuguese, English and Spanish |
| [`data/categorias.csv`](data/categorias.csv) | One row per category, generated from the JSON, for spreadsheets |
| [`scripts/build.py`](scripts/build.py) | Validates the JSON and generates the CSV and the tables of the three READMEs. Python standard library only |

To change the list, edit the JSON and run:

```
python scripts/build.py
```

GitHub Actions runs `python scripts/build.py --check` on every push and
pull request, and fails if the CSV or the READMEs are out of date.

## Related repositories

Other open source repositories by the same author:

- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): Brazilian business directories for local SEO and NAP citations, where the same domain should appear.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): advertising rules of Brazilian professional councils for websites, SEO and Google Business Profile.
- [perfil-da-empresa-no-google](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google): Google Business Profile limits and rules, field by field.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): JSON-LD templates for Brazilian service businesses: clinics, law, accounting, real estate and more.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 verifiable checklists for building and running websites, from domain and hosting to launch.

## Contributing

Corrections, new categories and rule changes published by Registro.br are
welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the criteria and the
format.

## Author

[Lucas Ferraz](https://lucasferraz.com) is an SEO, website development and Generative Engine Optimization specialist and the founder of [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## License

The list content (tables, notes, CSV and JSON) is licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/),
see [LICENSE](LICENSE). The script is under the MIT license, see
[LICENSE-CODE](LICENSE-CODE). The registration rules belong to Registro.br
and CGI.br.
