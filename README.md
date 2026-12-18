# Produção dos artigos científicos

Este diretório contém os manuscritos derivados do TCC e seus registros de
pesquisa. O trabalho é preliminar: cada afirmação técnica deve ser ligada a
uma evidência do repositório. Uma rodada exploratória independente no OpenAlex
foi registrada, mas não equivale a revisão sistemática ou a busca exaustiva.
O pipeline completo foi reexecutado com os insumos Raw oficiais verificados,
e as estatísticas do Artigo 3 foram recalculadas a partir da Gold.

## Artigos

1. `artigo_01_engenharia_de_dados/`: arquitetura, integração e harmonização
   histórica.
2. `artigo_02_qualidade_reprodutibilidade/`: qualidade, proveniência,
   validação e repetibilidade.
3. `artigo_03_indicadores_educacionais/`: análise descritiva dos indicadores
   históricos. A PND 2025 permanece fora desta série.

Cada subdiretório contém `main.tex`, `referencias.bib`, matrizes e evidências
próprias. O estilo BibTeX `abntex2-alf.bst` está incluído na raiz. Para
compilar um manuscrito, entre no respectivo diretório e aponte o BibTeX para
o estilo versionado na raiz do repositório. No PowerShell:

```powershell
$env:BSTINPUTS = "..;" + $env:BSTINPUTS
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

Em shells Unix, defina a variável antes de compilar:

```sh
export BSTINPUTS="..:${BSTINPUTS}"
```

Os PDFs foram compilados localmente e revisados visualmente página a página;
os logs finais não registram avisos de diagramação. A revisão editorial ABNT
e a adequação a periódico/evento ainda precisam ser feitas.

## Regras de leitura

- Resultados do Artigo 3 foram recalculados por script versionado e
  confrontados com os valores do TCC; consulte o CSV anual e a auditoria.
- Contagens do pipeline foram verificadas na execução `0ceb844d` do commit
  `87dfd0b`; não implicam reprodução por grupo externo.
- O procedimento para uma pessoa externa executar o app em outro computador
  está em [Instruções de reprodução independente](auditoria_final/INSTRUCOES_REPRODUCAO_INDEPENDENTE.md).
- As novas referências estão registradas nas matrizes e nos logs de busca.
  Algumas fontes tiveram seções pertinentes consultadas, mas a conferência
  bibliográfica completa e a triagem exaustiva seguem pendentes.
- Commit científico e release do aplicativo foram identificados nos manuscritos;
  DOI, endereço institucional do TCC, coautoria e periódico/evento permanecem
  pendentes.
- Nenhum código-fonte do pipeline, aplicativo ou TCC foi alterado. Os dados
  Raw e as saídas geradas permanecem no diretório de dados ignorado pelo Git
  do repositório do pipeline.

## Estado desta etapa

O branch `artigos-cientificos` contém rascunhos substantivos, matrizes
atualizadas e comparações com trabalhos correlatos. O pipeline passou com
54/54 hashes Raw, 19/19 controles e a suíte com 181 testes; as estatísticas
do Artigo 3 foram recalculadas. A reprodução por pessoa externa ainda está
pendente; o roteiro para realizá-la está disponível. Busca bibliográfica
exaustiva e auditoria metodológica externa continuam pendentes. A instalação limpa
do lock, o pipeline completo e a suíte de 181 testes foram executados e estão
registrados em `../PipelineDadosEducacionais/docs/VALIDACAO_REQUIREMENTS_LOCK.md`. Consulte
`PENDENCIAS.md` e `auditoria_final/relatorio_final.md`.
