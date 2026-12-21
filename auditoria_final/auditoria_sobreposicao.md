# O que cada artigo acrescenta ao TCC

A revisão de 21/12/2026 comparou os três PDFs com a [versão pós-banca do TCC](https://github.com/miltonRafa/PipelineDadosEducacionais/blob/b1a9293a03524440810cf7f0a17f72c9a8ccd3cd/output/pdf/Template_TCC_UEMG_pos_banca_final.pdf), com 111 páginas e SHA-256 `f6fa886d7dc9bdf12e0d6fe96cf9c83d9cfe18a8d64aea212e0452b215df7fc7`. As referências abaixo seguem a numeração impressa. O cotejo inclui os gráficos do TCC, pois um resultado pode estar visível em uma figura sem aparecer por escrito.

**O Artigo 1 tem a maior sobreposição com o TCC.** Os Artigos 2 e 3 retomam dados e métodos do projeto e apresentam análises adicionais que sustentam perguntas próprias. O julgamento considera o que restaria em cada artigo se fossem retirados os resultados já demonstrados no TCC. A comparação se limita a esses documentos. A prioridade de um achado na literatura exige uma avaliação bibliográfica específica.

| Manuscrito | Pergunta que o leitor deve conseguir responder | Avaliação |
|---|---|---|
| [1 · Engenharia de dados](../artigo_01_engenharia_de_dados/Artigo%201.pdf) | Em que condições uma tabela por escola pode substituir a estatística publicada por UF e como a integração preserva a unidade de observação? | Sobreposição alta no problema, no método e em parte dos resultados. Recomenda-se reforçar a investigação empírica antes da submissão. |
| [2 · Qualidade e reprodutibilidade](../artigo_02_qualidade_reprodutibilidade/Artigo%202.pdf) | Que alterações escapam quando a tabela e a referência concordam entre si, e quais são detectadas ao voltar ao arquivo original? | O experimento e o teste do controle acrescentado sustentam uma contribuição distinta. |
| [3 · Indicadores educacionais](../artigo_03_indicadores_educacionais/Artigo%203.pdf) | Quem acompanhou a tendência média e como o IDEB aumentou mesmo com queda em Matemática? | Há resultados descritivos anteriores. A dispersão, a comparação de períodos e a decomposição ampliam a evidência. |

## Artigo 1 — O que já estava demonstrado

O TCC descreve a integração em camadas, as diferenças de formato, os mapeamentos, as chaves e as tabelas analíticas (pp. 41–54 e 59–61, apêndices A e D). Nas pp. 60–61 já testa a ponderação pelo número de presentes. Nenhuma das 108 reconstruções escolares de 2023 coincidiu com o agregado oficial a duas casas. A diferença absoluta média de 1,3897 ponto, as quatro médias por etapa e disciplina e os extremos do Ceará e do Rio Grande do Sul já aparecem ali. Recalcular esses valores e arredondar 1,3897 para 1,39 confirma o resultado anterior.

O artigo destaca a direção das diferenças. A estimativa escolar ficou acima da oficial em 104 comparações e abaixo em quatro, todas de Alagoas. A seção 5.5 detalha o cálculo de Minas Gerais. A Figura 2 mostra como uma junção com três taxas e duas proficiências pode gerar seis combinações para a mesma UF e etapa. O exemplo facilita a aplicação do método, mas seu valor didático por si só não demonstra uma contribuição empírica nova.

O Artigo 1 agora compara as proficiências do SAEB com as divulgadas no IDEB por UF. Das 972 combinações, 968 coincidem a duas casas após selecionar a localização urbana e as planilhas do portal em 2007 e 2009. A inversão dos dois pares de GO e DF permanece sinalizada. A reconstrução de 2023 reproduz o recorte histórico do TCC e é uma análise complementar.

As taxas de aprovação de GO e DF nos Anos Finais aparecem em ordem inversa em 2007 e 2009. As proficiências aparecem invertidas em 2007. Mantivemos as associações originais de cada publicação. A Figura 3 do Artigo 1 separa o teste da localização do teste da versão do SAEB. A Tabela 3 permite conferir a relação entre cada sigla e o conjunto de taxas. O Artigo 3 mostra o efeito da escolha de fonte sobre a trajetória estadual.

## Artigo 2 — O que o ensaio acrescenta

O TCC já descreve os controles, os testes automatizados, a rastreabilidade, as simulações de falhas e a preservação da publicação anterior (pp. 53–54, 60–61 e 106–109). As quatro execuções com 63 arquivos e a contagem de 181 testes e 228 subtestes pertencem àquela revisão. A repetição de arquivos idênticos demonstra estabilidade naquelas condições, mas um processamento pode repetir o mesmo erro.

As Tabelas 2 e 3 do artigo medem esse limite. Na primeira rodada houve 324 aplicações em 36 grupos. Na segunda houve 216 comparações, incluindo 108 compartilhadas com a primeira rodada. Somar as duas rodadas como 540 casos distintos inflaria a evidência. A leitura direta do arquivo de origem detectou as 144 alterações coordenadas examinadas e preservou 72 casos válidos. No teste de publicação, o valor do Acre foi alterado de 223,80 para 224,80 em cópias de duas camadas. A verificação com a fonte bloqueou a publicação.

**Recomendação editorial.** Priorizar o ensaio controlado e a diferença entre repetir um resultado e conferir se corresponde à fonte. A taxa de detecção vale para os cenários escolhidos. A alteração do Acre foi deliberada e não indica um erro observado na série oficial.

## Artigo 3 — O que o painel já mostrava

Na p. 66 e na Figura 7, o TCC explica a composição do IDEB e compara aprovação, índice e Matemática nos Anos Finais em 2011. As pp. 68–69 já mostram variações por UF entre extremos. A p. 70 relata a queda da distorção idade-série média de 27,3% para 9,9% nos Anos Iniciais e a Figura 9 da p. 71 já mostra as 27 variações negativas nessa etapa. A seção 4.2 do manuscrito passou a reconhecer expressamente essa reprodução.

O artigo compara as duas etapas e calcula a distância entre o primeiro e o terceiro quartil em cada ano. Nos Anos Iniciais, ela caiu de 16,15 para 7,50 pontos percentuais. Entre 2021 e 2023, a média caiu enquanto dez UFs tiveram alta. Nos Anos Finais, mudar o início da comparação de 2007 para 2010 reduz de 27 para 26 as UFs com queda até 2023.

Entre 2019 e 2023, o IDEB subiu e Matemática caiu em 29 combinações de UF e etapa (13 nos Anos Iniciais e 16 nos Finais), distribuídas por 18 UFs. O rendimento aumentou nas 29 e compensou a queda da nota conjunta em 24. Com queda superior a um ponto, restam 23 casos, todos com queda da nota conjunta. Ao incluir as escolas rurais no SAEB, a seleção por sinal cai para 25 casos, dos quais 23 tiveram queda da nota conjunta.

**Recomendação editorial.** Destacar as comparações dentro de cada UF. A identidade matemática explica como o índice pôde subir. Os dados agregados não permitem concluir o motivo da mudança na aprovação, atribuir efeitos a políticas ou acompanhar a aprendizagem dos mesmos estudantes.

## O que fazer com a origem comum

O próprio TCC prevê trabalhos derivados na p. 77. A finalidade de um artigo é comunicar uma conclusão delimitada, apresentar evidência que o leitor consiga conferir e explicitar seus limites. A [política editorial da Elsevier](https://www.elsevier.com/about/policies-and-standards/publishing-ethics) é um exemplo de política que prevê uma exceção para teses acadêmicas. O tratamento de um TCC de graduação depende das normas do periódico escolhido. É prudente citar o TCC, declarar a origem e os manuscritos relacionados e indicar quais análises foram reproduzidas ou ampliadas.

Os artigos compartilham fontes e infraestrutura. As verificações do Artigo 2 não constituem validação externa do Artigo 1 e as séries do Artigo 3 vêm do mesmo projeto. As nove tabelas e oito figuras foram comparadas por conteúdo. Um gráfico novo pode comunicar um resultado já conhecido. Não se identificou reprodução direta das telas do TCC.

## Comparação literal

Execute `python auditoria_final/comparar_textos.py <PDF-do-TCC>` a partir da raiz. O programa confere o SHA-256 do TCC antes de aplicar os intervalos fixos. Em seguida usa `pdftotext -layout`, remove acentos, reúne palavras hifenizadas em quebras de linha e compara sequências de oito ou mais tokens contíguos. Nos artigos, o intervalo vai do início da introdução até a bibliografia e inclui a disponibilidade do código. No TCC, os intervalos físicos do PDF são 25–80 (corpo) e 87–111 (apêndices). Títulos, resumos e bibliografias ficam fora deste indicador.

| Par | Tokens do primeiro texto cobertos por coincidências no corpo | Maior sequência literal |
|---|---:|---:|
| Artigo 1 × TCC | 96 | 10 |
| Artigo 2 × TCC | 9 | 9 |
| Artigo 3 × TCC | 80 | 10 |
| Artigos 1 × 2 | 94 | 24 |
| Artigos 1 × 3 | 96 | 16 |
| Artigos 2 × 3 | 13 | 13 |

Nos apêndices do TCC, nenhum dos três artigos alcançou o limiar. Nos Artigos 1 e 3, o maior trecho idêntico ao TCC é o nome oficial do Inep seguido da sigla. No Artigo 2, o trecho coincidente é o nome do Inep. Entre os Artigos 1 e 2, a maior sequência é a declaração de disponibilidade. Nos Artigos 1 e 3, a maior sequência inclui a expressão sobre comparabilidade entre edições e a citação institucional da nota do IDEB. Nos Artigos 2 e 3, corresponde à citação da mesma nota. A comparação depende da ordem de extração, sobretudo em tabelas. Ela detecta cópia literal dentro desse corpus e deve ser lida junto com o cotejo de contribuição, pois não mede similaridade por paráfrase nem originalidade frente à literatura.
