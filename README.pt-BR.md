[English](README.md) · **Português (Brasil)** · [Español](README.es.md)

# dominios-br-por-categoria

[![Conteúdo: CC BY 4.0](https://img.shields.io/badge/Conte%C3%BAdo-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/actions/workflows/validate.yml)

Lista curada das **categorias de domínio .br** (com.br, adv.br, med.br,
eng.br, arq.br, odo.br, org.br, ind.br, blog.br e as outras 137),
conferida no Registro.br, o registro do domínio .br. Para cada uma das 146
categorias abertas a registro, a lista traz quem pode registrar (pessoa
física com CPF, pessoa jurídica com CNPJ ou as duas), o documento ou a
comprovação exigida, as restrições, o link da regra oficial e a data da
conferência, além de notas práticas para SEO local e identidade da marca.

Criada e mantida por [Lucas Ferraz](https://lucasferraz.com), especialista em SEO e Generative Engine Optimization no Brasil, com conteúdo sob CC BY 4.0 e código sob licença MIT. Para citar, use **Cite this repository** no GitHub (`CITATION.cff`).

> **Esta não é uma lista oficial.** As regras são do Registro.br e do
> CGI.br, que podem mudá-las a qualquer momento. Confira a página oficial
> indicada antes de registrar um domínio.

## Em resumo

| | |
|---|---|
| O que é | Lista curada das 146 categorias de domínio .br abertas a registro, com tipo de titular, documento exigido, restrições e link oficial |
| Para quem | Profissionais de SEO, desenvolvedores, agências e profissionais ou empresas que escolhem um domínio .br no Brasil |
| Problema que resolve | Saber, antes de comprar o domínio, qual categoria .br serve para a profissão ou o negócio, quem pode registrar e o que o Registro.br pede |
| O que inclui | 11 grupos, 146 categorias com notas em português, inglês e espanhol, regras gerais de registro, notas para SEO local e identidade da marca, e o mesmo conteúdo em CSV e JSON |
| Idioma do conteúdo | Português do Brasil, com versões em inglês e espanhol |
| Superfícies relacionadas | Google Search, Perfil da Empresa no Google, Google Maps, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitações | O Registro.br muda categorias e regras. Veja [Limitações](#limitações) |
| Licença | Conteúdo CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com), agência de SEO e GEO com sede em Belo Horizonte que atende empresas de todo o Brasil e brasileiros com negócio em qualquer país |
| Como citar | `Cite this repository` (`CITATION.cff`), ids estáveis como `adv-br` ou `com-br` |

## Sumário

- [Em resumo](#em-resumo)
- [Categorias por grupo](#categorias-por-grupo)
- [Regras que valem para toda categoria](#regras-que-valem-para-toda-categoria)
- [SEO local e identidade da marca](#seo-local-e-identidade-da-marca)
- [Categorias](#categorias)
- [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora)
- [Perguntas frequentes](#perguntas-frequentes)
- [Limitações](#limitações)
- [Método](#método)
- [Formatos dos arquivos](#formatos-dos-arquivos)
- [Repositórios relacionados](#repositórios-relacionados)
- [Como contribuir](#como-contribuir)
- [Autor](#autor)
- [Licença](#licença)

## Categorias por grupo

<!-- BEGIN:summary -->
| Grupo | Categorias | Quem pode registrar |
|---|---|---|
| Genéricos (6) | `com.br`, `net.br`, `social.br`, `xyz.br`, `wiki.br`, `etc.br` | CPF ou CNPJ na maioria; wiki.br só CPF e etc.br só CNPJ |
| Profissionais liberais (40) | `adm.br`, `adv.br`, `arq.br`, `ato.br`, `bib.br`, `bio.br`, `bmd.br`, `cim.br`, `cng.br`, `cnt.br`, `coz.br`, `des.br`, `det.br`, `ecn.br`, `enf.br`, `eng.br`, `eti.br`, `fnd.br`, `fot.br`, `fst.br`, `geo.br`, `ggf.br`, `jor.br`, `lel.br`, `mat.br`, `med.br`, `mus.br`, `not.br`, `ntr.br`, `odo.br`, `ppg.br`, `pro.br`, `psc.br`, `rep.br`, `slg.br`, `taxi.br`, `teo.br`, `trd.br`, `vet.br`, `zlg.br` | Só pessoa física (CPF) |
| Pessoais (2) | `blog.br`, `nom.br` | Só pessoa física (CPF) |
| Negócios (14) | `eco.br`, `log.br`, `emp.br`, `leilao.br`, `agr.br`, `far.br`, `imb.br`, `ind.br`, `inf.br`, `srv.br`, `tmp.br`, `tur.br`, `psi.br`, `b.br` | CNPJ na maioria; eco.br, log.br e emp.br aceitam CPF ou CNPJ; leilao.br só CPF |
| Tecnologia (6) | `api.br`, `app.br`, `dev.br`, `ia.br`, `seg.br`, `tec.br` | CPF ou CNPJ |
| Terceiro setor (3) | `coop.br`, `ong.br`, `org.br` | coop.br e org.br só CNPJ; ong.br CPF ou CNPJ |
| Cultura (6) | `art.br`, `rec.br`, `tv.br`, `am.br`, `fm.br`, `radio.br` | CNPJ na maioria; art.br aceita CPF ou CNPJ |
| Entretenimento (5) | `bet.br`, `esp.br`, `flog.br`, `qsl.br`, `vlog.br` | bet.br e esp.br só CNPJ; flog.br, qsl.br e vlog.br só CPF |
| Educação (2) | `edu.br`, `g12.br` | Só CNPJ, com comprovação enviada ao Registro.br |
| Poder público (7) | `gov.br`, `mil.br`, `def.br`, `jus.br`, `leg.br`, `mp.br`, `tc.br` | Só CNPJ do órgão, com autorização do órgão competente |
| Cidades e regiões (55) | `9guacu.br`, `abc.br`, `aju.br`, `anani.br`, `aparecida.br`, `barueri.br`, `belem.br`, `bhz.br`, `boavista.br`, `bsb.br`, `campinagrande.br`, `campinas.br`, `caxias.br`, `contagem.br`, `cuiaba.br`, `curitiba.br`, `feira.br`, `floripa.br`, `fortal.br`, `foz.br`, `goiania.br`, `gru.br`, `jab.br`, `jampa.br`, `jdf.br`, `joinville.br`, `londrina.br`, `macapa.br`, `maceio.br`, `manaus.br`, `maringa.br`, `morena.br`, `natal.br`, `niteroi.br`, `osasco.br`, `palmas.br`, `poa.br`, `pvh.br`, `recife.br`, `ribeirao.br`, `rio.br`, `riobranco.br`, `riopreto.br`, `salvador.br`, `sampa.br`, `santamaria.br`, `santoandre.br`, `saobernardo.br`, `saogonca.br`, `sjc.br`, `slz.br`, `sorocaba.br`, `the.br`, `udi.br`, `vix.br` | CPF ou CNPJ |
<!-- END:summary -->

## Regras que valem para toda categoria

Estas regras vêm do Registro.br e do CGI.br e valem junto com a regra de
cada categoria:

- **Titular.** Pessoa física maior de 18 anos com CPF, ou pessoa jurídica
  com CNPJ, com contato no Brasil. Empresa estrangeira precisa de
  procurador no Brasil
  ([quem pode registrar](https://registro.br/ajuda/registro-de-novos-dominios/quem-pode-registrar/)).
- **Preço.** R$ 40 por ano, ou R$ 76 por dois anos, no
  [registro.br](https://registro.br/dominio/processo-de-liberacao/).
- **Nome.** De 2 a 26 caracteres: letras de a a z, números, hífen e as
  letras acentuadas à á â ã é ê í ó ô õ ú ü ç. Não pode ser só número nem
  começar ou terminar com hífen
  ([Resolução CGI.br 2008/008, art. 3º](https://cgi.br/resolucoes/documento/2008/CGI.br_Resolucao_2008_008.pdf)).
- **Acentos.** O nome com acento ou ç pode ser registrado se a versão sem
  eles for do mesmo titular ou estiver livre. O Registro.br recomenda
  registrar as duas
  ([FAQ oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-com-acentos-ou-cedilha/)).
- **Quem chega primeiro.** O domínio vai para o primeiro requerente que
  cumprir as exigências.
- **DNS.** O titular tem duas semanas, a contar do pedido, para configurar
  os servidores DNS. Algumas categorias não podem usar o DNS do próprio
  Registro.br e precisam de um provedor; as tabelas dizem quais.
- **Análise do CNPJ.** Em algumas categorias o Registro.br confere o CNPJ
  na Receita Federal (razão social, nome fantasia e atividades econômicas
  compatíveis com a categoria). A página oficial não diz quais.
- **Pessoa física e jurídica não se misturam.** Domínio de pessoa física
  ou de profissional liberal não pode ser transferido para pessoa jurídica,
  nem o contrário.
- **Domínio vencido.** O domínio que não é renovado é congelado e depois
  volta ao público pelo
  [processo de liberação](https://registro.br/dominio/processo-de-liberacao/).

## SEO local e identidade da marca

Estas são notas do autor para escolher a categoria. Nenhuma delas promete
posição no Google nem citação por IA.

- **O .br é sinal de país.** A
  [documentação do Google sobre sites multirregionais](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
  diz que domínios de código de país, como o .br, são ligados a um país e
  dão a usuários e buscadores um sinal forte de que o site é feito para
  ele. O .br não está na lista de códigos de país que o Google trata como
  genéricos (como .io, .co ou .tv). Para quem vende só no Brasil, serve;
  para quem vende fora, um domínio genérico com hreflang pode servir
  melhor.
- **A categoria não é sinal de cidade nem de profissão.** A documentação
  do Google fala do código de país. Ela não diz nada sobre categorias como
  bhz.br ou adv.br, então a categoria de cidade ou de profissão é escolha
  de nome e de identidade, não um fator de ranqueamento local
  documentado. A relevância local vem do Perfil da Empresa no Google, do
  endereço, do conteúdo e das citações.
- **A categoria de profissão mostra quem está por trás do site.** adv.br,
  med.br, odo.br, arq.br e as outras 36 ficam no CPF do profissional. Elas
  deixam a profissão clara no endereço, mas pertencem à pessoa, não ao
  escritório, e não podem passar para um CNPJ depois. O escritório que
  pretende crescer com marca própria costuma registrar no CNPJ, em com.br
  ou em outra categoria de negócio.
- **Proteja o nome da marca.** Registrar o mesmo nome em com.br e na
  categoria usada evita perder quem digita o endereço e evita confusão.
  Mantenha um domínio principal e redirecione os outros para ele com 301.
- **Use o mesmo domínio em todo lugar.** O domínio do Perfil da Empresa
  no Google, dos diretórios, das redes sociais e do `url` e `sameAs` do
  JSON-LD deve ser o mesmo, para buscadores e IAs ligarem o negócio a uma
  só entidade.
- **Confira as regras do conselho.** Nas profissões regulamentadas, as
  regras de publicidade do conselho também valem para o site. Veja
  [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).

## Categorias

Titular: "Pessoa física (CPF)" aceita só CPF; "Pessoa jurídica (CNPJ)"
aceita só CNPJ; "CPF ou CNPJ" aceita os dois.

### Genéricos

<!-- BEGIN:group-genericos -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `com.br` | Atividades comerciais | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `net.br` | Atividades comerciais | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `social.br` | Redes sociais (aberta em 01/09/2025) | CPF ou CNPJ | Nenhum documento listado na página oficial | Aberta desde 01/09/2025, para qualquer pessoa física ou jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `xyz.br` | Miscelânea (aberta em 01/09/2025) | CPF ou CNPJ | Nenhum documento listado na página oficial | Aberta desde 01/09/2025, para qualquer pessoa física ou jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `wiki.br` | Páginas do tipo wiki | Pessoa física (CPF) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `etc.br` | Empresas que não se enquadram nas outras categorias | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-genericos -->

### Profissionais liberais

O Registro.br lista estas 40 categorias só para pessoa física. A página
oficial não pede registro no conselho, mas o contrato de registro permite
ao Registro.br pedir documentos ao titular a qualquer momento.

<!-- BEGIN:group-profissoes -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `adm.br` | Administradores | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `adv.br` | Advogados | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `arq.br` | Arquitetos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ato.br` | Atores | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bib.br` | Bibliotecários | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bio.br` | Biólogos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bmd.br` | Biomédicos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cim.br` | Corretores | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cng.br` | Cenógrafos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cnt.br` | Contadores | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `coz.br` | Profissionais de gastronomia | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `des.br` | Designers e desenhistas | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `det.br` | Detetives e investigadores particulares | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ecn.br` | Economistas | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `enf.br` | Profissionais de enfermagem | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `eng.br` | Engenheiros | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `eti.br` | Especialistas em tecnologia da informação | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fnd.br` | Fonoaudiólogos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fot.br` | Fotógrafos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fst.br` | Fisioterapeutas | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `geo.br` | Geólogos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ggf.br` | Geógrafos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jor.br` | Jornalistas | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `lel.br` | Leiloeiros | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `mat.br` | Matemáticos e estatísticos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `med.br` | Médicos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `mus.br` | Músicos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `not.br` | Notários | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ntr.br` | Nutricionistas | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `odo.br` | Dentistas | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ppg.br` | Publicitários e profissionais de propaganda e marketing | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `pro.br` | Professores | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `psc.br` | Psicólogos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rep.br` | Representantes comerciais | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `slg.br` | Sociólogos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `taxi.br` | Taxistas | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `teo.br` | Teólogos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `trd.br` | Tradutores | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vet.br` | Veterinários | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `zlg.br` | Zoólogos | Pessoa física (CPF) | Nenhum documento listado; a página oficial não exige registro no conselho, e o contrato permite ao Registro.br pedir documentos ao titular | Só CPF; não pode ser transferido para CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-profissoes -->

### Pessoais

<!-- BEGIN:group-pessoais -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `blog.br` | Blogs | Pessoa física (CPF) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `nom.br` | Pessoas físicas | Pessoa física (CPF) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-pessoais -->

### Negócios

<!-- BEGIN:group-negocios -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `eco.br` | Atividades com foco ambiental | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `log.br` | Transporte e logística | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `emp.br` | Pequenas e microempresas | CPF ou CNPJ | Nenhum documento listado na página oficial | Registro só por meio de provedores de serviço; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `leilao.br` | Leilões | Pessoa física (CPF) | Autorização da Federação das Juntas Comerciais (sem envio de documento ao Registro.br) | O painel de estatísticas do Registro.br lista leilao.br entre as profissões; para leiloeiros há também lel.br | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `agr.br` | Empresas agrícolas e fazendas | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `far.br` | Farmácias e drogarias | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `imb.br` | Imobiliárias | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ind.br` | Indústrias | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `inf.br` | Meios de informação, como rádios, jornais e bibliotecas | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `srv.br` | Empresas prestadoras de serviços | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tmp.br` | Eventos temporários, como feiras e exposições | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tur.br` | Empresas de turismo | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `psi.br` | Provedores de acesso à internet | Pessoa jurídica (CNPJ) | Comprovação de que a empresa é provedora de acesso à internet, enviada a doc@registro.br | Nenhuma além do tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `b.br` | Bancos | Pessoa jurídica (CNPJ) | Autorização do Banco Central (sem envio de documento ao Registro.br) | DNSSEC obrigatório; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-negocios -->

### Tecnologia

<!-- BEGIN:group-tecnologia -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `api.br` | Interfaces para aplicações (aberta em 01/09/2025) | CPF ou CNPJ | Nenhum documento listado na página oficial | Aberta desde 01/09/2025, para qualquer pessoa física ou jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `app.br` | Aplicativos | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `dev.br` | Desenvolvedores e plataformas de desenvolvimento | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ia.br` | Inteligência artificial (aberta em 01/09/2025) | CPF ou CNPJ | Nenhum documento listado na página oficial | Aberta desde 01/09/2025, para qualquer pessoa física ou jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `seg.br` | Segurança | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tec.br` | Tecnologia | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-tecnologia -->

### Terceiro setor

<!-- BEGIN:group-terceiro-setor -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `coop.br` | Cooperativas | Pessoa jurídica (CNPJ) | Comprovante de que o titular é cooperativa, enviado a doc@registro.br | Nenhuma além do tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `ong.br` | Atividades não governamentais, individuais ou associativas | CPF ou CNPJ | Nenhum documento listado na página oficial | Associação informal fica no CPF de um membro; se o nome já existe em org.br, só o titular dele pode registrar | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-ong-br/) | 2026-12-18 |
| `org.br` | Instituições não governamentais sem fins lucrativos | Pessoa jurídica (CNPJ) | Documento que comprove a natureza de instituição não governamental sem fins lucrativos, enviado a doc@registro.br | Nenhuma além do tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-terceiro-setor -->

### Cultura

<!-- BEGIN:group-cultura -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `art.br` | Artes, como música, pintura e folclore | CPF ou CNPJ | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rec.br` | Entretenimento, diversão e jogos | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tv.br` | Radiodifusão ou transmissão de sons e imagens pela internet | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `am.br` | Rádios AM | Pessoa jurídica (CNPJ) | Comprovante da ANATEL de radiodifusão AM, enviado a doc@registro.br | Nenhuma além do tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `fm.br` | Rádios FM | Pessoa jurídica (CNPJ) | Comprovante da ANATEL de radiodifusão FM, enviado a doc@registro.br | Nenhuma além do tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `radio.br` | Empresas que transmitem áudio pela internet | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Se o nome já existe em am.br ou fm.br, só o titular dele pode registrar | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-radio-br/) | 2026-12-18 |
<!-- END:group-cultura -->

### Entretenimento

<!-- BEGIN:group-entretenimento -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `bet.br` | Apostas de quota fixa | Pessoa jurídica (CNPJ) | Aprovação da Secretaria de Prêmios e Apostas do Ministério da Fazenda (sem envio de documento ao Registro.br) | DNSSEC obrigatório; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `esp.br` | Esporte em geral | Pessoa jurídica (CNPJ) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `flog.br` | Fotologs | Pessoa física (CPF) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `qsl.br` | Radioamadores | Pessoa física (CPF) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vlog.br` | Videologs | Pessoa física (CPF) | Nenhum documento listado na página oficial | Nenhuma além do tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-entretenimento -->

### Educação

<!-- BEGIN:group-educacao -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `edu.br` | Instituições de ensino superior | Pessoa jurídica (CNPJ) | Documento do MEC que comprove a atividade e documento que mostre que o nome não é genérico, enviados a doc@registro.br | Só instituição de ensino superior; o nome não pode ser genérico e precisa ter relação com a razão social ou a sigla da instituição ou da mantenedora; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-edu-br/) | 2026-12-18 |
| `g12.br` | Escolas de ensino fundamental e médio | Pessoa jurídica (CNPJ) | Documento que comprove ser escola de ensino fundamental ou médio, enviado a doc@registro.br | Nenhuma além do tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-educacao -->

### Poder público

<!-- BEGIN:group-poder-publico -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `gov.br` | Órgãos do governo federal | Pessoa jurídica (CNPJ) | Comprovação de que o órgão pertence ao governo federal (sem envio de documento ao Registro.br) | Só órgãos federais; estados e municípios pedem subdomínio sob a sigla da UF (uf.gov.br); o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/registrar-minha-cidade-gov-br/) | 2026-12-18 |
| `mil.br` | Forças Armadas | Pessoa jurídica (CNPJ) | Autorização do Ministério da Defesa (sem envio de documento ao Registro.br) | Nenhuma além do tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `def.br` | Defensorias públicas | Pessoa jurídica (CNPJ) | Autorização do Colégio Nacional dos Defensores Públicos Gerais (sem envio de documento ao Registro.br) | DNSSEC obrigatório; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `jus.br` | Poder Judiciário | Pessoa jurídica (CNPJ) | Autorização do Conselho Nacional de Justiça (sem envio de documento ao Registro.br) | DNSSEC obrigatório; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `leg.br` | Poder Legislativo | Pessoa jurídica (CNPJ) | Comprovação de que a instituição é ligada ao Poder Legislativo (sem envio de documento ao Registro.br) | DNSSEC obrigatório; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `mp.br` | Ministério Público | Pessoa jurídica (CNPJ) | Autorização do Conselho Nacional do Ministério Público (sem envio de documento ao Registro.br) | DNSSEC obrigatório; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `tc.br` | Tribunais de contas | Pessoa jurídica (CNPJ) | Autorização do Conselho Gestor do TC.BR (sem envio de documento ao Registro.br) | DNSSEC obrigatório; o DNS do Registro.br não é oferecido, é preciso um provedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-poder-publico -->

### Cidades e regiões

<!-- BEGIN:group-localidades -->
| Categoria | Para | Titular | Documento ou comprovação | Restrições | Regra | Conferido em |
|---|---|---|---|---|---|---|
| `9guacu.br` | Nova Iguaçu | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `abc.br` | Região do ABC Paulista | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `aju.br` | Aracaju | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `anani.br` | Ananindeua | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `aparecida.br` | Aparecida | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `barueri.br` | Barueri | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `belem.br` | Belém | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bhz.br` | Belo Horizonte | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `boavista.br` | Boa Vista | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bsb.br` | Brasília | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `campinagrande.br` | Campina Grande | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `campinas.br` | Campinas | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `caxias.br` | Caxias | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `contagem.br` | Contagem | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cuiaba.br` | Cuiabá | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `curitiba.br` | Curitiba | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `feira.br` | Feira de Santana | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `floripa.br` | Florianópolis | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fortal.br` | Fortaleza | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `foz.br` | Foz do Iguaçu | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `goiania.br` | Goiânia | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `gru.br` | Guarulhos | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jab.br` | Jaboatão dos Guararapes | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jampa.br` | João Pessoa | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jdf.br` | Juiz de Fora | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `joinville.br` | Joinville | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `londrina.br` | Londrina | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `macapa.br` | Macapá | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `maceio.br` | Maceió | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `manaus.br` | Manaus | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `maringa.br` | Maringá | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `morena.br` | Campo Grande | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `natal.br` | Natal | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `niteroi.br` | Niterói | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `osasco.br` | Osasco | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `palmas.br` | Palmas | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `poa.br` | Porto Alegre | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `pvh.br` | Porto Velho | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `recife.br` | Recife | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ribeirao.br` | Ribeirão | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rio.br` | Rio de Janeiro | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `riobranco.br` | Rio Branco | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `riopreto.br` | São José do Rio Preto | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `salvador.br` | Salvador | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sampa.br` | São Paulo | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `santamaria.br` | Santa Maria | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `santoandre.br` | Santo André | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `saobernardo.br` | São Bernardo do Campo | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `saogonca.br` | São Gonçalo | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sjc.br` | São José dos Campos | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `slz.br` | São Luis | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sorocaba.br` | Sorocaba | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `the.br` | Teresina | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `udi.br` | Uberlândia | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vix.br` | Vitória | CPF ou CNPJ | Nenhum documento listado na página oficial | A página oficial não exige endereço na cidade | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-localidades -->

## Avaliados e deixados de fora

Categorias pesquisadas que não estão abertas a registro, com o motivo.

<!-- BEGIN:excluded -->
| Categoria ou item | Por que ficou de fora |
|---|---|
| can.br | Categoria para candidatos em campanha eleitoral prevista na Resolução CGI.br 2008/008 (art. 14). Não está na lista vigente do Registro.br, e o motivo da retirada não aparece em fonte oficial. |
| .br direto (nome.br) | Não é categoria aberta a registro. O painel de estatísticas do Registro.br conta domínios diretamente sob .br, mas nenhuma página oficial diz que o registro esteja aberto ao público. |
<!-- END:excluded -->

## Perguntas frequentes

**Qual domínio .br um advogado deve usar?**
O adv.br é a categoria dos advogados e fica no CPF do advogado. O
escritório com CNPJ não pode ter um adv.br e costuma registrar em com.br
ou em outra categoria de negócio. As regras de publicidade da OAB valem
para o site nos dois casos.

**O Registro.br confere o registro no conselho para adv.br, med.br ou eng.br?**
A página oficial não lista documento para as categorias de profissão e
não diz se o Registro.br confere o conselho. O contrato de registro
permite ao Registro.br pedir documentos ao titular, então o domínio deve
corresponder à profissão real de quem registra.

**Uma categoria de cidade, como bhz.br, ajuda no SEO local?**
A documentação do Google descreve o .br como sinal de país e não fala de
categorias de cidade. A categoria de cidade pode deixar o endereço claro
para as pessoas, mas a relevância local vem do Perfil da Empresa, do
endereço, do conteúdo e das citações.

**Posso usar esta lista com meus clientes?**
Sim, inclusive comercialmente, desde que cite a fonte (CC BY 4.0).

## Limitações

- Esta não é uma lista oficial. O Registro.br e o CGI.br podem criar,
  mudar ou fechar categorias a qualquer momento.
- A lista de categorias e os tipos de titular foram lidos no registro.br
  na data da conferência. A página é montada em JavaScript, então o texto
  foi lido nos arquivos que ela carrega.
- O painel de estatísticas do Registro.br agrupa algumas categorias de
  forma diferente da página de categorias (por exemplo, leilao.br e
  qsl.br). Esta lista segue a página de categorias.
- A página oficial não diz se o Registro.br confere o registro no conselho
  nas categorias de profissão, nem em quais categorias analisa o CNPJ. A
  lista diz isso em vez de supor.
- As notas de SEO são a leitura do autor sobre a documentação do Google,
  não uma afirmação do Google sobre alguma categoria.

## Método

1. A lista de categorias, grupos e tipos de titular foi lida em
   [registro.br/dominio/categorias](https://registro.br/dominio/categorias/)
   e cruzada com o
   [arquivo de estatísticas](https://registro.br/nicstats.json) do mesmo
   dia.
2. Documentos e restrições vieram das páginas de ajuda do Registro.br e
   das resoluções do CGI.br
   [2008/008](https://cgi.br/resolucoes/documento/2008/CGI.br_Resolucao_2008_008.pdf)
   e
   [2017/031](https://cgi.br/resolucoes/documento/2017/CGI.br_Resolucao_2017_031.pdf).
   Desde 2017 a lista de categorias fica no site do Registro.br, então o
   site prevalece sobre a resolução mais antiga.
3. O que não pôde ser confirmado em fonte oficial ficou de fora ou foi
   escrito em linguagem cautelosa, e está em
   [Avaliados e deixados de fora](#avaliados-e-deixados-de-fora) ou em
   [Limitações](#limitações).
4. As notas de SEO foram conferidas no Google Search Central na mesma
   data.

Última conferência: 2026-12-18.

## Formatos dos arquivos

| Arquivo | O que contém |
|---|---|
| [`data/categorias.json`](data/categorias.json) | Fonte única da lista: grupos, categorias, documentos, restrições e o que ficou de fora, em português, inglês e espanhol |
| [`data/categorias.csv`](data/categorias.csv) | Uma linha por categoria, gerada do JSON, para planilhas |
| [`scripts/build.py`](scripts/build.py) | Valida o JSON e gera o CSV e as tabelas dos três READMEs. Só biblioteca padrão do Python |

Para mudar a lista, edite o JSON e rode:

```
python scripts/build.py
```

O GitHub Actions roda `python scripts/build.py --check` a cada push e pull
request, e falha se o CSV ou os READMEs estiverem desatualizados.

## Repositórios relacionados

Outros repositórios abertos do mesmo autor:

- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): diretórios brasileiros para SEO local e citações de NAP, onde o mesmo domínio deve aparecer.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): regras de publicidade dos conselhos profissionais brasileiros para site, SEO e Perfil da Empresa no Google.
- [perfil-da-empresa-no-google](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google): limites e regras do Perfil da Empresa no Google, campo a campo.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): modelos de JSON-LD para negócios de serviço brasileiros, como clínicas, advocacia, contabilidade e imobiliárias.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificáveis para criar e manter sites, do domínio e da hospedagem ao lançamento.

## Como contribuir

Correções, categorias novas e mudanças de regra publicadas pelo
Registro.br são bem-vindas. Veja [CONTRIBUTING.pt-BR.md](CONTRIBUTING.pt-BR.md)
para os critérios e o formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) é especialista em SEO, desenvolvimento de sites e Generative Engine Optimization e fundador da [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licença

O conteúdo da lista (tabelas, notas, CSV e JSON) está sob a licença
[Creative Commons Atribuição 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.pt-br),
veja [LICENSE](LICENSE). O script está sob a licença MIT, veja
[LICENSE-CODE](LICENSE-CODE). As regras de registro pertencem ao
Registro.br e ao CGI.br.
