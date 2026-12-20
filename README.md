# Produção dos artigos científicos

Este portfólio reúne três estudos derivados do mesmo TCC. Em 19/12/2026 foram atualizados os manuscritos e as matrizes, concluída a busca estruturada no recorte declarado e conferidas as referências, a sobreposição com o TCC e a apresentação dos PDFs. O fechamento para submissão depende da avaliação independente e das decisões do autor e do veículo.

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

## Versão revisada em 19/12/2026

| Manuscrito | Questão central | PDF |
|---|---|---|
| Engenharia de dados | Quais regras permitem harmonizar fontes e preservar o grão por edição? | [Artigo 1](artigo_01_engenharia_de_dados/main.pdf) |
| Qualidade e reprodutibilidade | Que propriedades os controles realmente testam? | [Artigo 2](artigo_02_qualidade_reprodutibilidade/main.pdf) |
| Indicadores educacionais | Como variam as distribuições estaduais dos indicadores de 2007 a 2023? | [Artigo 3](artigo_03_indicadores_educacionais/main.pdf) |

A execução científica continua vinculada ao commit `87dfd0b` do pipeline. A conferência adicional do Artigo 3 em outra publicação Gold local recuperou os mesmos 190 registros do CSV. A PND 2025 fica fora da série escolar. A busca nas duas bases produziu 217 registros distintos por identificador; o protocolo distingue consultas com exportação integral e consultas limitadas por relevância.

O [relatório final](auditoria_final/relatorio_final.md) liga os resultados às evidências. O [checklist](PENDENCIAS.md) identifica as decisões do autor, a reprodução externa e a avaliação metodológica independente que permanecem abertas. O [roteiro para execução externa](auditoria_final/INSTRUCOES_REPRODUCAO_INDEPENDENTE.md) acompanha os manuscritos.

## Verificação local

Na raiz, execute `python -B auditoria_final/test_consistencia.py -v` para conferir os vínculos entre consultas, triagem, fichas, DOI, citações, ensaios e as duas tabelas estatísticas. A checagem usa a biblioteca padrão do Python e os arquivos versionáveis. Ela não repete consultas às bases nem avalia o mérito científico das referências.

## Análises e figuras

As versões ampliadas incluem sete tabelas e quatro figuras. Os três gráficos vetoriais em PDF estão nas pastas dos manuscritos. O diagrama do Artigo 1 é compilado com TikZ. Para conferir os ensaios, gerar as figuras novamente ou repetir o processamento sobre dados locais, consulte o [roteiro dos cálculos](auditoria_final/REPRODUZIR_ANALISES.md).
