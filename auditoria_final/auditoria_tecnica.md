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
- A inspeção direta de transformadores de Rendimento/SAEB foi iniciada e
  registrada na matriz de evidências do Artigo 1; não cobriu todos os módulos.

## Limites e pendências

- A execução é local. Não houve reprodução por grupo externo nem teste em Linux.
  A instalação limpa do lock e a suíte de 181 testes foram executadas em Windows
  e estão documentadas em `../PipelineDadosEducacionais/docs/VALIDACAO_REQUIREMENTS_LOCK.md`.
- Os arquivos Raw e Gold não são versionados junto aos manuscritos. A
  execução local está vinculada ao manifesto Raw e à publicação registrada;
  os hashes históricos dos Parquets não estavam disponíveis para comparação
  binária com esta execução.
- A validação estrutural e os hashes não demonstram validade semântica
  universal, comparabilidade perfeita entre edições ou causalidade.
- O PDF definitivo do TCC tem 111 páginas segundo `pdfinfo`. A inspeção visual
  dos três artigos foi realizada após a compilação final; a validação editorial
  das normas e do periódico permanece pendente.
- Commit científico dos artigos, release, DOI, endereço institucional,
  coautoria e periódico/evento dependem de decisão do autor.
