# Produção dos artigos científicos

Este diretório contém os manuscritos derivados do TCC e seus registros de
pesquisa. O trabalho é preliminar: cada afirmação técnica deve ser ligada a
uma evidência do repositório, e as buscas bibliográficas independentes e a
reexecução das análises ainda precisam ser concluídas antes de considerar
qualquer artigo pronto para submissão.

## Artigos

1. `artigo_01_engenharia_de_dados/`: arquitetura, integração e harmonização
   histórica.
2. `artigo_02_qualidade_reprodutibilidade/`: qualidade, proveniência,
   validação e repetibilidade.
3. `artigo_03_indicadores_educacionais/`: análise descritiva dos indicadores
   históricos. A PND 2025 permanece fora desta série.

Cada subdiretório contém `main.tex`, `referencias.bib`, matrizes e evidências
próprias. O estilo BibTeX `abntex2-alf.bst` está incluído na raiz. Para
compilar um manuscrito, entre no respectivo diretório e execute:

```sh
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

Os arquivos PDF ainda não foram gerados: este ambiente não dispõe de um
compilador LaTeX.

## Regras de leitura

- Resultados citados dos documentos finais do TCC são resultados já
  documentados, não novas execuções realizadas nesta branch.
- Contagens conflitantes ou não reexecutadas permanecem marcadas como
  pendentes.
- Referências herdadas do TCC são apenas candidatas; sua inclusão definitiva
  depende de leitura integral, conferência bibliográfica e pertinência para
  cada artigo.
- Os campos de commit científico, release, DOI, endereço institucional do TCC,
  coautoria e periódico/evento permanecem pendentes.
- A criação da branch não altera o pipeline, o aplicativo, o TCC ou os dados.

## Estado desta etapa

O branch `artigos-cientificos` contém rascunhos substantivos iniciais e
matrizes de controle. A pesquisa bibliográfica independente, a validação
estatística com os dados brutos, a compilação, a revisão visual e as auditorias
editoriais ainda estão abertas. Consulte `PENDENCIAS.md` e
`auditoria_final/relatorio_final.md`.
