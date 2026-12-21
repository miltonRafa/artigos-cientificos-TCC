# Auditoria técnica — reexecução de 18/12/2026

## Evidências confirmadas

- O pipeline está no commit `87dfd0bd7fc33de6751ae29f0f2d8b0a29726c40`,
  em Windows com CPython 3.12.10.
- Os 54 insumos Raw foram obtidos das fontes oficiais e conferidos por
  SHA-256, sem ausências ou divergências.
- O comando `full` concluiu suas 35 etapas; com o preflight Raw, o registro
  lista 36 etapas e 19/19 controles de dados aprovados.
- Foram produzidos 48 Parquets Bronze, 5 Silver e 10 Gold. A Gold contém
  2.754 linhas de Rendimento, 918 de TDI, 486 de IDEB, 972 de SAEB e 759.140
  da PND, além de cinco dimensões.
- Identificador da execução e publicação Gold: `0ceb844df9e64a3e90d3584b09bff712`.
- A validação standalone `python src/pipeline.py validate-gold` aprovou a
  Gold e confirmou que ela está atual em relação aos insumos.
- `python -m unittest discover -s tests -v`: 181 testes aprovados.
  `python -m pip check`: nenhuma dependência quebrada.
- O script analítico do Artigo 3 passou três testes focados e gerou 190
  resumos anuais; o script `python -m scripts.auditar_pos_banca` também
  reexecutou a comparação SAEB 2023 (0/108 correspondências a duas casas).
- A inspeção inicial de Rendimento e SAEB foi ampliada em 19/12, conforme o registro abaixo.

## Limites e pendências

- A execução é local. Não houve reprodução por grupo externo nem teste em Linux.
  A instalação limpa do lock e a suíte de 181 testes foram executadas em Windows
  e estão documentadas em `../../portfolio-pipeline-dados-educacionais/docs/VALIDACAO_REQUIREMENTS_LOCK.md`.
- Os arquivos Raw e Gold não são versionados junto aos manuscritos. A
  execução local está vinculada ao manifesto Raw e à publicação registrada;
  os hashes históricos dos Parquets não estavam disponíveis para comparação
  binária com esta execução.
- A validação estrutural e os hashes não demonstram validade semântica
  universal, comparabilidade perfeita entre edições ou causalidade.
- O PDF definitivo do TCC tem 111 páginas segundo `pdfinfo`. A inspeção visual
  dos três artigos foi realizada após a compilação final; a conferência editorial geral está na [auditoria de apresentação](auditoria_abnt.md).
  A adaptação específica depende da escolha do periódico ou evento.
- A versão do aplicativo é v1.2.5, anterior à revisão científica. Milton Rafael de Souza Garcia confirmou a autoria individual dos três artigos. O endereço institucional e o eventual DOI dependem de confirmação externa.

## Inspeção de 19/12/2026

Os arquivos em `src/` do checkout consultado não apresentaram diferença em relação a `87dfd0b` no cotejo por Git. Foram localizados e inspecionados seis módulos de ingestão Bronze (incluindo o resultado oficial do SAEB 2023), cinco transformadores Silver e seis transformadores Gold (cinco fatos e um construtor de dimensões). A [matriz do Artigo 1](../artigo_01_engenharia_de_dados/matriz_evidencias.csv) identifica caminhos, funções e linhas. A cobertura se refere às decisões utilizadas nos manuscritos; não constitui prova sobre todos os possíveis arquivos futuros.

Na auditoria comparativa do SAEB 2023, `scripts/auditar_pos_banca.py` chama `carregar_oficial()` (Excel oficial por UF) e `calcular_candidato(carregar_bronze(...))` (dados escolares da Bronze). O Artigo 1 foi corrigido nesse ponto. O Artigo 3 continua usando as quatro tabelas de fatos históricas da Gold para sua análise descritiva.

### Reteste do SAEB a partir dos arquivos Raw

Em 19/12/2026, em diretório temporário separado da publicação Gold, foram usados os arquivos de `C:/PipelineDadosEducacionais/data/raw/saeb`, os módulos da revisão 87dfd0b e o ambiente Windows com Python 3.12.10 e pandas 3.1.1. A sequência em `src/bronze/saeb/` foi `ingest_saeb.py`, `validar_bronze_saeb.py`, `ingest_saeb_resultados_2023.py` e `validar_bronze_saeb_resultados_2023.py`. O arquivo escolar de 2023 não supre a entrada estadual. A tentativa sem a etapa específica parou com o arquivo estadual ausente. Com ela, a ingestão e a verificação da aba Estados preservaram as 1.553 linhas e 177 colunas da fonte. Os nove arquivos históricos totalizaram 83.247 linhas.

Em `src/silver/saeb/`, `transformar_saeb.py` e `validar_silver_saeb.py` confirmaram 972 registros, sem ausências, com 27 UFs, duas etapas e duas disciplinas em nove edições. O validador comparou valores e proveniência com a Bronze. As colunas físicas observadas foram 7–10 em 2007/2009, 10–11 em 2011, 5–8 em 2013/2015, 6–9 em 2017, 8–11 em 2019/2021 e 10, 11, 14 e 15 em 2023. Em 2011 a posição decorre da busca por nome. Em 2013/2015 a função usa posições explícitas. A regra de zero de 2015 foi verificada no código e pelo validador. Isso não indica ocorrência de zero no agregado selecionado.

O pandas emitiu avisos sobre a futura retirada do leitor pyxlsb e a mudança do leitor padrão de XLSX. Os seis comandos concluíram com sucesso na configuração registrada. Mantiveram-se as versões do ambiente científico. O reteste é local e separado da execução integral citada.

## Ensaios e reexecução complementar

O [roteiro do experimento](REPRODUZIR_ANALISES.md) registra a reexecução em dois diretórios temporários, o confronto de onze pares de hashes e a aplicação das funções de validação da Silver. O checkout local do pipeline estava em `b370b85`. O comando `git diff 87dfd0b -- src requirements.lock` não mostrou diferenças nos módulos e no arquivo de versões. As entradas do SAEB correspondem ao manifesto da publicação `90d5f19b`. O módulo de comparação usa a aba Estados do arquivo oficial e a Bronze escolar. Os avisos de leitura das planilhas descritos acima também ocorreram no reteste.

Na simulação, o último cenário altera uma referência já construída em memória. O teste verifica a dependência do confronto em relação a essa referência. Nenhum dado de origem ou arquivo de publicação foi substituído. A tabela de resultados mantém os 72 casos de controle separados dos 216 casos de alteração apenas na Silver e dos 36 de alteração conjunta.

## Extensão posterior à revisão de referência

O [relatório do Artigo 2](../artigo_02_qualidade_reprodutibilidade/relatorio_auditoria.md) discrimina as duas rodadas, a publicação impedida e a comparação de 63 pares de arquivos. O módulo `src/referencia_raw_saeb.py` foi adicionado ao pipeline local após a avaliação da revisão original. A extensão adicionou seis testes de software e incorporou o confronto com a Raw aos dois validadores existentes do SAEB. A execução integral `b2fda528` e a publicação local `90d5f19b` compartilham o manifesto SHA-256 `c11e5f03c892ed00224c2cf3b1f6eb74193901e68405ad2a089fe37b6b833f96`. O aplicativo distribuído não foi atualizado.

O [arquivo de alterações](reforco_saeb.patch) foi aplicado em uma extração temporária de `87dfd0b`. Conferiram-se os conteúdos dos 99 arquivos Python em `src` e dos 13 em `tests` com a árvore de trabalho avaliada, normalizando os finais de linha. O ensaio de bloqueio é executado separadamente da suíte e usa dados descartáveis.
