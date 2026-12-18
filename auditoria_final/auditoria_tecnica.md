# Auditoria técnica — estado preliminar

- **Verificado nesta branch:** `python3.12 src/pipeline.py --list` lista 35
  etapas no comando `full` (12 Bronze, 10 Silver e 13 Gold).
- **PDF:** o arquivo definitivo `https://github.com/miltonRafa/portfolio-pipeline-dados-educacionais/blob/main/output/pdf/Template_TCC_UEMG_pos_banca_final.pdf`
  tem 111 páginas por `pdfinfo`.
- **Documentado, não reexecutado:** 54 arquivos Raw, 63 Parquets, 5.130
  observações históricas e cinco fatos/cinco dimensões.
- **Testes:** a contagem vigente é 181 testes aprovados, registrada no
  relatório técnico/TCC e confirmada pelo autor; 228 subtestes são reportados
  separadamente. A contagem preliminar de 178 foi supersedida.
- **Bloqueio:** `pytest`, `pandas` e `openpyxl` ausentes; a suíte não foi
  concluída. `data/raw` e `data/gold` não estão disponíveis nesta árvore.
- **Evidência SAEB:** documento de recálculo reporta 0/108 coincidências entre
  médias escolares reconstruídas e agregados oficiais a duas casas, não
  reexecutado nesta branch.

As afirmações quantitativas permanecem atribuídas aos documentos que as
reportam, até que se faça auditoria direta dos módulos e das execuções de
referência.
