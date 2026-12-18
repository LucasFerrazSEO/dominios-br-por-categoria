[English](CONTRIBUTING.md) · **Português (Brasil)**

# Como contribuir

Obrigado por ajudar a manter esta lista correta. Correções, categorias que
o Registro.br abriu, mudou ou fechou e mudanças de regra são bem-vindas
por [GitHub Issues](https://github.com/LucasFerrazSEO/dominios-br-por-categoria/issues)
ou pull request.

## Critérios de inclusão

Uma categoria ou uma regra só entra na lista se tudo isto for verdade:

1. É uma **categoria de domínio .br** que o Registro.br lista como aberta
   a registro.
2. A regra pode ser **lida em fonte oficial**: registro.br, nic.br ou
   cgi.br.
3. Cada documento ou restrição se apoia em **uma página oficial**. Quando
   a página oficial não diz nada, a lista diz isso.

Post de blog, guia de empresa de hospedagem e página de revenda não valem
como fonte de regra.

## Como sugerir uma mudança

Abra uma issue ou um pull request com:

- a categoria;
- a página oficial e o que ela diz;
- o que mudou e desde quando.

## Pull requests

1. Edite só o `data/categorias.json`. As tabelas dos READMEs e o CSV são
   gerados.
2. Use um `id` novo em kebab-case para categoria nova. Ids existentes não
   mudam.
3. Escreva cada texto nos três idiomas (`pt`, `en`, `es`), sem o
   caractere `|`.
4. Rode `python scripts/build.py` e faça commit dos arquivos que ele
   mudar.

## Regras para as notas

- Diga o que a página oficial diz. Marque qualquer interpretação como
  leitura desta lista.
- Não prometa posição, citação por IA nem qualquer outro resultado.
- Sem link de afiliado, de registrador, de agência ou de consultor.
