# Sobreposição com o TCC e entre os artigos

Em 19/12/2026 foram comparados os três PDFs com a versão pós-banca do TCC (111 páginas, SHA-256 `f6fa886d7dc9bdf12e0d6fe96cf9c83d9cfe18a8d64aea212e0452b215df7fc7`). A conclusão é que as três perguntas são distinguíveis editorialmente. O projeto, os insumos e a execução são compartilhados. A publicação dos três trabalhos deve revelar a derivação do TCC e o parentesco entre os manuscritos ao periódico.

| Artigo | Conteúdo que vem do TCC | Produto examinado no artigo | Interpretação e limite |
|---|---|---|---|
| 1 | Arquitetura, mapeamentos e grãos, pp. 41–54 e apêndice A. A comparação SAEB 2023 também consta da revisão pós-banca. | Inventário de entradas/saídas e inspeção de implementações por indicador no commit científico. Tabela de posições e composição das séries. Figura das diferenças por etapa e disciplina. | Contribuição documental sobre decisões que preservam o grão e a origem. A arquitetura e a contagem de arquivos já eram conhecidas. |
| 2 | Controles e testes, pp. 53–54, 60–61 e 106–107. | Tabela que relaciona cada controle à propriedade testada e ao que pode escapar à verificação. Duas execuções do SAEB e ensaios controlados sobre cópias. | As 35 etapas e os 19 controles pertencem à mesma execução do Artigo 1. A evidência adicional inclui 324 ensaios iniciais, a comparação de onze pares de arquivos, a extensão com 216 comparações pareadas e um bloqueio simulado de publicação. |
| 3 | Séries e painéis de indicadores. A TDI dos anos iniciais e os extremos SP/PA já constam da p. 70. | 190 resumos, 34 distribuições de TDI, 62 comparações pareadas e 54 pares de UF e etapa com variações de IDEB e proficiências. | A contribuição é o recálculo e a comparação territorial descritiva. As tendências já relatadas no TCC são atribuídas à fonte. A média tem peso igual por UF. |

O Artigo 2 contém três tabelas e os demais contêm duas cada. Os Artigos 1 e 3 incluem duas figuras cada. Nenhum reproduz figura do TCC. Os mapas, diagramas e telas do trabalho original permanecem fora dos artigos. A arquitetura ocupa o primeiro manuscrito, as propriedades dos controles o segundo, e as estatísticas das UFs o terceiro. Não há três experimentos independentes.

## Comparação literal

Execute `python auditoria_final/comparar_textos.py <PDF-do-TCC>` a partir da raiz. O programa confere o SHA-256 do TCC antes de aplicar os intervalos fixos. Em seguida usa `pdftotext -layout`, remove acentos, reúne palavras hifenizadas em quebras de linha e compara sequências de oito ou mais tokens contíguos. Nos artigos, o intervalo vai do início da introdução até a bibliografia e inclui a disponibilidade do código. No TCC, os intervalos físicos do PDF são 25–80 (corpo) e 87–111 (apêndices). Títulos, resumos e bibliografias ficam fora deste indicador.

| Par | Tokens do primeiro texto cobertos por coincidências no corpo | Maior sequência literal |
|---|---:|---:|
| Artigo 1 × TCC | 42 | 10 |
| Artigo 2 × TCC | 0 | 0 |
| Artigo 3 × TCC | 72 | 10 |
| Artigos 1 × 2 | 24 | 24 |
| Artigos 1 × 3 | 52 | 24 |
| Artigos 2 × 3 | 26 | 26 |

Nos apêndices do TCC, nenhum dos três artigos alcançou o limiar. Nos Artigos 1 e 3, o maior trecho idêntico ao TCC é o nome oficial do Inep seguido da sigla. Entre artigos, a maior sequência em cada par corresponde à declaração de disponibilidade, revisão de código e versão do aplicativo. A comparação depende da ordem de extração, sobretudo em tabelas. Ela detecta cópia literal dentro desse corpus e deve ser lida junto com o cotejo de contribuição, pois não mede similaridade por paráfrase nem originalidade frente à literatura.
