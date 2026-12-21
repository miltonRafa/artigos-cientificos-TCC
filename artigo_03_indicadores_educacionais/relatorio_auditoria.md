# Auditoria estatística — Artigo 3

A auditoria a seguir preserva os registros históricos. A revisão urbana ao final fornece os resultados atuais.

## Escopo

O artigo trata exclusivamente das séries escolares de 2007–2023. A PND 2025
fica excluída por se referir a outra avaliação e população. Os dados oficiais
foram obtidos e verificados pelo manifesto SHA-256; a execução `full` do
pipeline, no commit `87dfd0b`, aprovou 19/19 controles de dados e publicou a
Gold com identificador `0ceb844df9e64a3e90d3584b09bff712`. A validação
standalone `validate-gold` também aprovou a publicação e confirmou que ela
está atual em relação aos insumos.

## Reexecução e resultados

- `analisar_series.py` leu as fatos Gold de TDI, IDEB, SAEB e Rendimento e
  gerou 190 resumos anuais entre 27 UFs. `resultados_descritivos.csv` registra
  média, mediana, extremos e amplitude por indicador, ano, etapa e dimensão.
- Para TDI dos Anos Iniciais, a média estadual foi 27,2963% em 2007 e
  9,9444% em 2023; diferença de -17,3519 p.p. A mediana das médias temporais
  das 27 UFs foi 18,7118%; mínimo 4,8824% (SP), máximo 28,0176% (PA).
  Os valores confirmam o TCC após arredondamento.
- A média das 17 médias anuais estaduais da TDI nos Anos Finais foi 32,2699%.
  Os resultados de IDEB,
  Rendimento e SAEB também foram recalculados e estratificados na tabela do
  manuscrito; os dados bienais do IDEB e do SAEB permanecem separados por
  etapa e, no SAEB, disciplina.
- `python -m scripts.auditar_pos_banca` reproduziu a comparação do SAEB 2023:
  zero coincidências em 108 comparações a duas casas decimais; erro absoluto
  médio de 1,3897 pontos.
- Três testes focados do script analítico passaram, incluindo cobertura das
  27 UFs, rejeição de duplicidades e preservação de empates nos extremos.

## Limites remanescentes

- Não há análise estatística independente da janela pandêmica.
- Médias estaduais simples não são indicadores nacionais oficiais e não
  permitem inferência individual.
- A reexecução foi local e usa Gold gerada pelo próprio pipeline; ainda não
  houve reprodução por grupo externo. Os arquivos Raw/Gold não são versionados
  junto aos manuscritos.
- A busca exploratória no OpenAlex e as fontes recentes incluídas reforçam
  que esta análise por UF não estima desigualdades intramunicipais nem
  socioeconômicas; ver matriz de trabalhos correlatos.

## Regras semânticas

- IDEB: não calcular o valor nacional pela média aritmética de UFs.
- SAEB: preservar edição, etapa e disciplina; não agregar LP e MT sem desenho
  e justificativa próprios.
- Rendimento e TDI: expressar diferenças entre taxas em pontos percentuais.
- Ausências: não substituir por zero nem interpolar sem regra justificada.
- Inferência: manter o estudo descritivo, sem afirmações causais.

## Conferência das citações e referências

- O TCC foi cotejado com o PDF integral fixado no commit
  `b1a9293a03524440810cf7f0a17f72c9a8ccd3cd`. A tendência da TDI nos Anos
  Iniciais (27,3% em 2007 e 9,9% em 2023) está na p. 70 impressa; o artigo
  cita essa página como resultado anterior do mesmo projeto e apresenta
  separadamente o recálculo atual (27,30% e 9,94%). Não é validação externa.
- A Nota Técnica do IDEB sustenta sua composição (p. 1); a publicação do Inep
  sobre rendimento sustenta definições/cálculos das taxas (pp. 3–6); o
  Dicionário de Indicadores define atraso para a TDI (p. 17); e a página do
  SAEB é citada por seção, pois não tem paginação.
- Ernica et al. sustentam a distinção conceitual sobre desigualdades dentro
  dos municípios (pp. 2, 5-8). Cito e Marôco são citados quanto ao desenho
  descrito e à cautela explícita para inferências estaduais com amostras pequenas
  (versão publicada, pp. 1 e 23);
  não são transportados coeficientes, tamanhos de amostra nem resultados cuja
  apresentação tenha divergência interna. Soares et al. sustentam a descrição
  da plataforma municipal (pp. 302-305); Andrade e Andrade sustentam o recorte
  escolar do RN/SAEB 2023 (pp. 23–27).
- Dias et al. (2026) e Leal (2025) não são citados nesta versão. Os motivos da
  triagem estão registrados na matriz; não foram usados para fundamentar
  afirmações do manuscrito.

Em 19/12/2026, a segunda publicação Gold local reproduziu integralmente os 190 registros versionados, e os 70 valores da primeira tabela foram conferidos. Ver [auditoria estatística](../auditoria_final/auditoria_estatistica.md).

## Análise complementar da versão ampliada

A publicação urbana local `774b3e16d2a24e6c8f4dbaa00e31033f` substitui as estatísticas anteriores do SAEB para o Artigo 3. Dos 54 insumos, mudaram apenas os dois agregados do SAEB de 2007 e 2009. Na Gold, só mudou `fato_saeb.parquet`. Os 19 controles passaram. Os 190 resumos, 62 comparações, 54 pares e 54 decomposições foram recalculados. As proficiências urbanas de 2019 e 2023 coincidem integralmente com as da planilha do IDEB a duas casas.

Entre 2019 e 2023, o IDEB subiu e Matemática caiu em 29 combinações de UF e etapa (13 nos Anos Iniciais e 16 nos Finais), distribuídas por 18 UFs. O rendimento aumentou nas 29 e compensou a queda da nota conjunta em 24. Com queda superior a um ponto, restam 23 casos, todos com queda da nota conjunta. Ao incluir as escolas rurais no SAEB, a seleção por sinal cai para 25 casos, dos quais 23 tiveram queda da nota conjunta.

Os comandos de reprodução constam do [roteiro de análise](../auditoria_final/REPRODUZIR_ANALISES.md).

A seção 4.5 decompõe a mudança do IDEB em parcelas de desempenho e rendimento, com o exemplo dos Anos Iniciais do Espírito Santo. A [auditoria estatística](../auditoria_final/auditoria_estatistica.md) registra a conferência dos componentes. A [comparação com o TCC](../auditoria_final/auditoria_sobreposicao.md) identifica as variações da distorção já mostradas na Figura 9 do trabalho de origem.
