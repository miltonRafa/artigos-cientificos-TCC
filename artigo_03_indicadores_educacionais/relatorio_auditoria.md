# Auditoria estatística — Artigo 3

## Escopo

O artigo trata exclusivamente das séries escolares de 2007–2023. A PND 2025
fica excluída por se referir a outra avaliação e população. Os dados oficiais
foram obtidos e verificados pelo manifesto SHA-256; a execução `full` do
pipeline, no commit `87dfd0b`, aprovou 19/19 controles de dados e publicou a
Gold com identificador `577eed7d64f54f7a8c858996258c6015`. A validação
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
- A média da TDI nos Anos Finais foi 32,2699%. Os resultados de IDEB,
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
