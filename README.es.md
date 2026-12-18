[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# dominios-br-por-categoria

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/actions/workflows/validate.yml)

Lista curada de las **categorías de dominio .br** (com.br, adv.br, med.br,
eng.br, arq.br, odo.br, org.br, ind.br, blog.br y las otras 137),
verificada en Registro.br, el registro del dominio .br. Para cada una de
las 146 categorías abiertas al registro indica quién puede registrarla
(persona física con CPF, empresa con CNPJ o ambas), el documento o
comprobante exigido, las restricciones, el enlace a la regla oficial y la
fecha de la verificación, además de notas prácticas para SEO local e
identidad de marca.

Creada y mantenida por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo licencia MIT. Para citarla, use **Cite this repository** en GitHub (`CITATION.cff`).

> **Esta no es una lista oficial.** Las reglas son de Registro.br y del
> CGI.br, que pueden cambiarlas en cualquier momento. Consulte la página
> oficial enlazada antes de registrar un dominio.

## De un vistazo

| | |
|---|---|
| Qué es | Lista curada de las 146 categorías de dominio .br abiertas al registro, con tipo de titular, documento exigido, restricciones y enlace oficial |
| Para quién | Profesionales de SEO, desarrolladores, agencias y profesionales o empresas que eligen un dominio .br en Brasil |
| Qué resuelve | Saber, antes de comprar el dominio, qué categoría .br corresponde a una profesión o negocio, quién puede registrarla y qué pide Registro.br |
| Qué incluye | 11 grupos, 146 categorías con notas en portugués, inglés y español, reglas generales de registro, notas para SEO local e identidad de marca, y el mismo contenido en CSV y JSON |
| Idioma del contenido | Portugués de Brasil, con versiones en inglés y español |
| Superficies relacionadas | Google Search, Perfil de Empresa de Google, Google Maps, AI Overviews, AI Mode, ChatGPT, Gemini |
| Limitaciones | Registro.br cambia sus categorías y reglas. Vea [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con negocio en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables como `adv-br` o `com-br` |

## Índice

- [De un vistazo](#de-un-vistazo)
- [Categorías por grupo](#categorías-por-grupo)
- [Reglas para todas las categorías](#reglas-para-todas-las-categorías)
- [SEO local e identidad de marca](#seo-local-e-identidad-de-marca)
- [Categorías](#categorías)
- [Evaluados y dejados fuera](#evaluados-y-dejados-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de archivo](#formatos-de-archivo)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Categorías por grupo

<!-- BEGIN:summary -->
| Grupo | Categorías | Quién puede registrar |
|---|---|---|
| Genéricos (6) | `com.br`, `net.br`, `social.br`, `xyz.br`, `wiki.br`, `etc.br` | CPF o CNPJ en la mayoría; wiki.br solo CPF y etc.br solo CNPJ |
| Profesionales liberales (40) | `adm.br`, `adv.br`, `arq.br`, `ato.br`, `bib.br`, `bio.br`, `bmd.br`, `cim.br`, `cng.br`, `cnt.br`, `coz.br`, `des.br`, `det.br`, `ecn.br`, `enf.br`, `eng.br`, `eti.br`, `fnd.br`, `fot.br`, `fst.br`, `geo.br`, `ggf.br`, `jor.br`, `lel.br`, `mat.br`, `med.br`, `mus.br`, `not.br`, `ntr.br`, `odo.br`, `ppg.br`, `pro.br`, `psc.br`, `rep.br`, `slg.br`, `taxi.br`, `teo.br`, `trd.br`, `vet.br`, `zlg.br` | Solo persona física (CPF) |
| Personales (2) | `blog.br`, `nom.br` | Solo persona física (CPF) |
| Negocios (14) | `eco.br`, `log.br`, `emp.br`, `leilao.br`, `agr.br`, `far.br`, `imb.br`, `ind.br`, `inf.br`, `srv.br`, `tmp.br`, `tur.br`, `psi.br`, `b.br` | CNPJ en la mayoría; eco.br, log.br y emp.br aceptan CPF o CNPJ; leilao.br solo CPF |
| Tecnología (6) | `api.br`, `app.br`, `dev.br`, `ia.br`, `seg.br`, `tec.br` | CPF o CNPJ |
| Tercer sector (3) | `coop.br`, `ong.br`, `org.br` | coop.br y org.br solo CNPJ; ong.br CPF o CNPJ |
| Cultura (6) | `art.br`, `rec.br`, `tv.br`, `am.br`, `fm.br`, `radio.br` | CNPJ en la mayoría; art.br acepta CPF o CNPJ |
| Entretenimiento (5) | `bet.br`, `esp.br`, `flog.br`, `qsl.br`, `vlog.br` | bet.br y esp.br solo CNPJ; flog.br, qsl.br y vlog.br solo CPF |
| Educación (2) | `edu.br`, `g12.br` | Solo CNPJ, con comprobante enviado a Registro.br |
| Poder público (7) | `gov.br`, `mil.br`, `def.br`, `jus.br`, `leg.br`, `mp.br`, `tc.br` | Solo el CNPJ del órgano, con autorización del órgano competente |
| Ciudades y regiones (55) | `9guacu.br`, `abc.br`, `aju.br`, `anani.br`, `aparecida.br`, `barueri.br`, `belem.br`, `bhz.br`, `boavista.br`, `bsb.br`, `campinagrande.br`, `campinas.br`, `caxias.br`, `contagem.br`, `cuiaba.br`, `curitiba.br`, `feira.br`, `floripa.br`, `fortal.br`, `foz.br`, `goiania.br`, `gru.br`, `jab.br`, `jampa.br`, `jdf.br`, `joinville.br`, `londrina.br`, `macapa.br`, `maceio.br`, `manaus.br`, `maringa.br`, `morena.br`, `natal.br`, `niteroi.br`, `osasco.br`, `palmas.br`, `poa.br`, `pvh.br`, `recife.br`, `ribeirao.br`, `rio.br`, `riobranco.br`, `riopreto.br`, `salvador.br`, `sampa.br`, `santamaria.br`, `santoandre.br`, `saobernardo.br`, `saogonca.br`, `sjc.br`, `slz.br`, `sorocaba.br`, `the.br`, `udi.br`, `vix.br` | CPF o CNPJ |
<!-- END:summary -->

## Reglas para todas las categorías

Estas reglas vienen de Registro.br y del CGI.br y se suman a la regla de
cada categoría:

- **Titular.** Persona física mayor de 18 años con CPF, o empresa con
  CNPJ, con contacto en Brasil. Una empresa extranjera necesita un
  apoderado en Brasil
  ([quién puede registrar](https://registro.br/ajuda/registro-de-novos-dominios/quem-pode-registrar/)).
- **Precio.** R$ 40 por año, o R$ 76 por dos años, en
  [registro.br](https://registro.br/dominio/processo-de-liberacao/).
- **Nombre.** De 2 a 26 caracteres: letras de la a a la z, números, guion
  y las letras acentuadas à á â ã é ê í ó ô õ ú ü ç. No puede ser solo
  números ni empezar o terminar con guion
  ([Resolución CGI.br 2008/008, art. 3](https://cgi.br/resolucoes/documento/2008/CGI.br_Resolucao_2008_008.pdf)).
- **Acentos.** Un nombre con acento o ç puede registrarse si la versión
  sin ellos es del mismo titular o está libre. Registro.br recomienda
  registrar ambas
  ([FAQ oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-com-acentos-ou-cedilha/)).
- **Primero en llegar.** El dominio es para el primer solicitante que
  cumple los requisitos.
- **DNS.** El titular tiene dos semanas desde la solicitud para configurar
  los servidores DNS. Algunas categorías no pueden usar el DNS de
  Registro.br y necesitan un proveedor; las tablas indican cuáles.
- **Análisis del CNPJ.** En algunas categorías Registro.br verifica el
  CNPJ en la Receita Federal (razón social, nombre comercial y actividades
  económicas compatibles con la categoría). La página oficial no dice en
  cuáles.
- **Persona física y empresa no se mezclan.** Un dominio de persona física
  o de profesional no puede transferirse a una empresa, ni al revés.
- **Dominio vencido.** El dominio que no se renueva queda congelado y
  después vuelve al público por el
  [proceso de liberación](https://registro.br/dominio/processo-de-liberacao/).

## SEO local e identidad de marca

Son notas del autor para elegir la categoría. Ninguna promete posiciones
ni citas por IA.

- **El .br es una señal de país.** La
  [documentación de Google sobre sitios multirregionales](https://developers.google.com/search/docs/specialty/international/managing-multi-regional-sites)
  dice que los dominios de código de país, como .br, están ligados a un
  país y dan a usuarios y buscadores una señal fuerte de que el sitio está
  hecho para él. El .br no está en la lista de códigos de país que Google
  trata como genéricos (como .io, .co o .tv). Para quien vende solo en
  Brasil, encaja; para quien vende fuera, un dominio genérico con hreflang
  puede encajar mejor.
- **La categoría no es señal de ciudad ni de profesión.** La documentación
  de Google habla del código de país. No dice nada sobre categorías como
  bhz.br o adv.br, así que una categoría de ciudad o de profesión es una
  elección de nombre e identidad, no un factor de posicionamiento local
  documentado. La relevancia local viene del Perfil de Empresa de Google,
  la dirección, el contenido y las citas.
- **La categoría profesional muestra quién está detrás del sitio.**
  adv.br, med.br, odo.br, arq.br y las otras 36 quedan a nombre del CPF del
  profesional. Dejan clara la profesión en la dirección, pero pertenecen a
  la persona, no al despacho, y no pueden pasar después a un CNPJ. Un
  despacho que quiere crecer con marca propia suele registrar con su CNPJ,
  en com.br u otra categoría de negocio.
- **Proteja el nombre de la marca.** Registrar el mismo nombre en com.br y
  en la categoría usada evita perder a quien escribe la dirección y evita
  confusiones. Mantenga un dominio principal y redirija los demás con 301.
- **Use el mismo dominio en todas partes.** El dominio del Perfil de
  Empresa de Google, de los directorios, de las redes sociales y del `url`
  y `sameAs` del JSON-LD debe ser el mismo, para que buscadores e IA
  asocien el negocio a una sola entidad.
- **Revise las reglas del consejo.** En las profesiones reguladas, las
  reglas de publicidad del consejo también se aplican al sitio. Vea
  [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).

## Categorías

Titular: "Persona física (CPF)" acepta solo CPF; "Persona jurídica (CNPJ)"
acepta solo CNPJ; "CPF o CNPJ" acepta ambos.

### Genéricos

<!-- BEGIN:group-genericos -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `com.br` | Actividades comerciales | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `net.br` | Actividades comerciales | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `social.br` | Redes sociales (abierta desde el 01/09/2025) | CPF o CNPJ | Ningún documento indicado en la página oficial | Abierta desde el 01/09/2025 para cualquier persona física o jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `xyz.br` | Miscelánea (abierta desde el 01/09/2025) | CPF o CNPJ | Ningún documento indicado en la página oficial | Abierta desde el 01/09/2025 para cualquier persona física o jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `wiki.br` | Páginas tipo wiki | Persona física (CPF) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `etc.br` | Empresas que no encajan en las demás categorías | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-genericos -->

### Profesionales liberales

Registro.br ofrece estas 40 categorías solo a personas físicas. La página
oficial no pide registro en el consejo, pero el contrato de registro
permite a Registro.br pedir documentos al titular en cualquier momento.

<!-- BEGIN:group-profissoes -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `adm.br` | Administradores | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `adv.br` | Abogados | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `arq.br` | Arquitectos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ato.br` | Actores | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bib.br` | Bibliotecarios | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bio.br` | Biólogos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bmd.br` | Biomédicos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cim.br` | Corredores | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cng.br` | Escenógrafos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cnt.br` | Contadores | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `coz.br` | Profesionales de gastronomía | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `des.br` | Diseñadores y dibujantes | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `det.br` | Detectives e investigadores privados | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ecn.br` | Economistas | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `enf.br` | Profesionales de enfermería | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `eng.br` | Ingenieros | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `eti.br` | Especialistas en tecnología de la información | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fnd.br` | Fonoaudiólogos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fot.br` | Fotógrafos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fst.br` | Fisioterapeutas | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `geo.br` | Geólogos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ggf.br` | Geógrafos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jor.br` | Periodistas | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `lel.br` | Martilleros | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `mat.br` | Matemáticos y estadísticos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `med.br` | Médicos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `mus.br` | Músicos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `not.br` | Notarios | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ntr.br` | Nutricionistas | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `odo.br` | Dentistas | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ppg.br` | Publicistas y profesionales de publicidad y marketing | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `pro.br` | Profesores | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `psc.br` | Psicólogos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rep.br` | Representantes comerciales | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `slg.br` | Sociólogos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `taxi.br` | Taxistas | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `teo.br` | Teólogos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `trd.br` | Traductores | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vet.br` | Veterinarios | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `zlg.br` | Zoólogos | Persona física (CPF) | Ningún documento indicado; la página oficial no exige registro en el consejo, y el contrato permite a Registro.br pedir documentos al titular | Solo CPF; no puede transferirse a un CNPJ | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-profissoes -->

### Personales

<!-- BEGIN:group-pessoais -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `blog.br` | Blogs | Persona física (CPF) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `nom.br` | Personas físicas | Persona física (CPF) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-pessoais -->

### Negocios

<!-- BEGIN:group-negocios -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `eco.br` | Actividades con enfoque ambiental | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `log.br` | Transporte y logística | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `emp.br` | Pequeñas y microempresas | CPF o CNPJ | Ningún documento indicado en la página oficial | Registro solo a través de proveedores de servicios; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `leilao.br` | Subastas | Persona física (CPF) | Autorización de la Federación de las Juntas Comerciales (sin envío de documento a Registro.br) | El panel de estadísticas de Registro.br incluye leilao.br entre las profesiones; para martilleros también existe lel.br | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `agr.br` | Empresas agrícolas y haciendas | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `far.br` | Farmacias y droguerías | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `imb.br` | Inmobiliarias | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ind.br` | Industrias | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `inf.br` | Medios de información, como radios, periódicos y bibliotecas | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `srv.br` | Empresas de servicios | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tmp.br` | Eventos temporales, como ferias y exposiciones | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tur.br` | Empresas de turismo | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `psi.br` | Proveedores de acceso a internet | Persona jurídica (CNPJ) | Comprobante de que la empresa es proveedora de acceso a internet, enviado a doc@registro.br | Ninguna además del tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `b.br` | Bancos | Persona jurídica (CNPJ) | Autorización del Banco Central (sin envío de documento a Registro.br) | DNSSEC obligatorio; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-negocios -->

### Tecnología

<!-- BEGIN:group-tecnologia -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `api.br` | Interfaces de aplicaciones (abierta desde el 01/09/2025) | CPF o CNPJ | Ningún documento indicado en la página oficial | Abierta desde el 01/09/2025 para cualquier persona física o jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `app.br` | Aplicaciones | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `dev.br` | Desarrolladores y plataformas de desarrollo | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ia.br` | Inteligencia artificial (abierta desde el 01/09/2025) | CPF o CNPJ | Ningún documento indicado en la página oficial | Abierta desde el 01/09/2025 para cualquier persona física o jurídica | [oficial](https://registro.br/noticias/novas-categorias-de-registro-do-br/) | 2026-12-18 |
| `seg.br` | Seguridad | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tec.br` | Tecnología | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-tecnologia -->

### Tercer sector

<!-- BEGIN:group-terceiro-setor -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `coop.br` | Cooperativas | Persona jurídica (CNPJ) | Comprobante de que el titular es una cooperativa, enviado a doc@registro.br | Ninguna además del tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `ong.br` | Actividades no gubernamentales, individuales o asociativas | CPF o CNPJ | Ningún documento indicado en la página oficial | Una asociación informal queda a nombre del CPF de un miembro; si el nombre ya existe en org.br, solo su titular puede registrarlo | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-ong-br/) | 2026-12-18 |
| `org.br` | Instituciones no gubernamentales sin fines de lucro | Persona jurídica (CNPJ) | Documento que compruebe que es una institución no gubernamental sin fines de lucro, enviado a doc@registro.br | Ninguna además del tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-terceiro-setor -->

### Cultura

<!-- BEGIN:group-cultura -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `art.br` | Artes, como música, pintura y folclore | CPF o CNPJ | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rec.br` | Entretenimiento, diversión y juegos | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `tv.br` | Radiodifusión o transmisión de sonido e imagen por internet | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `am.br` | Radios AM | Persona jurídica (CNPJ) | Comprobante de ANATEL de radiodifusión AM, enviado a doc@registro.br | Ninguna además del tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `fm.br` | Radios FM | Persona jurídica (CNPJ) | Comprobante de ANATEL de radiodifusión FM, enviado a doc@registro.br | Ninguna además del tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `radio.br` | Empresas que transmiten audio por internet | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Si el nombre ya existe en am.br o fm.br, solo su titular puede registrarlo | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-radio-br/) | 2026-12-18 |
<!-- END:group-cultura -->

### Entretenimiento

<!-- BEGIN:group-entretenimento -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `bet.br` | Apuestas de cuota fija | Persona jurídica (CNPJ) | Aprobación de la Secretaría de Premios y Apuestas del Ministerio de Hacienda (sin envío de documento a Registro.br) | DNSSEC obligatorio; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `esp.br` | Deporte en general | Persona jurídica (CNPJ) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `flog.br` | Fotologs | Persona física (CPF) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `qsl.br` | Radioaficionados | Persona física (CPF) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vlog.br` | Videologs | Persona física (CPF) | Ningún documento indicado en la página oficial | Ninguna además del tipo de titular | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-entretenimento -->

### Educación

<!-- BEGIN:group-educacao -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `edu.br` | Instituciones de educación superior | Persona jurídica (CNPJ) | Documento del MEC que compruebe la actividad y documento que muestre que el nombre no es genérico, enviados a doc@registro.br | Solo instituciones de educación superior; el nombre no puede ser genérico y debe relacionarse con la razón social o la sigla de la institución o de su mantenedora; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/dominio-edu-br/) | 2026-12-18 |
| `g12.br` | Escuelas de educación primaria y secundaria | Persona jurídica (CNPJ) | Documento que compruebe que es escuela de educación primaria o secundaria, enviado a doc@registro.br | Ninguna además del tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-educacao -->

### Poder público

<!-- BEGIN:group-poder-publico -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `gov.br` | Órganos del gobierno federal | Persona jurídica (CNPJ) | Comprobante de que el órgano pertenece al gobierno federal (sin envío de documento a Registro.br) | Solo órganos federales; estados y municipios piden subdominio bajo la sigla del estado (uf.gov.br); el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/registrar-minha-cidade-gov-br/) | 2026-12-18 |
| `mil.br` | Fuerzas Armadas | Persona jurídica (CNPJ) | Autorización del Ministerio de Defensa (sin envío de documento a Registro.br) | Ninguna además del tipo de titular | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `def.br` | Defensorías públicas | Persona jurídica (CNPJ) | Autorización del Colegio Nacional de Defensores Públicos Generales (sin envío de documento a Registro.br) | DNSSEC obligatorio; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `jus.br` | Poder Judicial | Persona jurídica (CNPJ) | Autorización del Consejo Nacional de Justicia (sin envío de documento a Registro.br) | DNSSEC obligatorio; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `leg.br` | Poder Legislativo | Persona jurídica (CNPJ) | Comprobante de que la institución pertenece al Poder Legislativo (sin envío de documento a Registro.br) | DNSSEC obligatorio; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `mp.br` | Ministerio Público | Persona jurídica (CNPJ) | Autorización del Consejo Nacional del Ministerio Público (sin envío de documento a Registro.br) | DNSSEC obligatorio; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
| `tc.br` | Tribunales de cuentas | Persona jurídica (CNPJ) | Autorización del Consejo Gestor de TC.BR (sin envío de documento a Registro.br) | DNSSEC obligatorio; el DNS de Registro.br no se ofrece, hace falta un proveedor | [oficial](https://registro.br/ajuda/registro-de-novos-dominios/categorias-envio-documentacao/) | 2026-12-18 |
<!-- END:group-poder-publico -->

### Ciudades y regiones

<!-- BEGIN:group-localidades -->
| Categoría | Para | Titular | Documento o comprobante | Restricciones | Regla | Verificado el |
|---|---|---|---|---|---|---|
| `9guacu.br` | Nova Iguaçu | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `abc.br` | Región del ABC Paulista | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `aju.br` | Aracaju | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `anani.br` | Ananindeua | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `aparecida.br` | Aparecida | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `barueri.br` | Barueri | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `belem.br` | Belém | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bhz.br` | Belo Horizonte | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `boavista.br` | Boa Vista | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `bsb.br` | Brasília | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `campinagrande.br` | Campina Grande | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `campinas.br` | Campinas | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `caxias.br` | Caxias | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `contagem.br` | Contagem | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `cuiaba.br` | Cuiabá | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `curitiba.br` | Curitiba | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `feira.br` | Feira de Santana | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `floripa.br` | Florianópolis | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `fortal.br` | Fortaleza | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `foz.br` | Foz do Iguaçu | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `goiania.br` | Goiânia | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `gru.br` | Guarulhos | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jab.br` | Jaboatão dos Guararapes | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jampa.br` | João Pessoa | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `jdf.br` | Juiz de Fora | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `joinville.br` | Joinville | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `londrina.br` | Londrina | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `macapa.br` | Macapá | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `maceio.br` | Maceió | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `manaus.br` | Manaus | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `maringa.br` | Maringá | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `morena.br` | Campo Grande | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `natal.br` | Natal | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `niteroi.br` | Niterói | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `osasco.br` | Osasco | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `palmas.br` | Palmas | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `poa.br` | Porto Alegre | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `pvh.br` | Porto Velho | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `recife.br` | Recife | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `ribeirao.br` | Ribeirão | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `rio.br` | Rio de Janeiro | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `riobranco.br` | Rio Branco | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `riopreto.br` | São José do Rio Preto | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `salvador.br` | Salvador | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sampa.br` | São Paulo | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `santamaria.br` | Santa Maria | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `santoandre.br` | Santo André | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `saobernardo.br` | São Bernardo do Campo | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `saogonca.br` | São Gonçalo | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sjc.br` | São José dos Campos | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `slz.br` | São Luis | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `sorocaba.br` | Sorocaba | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `the.br` | Teresina | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `udi.br` | Uberlândia | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
| `vix.br` | Vitória | CPF o CNPJ | Ningún documento indicado en la página oficial | La página oficial no exige domicilio en la ciudad | [oficial](https://registro.br/dominio/categorias/) | 2026-12-18 |
<!-- END:group-localidades -->

## Evaluados y dejados fuera

Categorías investigadas que no están abiertas al registro, con el motivo.

<!-- BEGIN:excluded -->
| Categoría o elemento | Por qué quedó fuera |
|---|---|
| can.br | Categoría para candidatos en campaña electoral prevista en la Resolución CGI.br 2008/008 (art. 14). No está en la lista vigente de Registro.br, y ninguna fuente oficial explica por qué se retiró. |
| .br direto (nome.br) | No es una categoría abierta al registro. El panel de estadísticas de Registro.br cuenta dominios directamente bajo .br, pero ninguna página oficial dice que el registro esté abierto al público. |
<!-- END:excluded -->

## Preguntas frecuentes

**¿Qué dominio .br debe usar un abogado?**
adv.br es la categoría de los abogados y queda a nombre del CPF del
abogado. Un despacho con CNPJ no puede tener un adv.br y suele registrar
en com.br u otra categoría de negocio. Las reglas de publicidad de la OAB
se aplican al sitio en ambos casos.

**¿Registro.br verifica el registro en el consejo para adv.br, med.br o eng.br?**
La página oficial no indica documentos para las categorías profesionales
ni dice si Registro.br verifica el consejo. El contrato de registro le
permite pedir documentos al titular, así que el dominio debe corresponder
a la profesión real de quien lo registra.

**¿Una categoría de ciudad, como bhz.br, ayuda al SEO local?**
La documentación de Google describe el .br como señal de país y no habla
de categorías de ciudad. Una categoría de ciudad puede dejar clara la
dirección para las personas, pero la relevancia local viene del Perfil de
Empresa, la dirección, el contenido y las citas.

**¿Puedo usar esta lista con mis clientes?**
Sí, también con fines comerciales, siempre que cite la fuente (CC BY 4.0).

## Limitaciones

- Esta no es una lista oficial. Registro.br y el CGI.br pueden crear,
  cambiar o cerrar categorías en cualquier momento.
- La lista de categorías y los tipos de titular se leyeron en registro.br
  en la fecha de verificación. La página se genera con JavaScript, así que
  el texto se leyó en los archivos que carga.
- El panel de estadísticas de Registro.br agrupa algunas categorías de
  forma distinta a la página de categorías (por ejemplo, leilao.br y
  qsl.br). Esta lista sigue la página de categorías.
- La página oficial no dice si Registro.br verifica el registro en el
  consejo en las categorías profesionales, ni en qué categorías analiza el
  CNPJ. La lista lo dice en lugar de suponer.
- Las notas de SEO son la lectura del autor de la documentación de Google,
  no una afirmación de Google sobre ninguna categoría.

## Método

1. La lista de categorías, grupos y tipos de titular se leyó en
   [registro.br/dominio/categorias](https://registro.br/dominio/categorias/)
   y se cruzó con el
   [archivo de estadísticas](https://registro.br/nicstats.json) del mismo
   día.
2. Documentos y restricciones salieron de las páginas de ayuda de
   Registro.br y de las resoluciones del CGI.br
   [2008/008](https://cgi.br/resolucoes/documento/2008/CGI.br_Resolucao_2008_008.pdf)
   y
   [2017/031](https://cgi.br/resolucoes/documento/2017/CGI.br_Resolucao_2017_031.pdf).
   Desde 2017 la lista de categorías vive en el sitio de Registro.br, así
   que el sitio prevalece sobre la resolución anterior.
3. Lo que no se pudo confirmar en fuente oficial quedó fuera o se escribió
   con lenguaje prudente, y está en
   [Evaluados y dejados fuera](#evaluados-y-dejados-fuera) o en
   [Limitaciones](#limitaciones).
4. Las notas de SEO se verificaron en Google Search Central en la misma
   fecha.

Última verificación: 2026-12-18.

## Formatos de archivo

| Archivo | Qué contiene |
|---|---|
| [`data/categorias.json`](data/categorias.json) | Fuente única de la lista: grupos, categorías, documentos, restricciones y lo que quedó fuera, en portugués, inglés y español |
| [`data/categorias.csv`](data/categorias.csv) | Una fila por categoría, generada a partir del JSON, para hojas de cálculo |
| [`scripts/build.py`](scripts/build.py) | Valida el JSON y genera el CSV y las tablas de los tres README. Solo biblioteca estándar de Python |

Para cambiar la lista, edite el JSON y ejecute:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si el CSV o los README están desactualizados.

## Repositorios relacionados

Otros repositorios abiertos del mismo autor:

- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): directorios brasileños para SEO local y citas NAP, donde debe aparecer el mismo dominio.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): reglas de publicidad de los consejos profesionales de Brasil para sitios web, SEO y Perfil de Empresa de Google.
- [perfil-da-empresa-no-google](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google): límites y reglas del Perfil de Empresa de Google, campo por campo.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): plantillas JSON-LD para negocios de servicios brasileños, como clínicas, abogacía, contabilidad e inmobiliarias.
- [website-seo-geo-checklists](https://github.com/LucasFerrazSEO/website-seo-geo-checklists): 20 checklists verificables para crear y mantener sitios web, del dominio y el hosting al lanzamiento.

## Cómo contribuir

Correcciones, categorías nuevas y cambios de reglas publicados por
Registro.br son bienvenidos. Vea [CONTRIBUTING.md](CONTRIBUTING.md) para
los criterios y el formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization, y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, notas, CSV y JSON) está bajo la licencia
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
vea [LICENSE](LICENSE). El script está bajo la licencia MIT, vea
[LICENSE-CODE](LICENSE-CODE). Las reglas de registro pertenecen a
Registro.br y al CGI.br.
