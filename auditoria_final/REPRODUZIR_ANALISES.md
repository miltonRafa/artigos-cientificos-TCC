# Como reproduzir as análises e figuras

Execute os comandos na raiz do portfólio. A compilação de cada manuscrito usa os arquivos da própria pasta e o estilo BibTeX da raiz, conforme o [README](../README.md). Os gráficos estão incluídos em PDF. A compilação usa TikZ, `microtype`, `float`, `amsmath` e `graphicx`, entre outros pacotes. O comando `python -B auditoria_final/compilar_artigos.py` mantém os nomes numerados dos PDFs.

O Artigo 1 inclui o fluxo do SAEB em `main.tex`, o [fluxograma das comparações com o IDEB](../artigo_01_engenharia_de_dados/fluxo_concordancia.tex) e o [exemplo da junção](../artigo_01_engenharia_de_dados/fluxo_juncao.tex) em Minas Gerais. O Artigo 3 inclui o [pareamento no Espírito Santo](../artigo_03_indicadores_educacionais/fluxo_pareamento.tex). Esses diagramas usam TikZ e são compilados junto com os manuscritos. Para conferir os valores na publicação `774b3e16`, selecione a rede pública e os Anos Iniciais. Para MG em 2023, use as três taxas da tabela de rendimento e as duas proficiências da tabela do SAEB. Para ES, subtraia os valores de 2019 dos de 2023 no IDEB e na Matemática do SAEB, separadamente.

O Artigo 2 inclui o [fluxograma do SAEB](../artigo_02_qualidade_reprodutibilidade/fig_fluxograma_saeb.pdf) pronto para uso. Para editá-lo, altere o [fonte TikZ](../artigo_02_qualidade_reprodutibilidade/fig_fluxograma_saeb.tex) e execute `pdflatex fig_fluxograma_saeb.tex` na pasta do artigo antes de recompilar `main.tex`. A figura usa a classe `standalone` e a fonte TeX Gyre Heros.

## Conferir os resultados já disponíveis

```powershell
python -B auditoria_final/test_consistencia.py -v
```

Os treze testes usam a biblioteca padrão do Python. Conferem a busca e a triagem, as citações e fichas, os pares de médias do SAEB, os hashes registrados, os cenários de teste, os quartis e as três tabelas do Artigo 3. Esses testes de consistência não reexecutam o pipeline. Os três testes do cálculo de séries usam pandas.

```powershell
python -B -m unittest discover -s artigo_03_indicadores_educacionais -v
```

## Regenerar os gráficos a partir dos CSV

```powershell
python -B auditoria_final/gerar_figuras.py
```

A geração foi verificada com pandas 3.1.2 e Matplotlib 3.11.2, em ambiente separado do processamento científico. O script substitui os três PDFs de figuras e não recompila os manuscritos.

| Figura | Dados | Leitura |
|---|---|---|
| Artigo 1, Figura 4 | [108 comparações](../artigo_01_engenharia_de_dados/comparacao_saeb.csv) | A coordenada horizontal é a diferença com sinal. Apenas a altura dos pontos é ajustada para separar observações próximas. |
| Artigo 3, Figura 2 | [34 distribuições de TDI](../artigo_03_indicadores_educacionais/dispersao_tdi.csv) | As linhas representam média e mediana. A faixa vai do primeiro ao terceiro quartil. |
| Artigo 3, Figura 3 | [54 mudanças por UF e etapa](../artigo_03_indicadores_educacionais/mudancas_uf.csv) | A posição indica a mudança de Matemática. A forma representa o sinal da mudança do IDEB. |

## Recalcular os CSV com os insumos locais

A execução de referência usou o ambiente do pipeline em Windows, Python 3.12.10 e pandas 3.1.1. A variável `$dados` aponta para o diretório que contém `raw/ideb`, `raw/saeb`, `gold/publicacao.json` e `gold/fatos`. O caminho abaixo corresponde à publicação adicional usada nesta análise. Os scripts sobrescrevem apenas os CSV derivados nos diretórios dos artigos. O pipeline e os dados de origem são lidos sem alteração.

Para os ensaios do Artigo 2, aponte para a Raw e o manifesto anteriores à mudança de 2007 e 2009. A execução abaixo usa o arquivo local da migração. Para a Figura 3 do Artigo 1, gere primeiro os arquivos localizacao_pesos.csv e edicoes_2007_2009.csv seguindo o README de experimentos/saeb_ideb no pipeline. O CSV de concordância guarda o valor histórico total, a linha urbana na mesma versão e a linha urbana efetivamente publicada. Para 2007 e 2009 a aba histórica é MEDIA_ESTADOS e a nova aba é Estados. Em 2011 as coordenadas descrevem linha e coluna do CSV.

Para refazer a Figura 3 do Artigo 1, compare cada coluna com `ideb` a duas casas decimais em [concordancia_saeb_ideb.csv](../artigo_01_engenharia_de_dados/concordancia_saeb_ideb.csv). De 2011 a 2023, compare `total_historico` e `urbana_historica`. Em 2007 e 2009, compare `urbana_historica` e `urbana_publicada` em cada ano. A soma usa somente `urbana_publicada`, que coincide com a linha urbana histórica de 2011 em diante.

A Gold vigente fornece todas as tabelas do Artigo 3. O CSV mudancas_total_uf.csv preserva a versão anterior. A conferência de consistência recalcula as diferenças de Português e Matemática a partir das duas edições no CSV de concordância.

```powershell
$repo = (Resolve-Path ../portfolio-pipeline-dados-educacionais).Path
$pythonPipeline = Join-Path $repo '.venv/Scripts/python.exe'
$dados = 'C:/PipelineDadosEducacionais/data'
$arquivo = Join-Path $dados 'execucoes/d20fe86d251b461fbc4ce2a93c4df95c'
$historico = Join-Path $arquivo 'trabalho/data'
& $pythonPipeline -B -X utf8 auditoria_final/experimento_saeb.py --repo $repo --dados $historico --gold (Join-Path $arquivo 'gold_anterior')
& $pythonPipeline -B -X utf8 artigo_01_engenharia_de_dados/conferir_publicacoes.py --gold (Join-Path $dados 'gold') --resultados (Join-Path $repo 'experimentos/saeb_ideb/resultados')
& $pythonPipeline -B -X utf8 artigo_03_indicadores_educacionais/analisar_series.py --gold-dir (Join-Path $dados 'gold/fatos') --output artigo_03_indicadores_educacionais/resultados_descritivos.csv
& $pythonPipeline -B -X utf8 artigo_03_indicadores_educacionais/analisar_pares.py --gold (Join-Path $dados 'gold')
& $pythonPipeline -B -X utf8 artigo_03_indicadores_educacionais/decompor_ideb.py --gold (Join-Path $dados 'gold') --raw (Join-Path $dados 'raw')
```

### Taxas de aprovação e séries de GO e DF

Na raiz do portfólio, com as variáveis acima, execute os módulos de pesquisa do pipeline na revisão 6b7d05a. O parâmetro de saída identifica a pasta do primeiro artigo. Esses dois comandos leem a Raw vigente.

```powershell
$artigo = (Resolve-Path artigo_01_engenharia_de_dados).Path
Push-Location $repo
try {
    & $pythonPipeline -B -X utf8 -m experimentos.saeb_ideb.aprovacao --raw (Join-Path $dados 'raw') --saida (Join-Path $artigo 'aprovacao_ideb.csv')
    & $pythonPipeline -B -X utf8 -m experimentos.saeb_ideb.go_df --raw (Join-Path $dados 'raw') --saida (Join-Path $artigo 'go_df.csv')
} finally {
    Pop-Location
}
```

A coluna ideb de aprovacao_ideb.csv guarda uma taxa percentual da planilha do índice. A coluna ideb de concordancia_saeb_ideb.csv guarda a proficiência dessa mesma publicação. Em go_df.csv, ideb é a nota do índice com uma casa decimal. Para a sensibilidade da seção 4.1 do Artigo 3, selecione MT e AF na tabela de concordância e calcule 2023 menos 2007 por UF. Repita com 25 UFs e depois com as 27 usando a coluna ideb em 2007. O teste de consistência refaz as três contas.

### Artigos 1 e 2

O script [experimento_saeb.py](experimento_saeb.py) extrai `src` e `requirements.lock` diretamente da revisão `87dfd0b` com `git archive` em um diretório temporário. A consulta exige um clone com histórico Git. Os arquivos do SAEB são copiados para duas áreas temporárias e conferidos com o manifesto. Cada execução processa as nove edições e o agregado estadual de 2023 até a Silver.

O Artigo 1 usa a função de comparação do projeto para obter a diferença entre a média ponderada por presentes e o resultado oficial. Para o Artigo 2, os [onze pares de hashes](../artigo_02_qualidade_reprodutibilidade/repeticao_saeb.csv) são calculados antes dos [324 ensaios](../artigo_02_qualidade_reprodutibilidade/ensaios_saeb.csv). Cada ensaio trabalha sobre cópias novas em memória. A coluna `par` identifica a segunda UF quando a intervenção exige duas linhas. A coluna `resultado` informa se houve rejeição na estrutura, rejeição no confronto ou aceitação final. Esses casos não se somam à suíte de testes do pipeline.

### Artigo 2 e validação contra a Raw

O [commit `aa35517` do pipeline](https://github.com/miltonRafa/PipelineDadosEducacionais/commit/aa3551789289bcc713c29901153a40ac7933f4bc) contém os validadores ampliados e os seis testes de regressão. A primeira rodada do experimento continua vinculada à revisão `87dfd0b`.

O mesmo comando aplica [reforco_saeb.patch](reforco_saeb.patch) ao código temporário somente depois da rodada de referência. O arquivo de alterações tem como base a revisão `87dfd0b` do [pipeline](https://github.com/miltonRafa/PipelineDadosEducacionais) e acompanha o código sob a [licença do projeto](https://github.com/miltonRafa/PipelineDadosEducacionais/blob/87dfd0bd7fc33de6751ae29f0f2d8b0a29726c40/LICENSE). A aplicação em cópia limpa reproduziu os arquivos Python de `src` e `tests` da versão avaliada.

As [216 comparações](../artigo_02_qualidade_reprodutibilidade/confronto_raw_saeb.csv) usam as duas funções originais já carregadas e acrescentam o confronto com a leitura direta da Raw. Cada linha registra as duas decisões. Os 72 controles e os 36 casos de acréscimo simultâneo repetem cenários da primeira rodada. Os 108 casos adicionais alteram as siglas, a coluna ou a linha nas duas tabelas. As mensagens indicam a primeira diferença encontrada.

Para repetir o [ensaio de bloqueio](ensaio_bloqueio.py), use o repositório do pipeline com o reforço já aplicado. Para partir da revisão original, extraia o código em diretório novo e aplique a extensão uma vez. Os comandos abaixo usam o Python do ambiente do pipeline definido acima.

```powershell
$isolado = Join-Path $env:TEMP ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $isolado | Out-Null
$zip = Join-Path $isolado 'codigo.zip'
$codigo = Join-Path $isolado 'pipeline'
$patch = (Resolve-Path auditoria_final/reforco_saeb.patch).Path
git -C $repo archive --format=zip -o $zip 87dfd0bd7fc33de6751ae29f0f2d8b0a29726c40
Expand-Archive -LiteralPath $zip -DestinationPath $codigo
git -C $codigo apply --no-index $patch
& $pythonPipeline -B -X utf8 auditoria_final/ensaio_bloqueio.py --repo $codigo --dados $historico
```

O ensaio requer os 54 insumos. Executa `full` em uma área temporária, inicia `gold` e modifica somente as cópias de trabalho do SAEB após a validação da Bronze. O sucesso exige a exceção específica de divergência na Raw e a manutenção dos hashes anteriores da publicação isolada. A saída esperada identifica o Acre em 2007 e onze arquivos preservados. Nenhuma intervenção é feita no diretório de origem.

O [inventário das execuções integrais](../artigo_02_qualidade_reprodutibilidade/inventario_raw_saeb.csv) é um registro das execuções identificadas nas colunas. Para comparar outra execução com esses hashes, use os caminhos relativos à pasta `data` da área de trabalho para Bronze e Silver e à pasta `data` publicada para Gold. A área de trabalho consta no campo `trabalho` de `execucoes/<id>/estado.json`. Calcule o SHA-256 com `Get-FileHash -Algorithm SHA256` em cada caminho. O manifesto da Gold é comparado apenas antes e depois da tentativa bloqueada, pois contém o identificador e o horário de cada execução.

### Artigo 3

O script [analisar_pares.py](../artigo_03_indicadores_educacionais/analisar_pares.py) valida os hashes das quatro tabelas de fatos e confere os 190 resumos publicados com tolerância de 0,0000000051 para os valores numéricos representados com oito casas decimais. A publicação urbana local `774b3e16d2a24e6c8f4dbaa00e31033f` substitui as estatísticas anteriores do SAEB para o Artigo 3. Dos 54 insumos, mudaram apenas os dois agregados do SAEB de 2007 e 2009. Na Gold, só mudou `fato_saeb.parquet`. Os 19 controles passaram. Os 190 resumos, 62 comparações, 54 pares e 54 decomposições foram recalculados. As proficiências urbanas de 2019 e 2023 coincidem integralmente com as da planilha do IDEB a duas casas.

As [62 comparações pareadas](../artigo_03_indicadores_educacionais/variacoes_pareadas.csv) resultam de 14 séries em quatro janelas comuns, mais duas comparações de TDI a partir de 2010 e quatro de SAEB a partir de 2013. A Tabela 2 apresenta oito recortes de 2019 a 2023. Para cada UF, a variação corresponde ao valor final menos o inicial.

A reexecução local dos cálculos não atende à exigência de [reprodução independente](INSTRUCOES_REPRODUCAO_INDEPENDENTE.md).

## Componentes do IDEB no Artigo 3

Execute [decompor_ideb.py](../artigo_03_indicadores_educacionais/decompor_ideb.py) depois de analisar os pares. São necessários pandas, pyarrow e openpyxl. O programa verifica a planilha do IDEB contra o manifesto da publicação, refaz as comparações do SAEB e confere os índices de 2019 e 2023 com a Gold. O [CSV](../artigo_03_indicadores_educacionais/decomposicao_ideb.csv) mantém 54 registros. A coluna `linha` remete à aba de cada etapa. Para reproduzir a Tabela 3, filtre `alta_IDEB_queda_MT` por verdadeiro, agrupe por etapa e calcule a média de `parcela_N`, `parcela_P` e `delta_produto`. Para a comparação territorial, selecione em mudancas_total_uf.csv os casos com IDEB positivo e MT negativo. Cruze por UF e etapa com as parcelas da decomposição.
