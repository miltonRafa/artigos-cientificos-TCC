# Instruções para reprodução computacional independente

## Objetivo e escopo

Este roteiro permite que uma pessoa que não participou do desenvolvimento ou
da análise execute o pipeline de dados educacionais em outro computador e
registre o resultado. O aplicativo Windows executa a aquisição estrita dos
insumos, o processamento completo e as validações das camadas.

Uma execução externa documenta a reprodução computacional do pipeline; não é,
por si só, uma auditoria independente de todas as decisões metodológicas nem
uma revisão das conclusões científicas. O aplicativo também não executa a
suíte de testes de software: os relatórios deixam esse limite explícito.

## O que a pessoa precisa

- Um computador Windows compatível, diferente do usado para produzir os
  resultados do artigo, com acesso à internet.
- O aplicativo público
  [EduDados Brasil — Indicadores da Educação Básica na Microsoft Store](https://apps.microsoft.com/detail/9P0WB9XF63RT?hl=pt-br&gl=BR&ocid=pdpshare).
- Para a etapa opcional do Artigo 3, os repositórios-fonte:
  [pipeline](https://github.com/miltonRafa/PipelineDadosEducacionais/tree/80ab6ad)
  e [artigos](https://github.com/miltonRafa/artigos-cientificos-TCC).
- Não é necessário instalar Python, Git ou VS Code. O Power BI Desktop não é
  necessário para executar ou validar o pipeline.
- Recomenda-se que a pessoa não seja autora, desenvolvedora ou colaboradora
  direta do pipeline ou das análises. Se houver participação anterior, ela
  deve ser declarada no registro da execução.

## Identificação da versão

Para reproduzir a série urbana, confirme a versão 1.3.0 do aplicativo e os hashes dos insumos. Caso a loja ainda distribua a versão 1.2.5, uma execução com ela documenta a série anterior. Registre separadamente o número da versão, os arquivos de 2007 e 2009 e o manifesto. O ensaio de alterações controladas do Artigo 2 usa a cópia histórica indicada no roteiro de análises.

## Execução

1. Instale e abra o aplicativo pela Microsoft Store. Registre a versão exibida
   no cabeçalho da janela e a versão/build do Windows.
2. Na navegação do aplicativo, abra **Pipeline** e selecione
   **Baixar dados e executar tudo**. Esse fluxo baixa os insumos oficiais com
   verificação estrita e, em seguida, executa o comando completo. Não use
   apenas **Executar pipeline completo** para esta reprodução se os dados
   ainda não tiverem sido baixados nesta máquina.
3. Aguarde o resultado final. Confirme na visão geral que as camadas Raw,
   Bronze, Silver e Gold aparecem concluídas. O painel deve mostrar 54/54
   arquivos Raw, 36 etapas, 19 controles e 63 Parquets para a versão do
   pipeline descrita neste estudo.
4. Abra **Relatórios** e salve uma cópia, sem alterações, do relatório mais
   recente `validacao_full_*.txt`. Verifique se ele informa:
   - `Resultado: APROVADO` e `Comando executado: full`;
   - 36 etapas aprovadas;
   - 19 de 19 controles de dados aprovados;
   - verificação dos 54 insumos Raw, incluindo comparação SHA-256 com o
     manifesto aprovado;
   - identificador de execução registrado.
5. Abra **Validações** e selecione **Validar publicação Gold**. Em
   **Relatórios**, salve também o relatório `validacao_validate-gold_*.txt`.
   Ele deve aprovar a validação global da Gold, incluindo esquema, contagens,
   domínios, chaves e integridade referencial. Registre o identificador de
   execução que aparece no relatório; nos relatórios de exemplo, ele é o
   mesmo da execução `full`.
6. Se algum passo falhar, não altere os dados ou os arquivos do projeto para
   fazer o controle passar. Guarde o relatório de erro, anote a mensagem
   apresentada e informe o resultado como falha ou execução inconclusiva.

Os relatórios registram que a comparação de hashes foi aprovada, mas podem
não listar o valor SHA-256 individual de cada arquivo. Não invente nem
calcule valores para preencher essa ausência. Se precisar fortalecer a
trilha de auditoria, anexe separadamente o manifesto usado, sua versão e os
hashes dos arquivos obtidos. Por padrão, os relatórios ficam em
`C:\PipelineDadosEducacionais\data\relatorios`; também podem ser abertos pela
seção **Relatórios** do aplicativo.

## O que enviar ao responsável pelo estudo

Envie os dois relatórios TXT originais e um registro breve contendo:

- nome ou identificador do executor e eventual vínculo com o projeto;
- data e fuso horário da execução;
- versão do aplicativo e versão/build do Windows;
- confirmação de que o computador era distinto daquele usado para gerar os
  resultados originais;
- identificador da execução `full` e da validação Gold;
- resultado final e qualquer divergência, erro ou intervenção necessária.

Uma captura da visão geral do aplicativo pode complementar os relatórios,
mas não os substitui. O executor deve indicar se seguiu o roteiro sem ajuda
para corrigir ou modificar o pipeline.

## Reprodução dos números do Artigo 3

A execução do aplicativo valida e publica a Gold; ela não gera, por si só, o
CSV de 190 resumos estatísticos apresentado no Artigo 3. Para reproduzir
também esses números, o executor deve obter o script
`artigo_03_indicadores_educacionais/analisar_series.py`, executá-lo sobre as
quatro fatos Gold recém-geradas e comparar o arquivo produzido com
`resultados_descritivos.csv`. Deve conferir, entre outros resultados, a média
da TDI dos Anos Iniciais de 27,2963% em 2007 e 9,9444% em 2023. Esta etapa
adicional requer um ambiente Python compatível e dependências analíticas; não
faz parte dos controles executados pelo aplicativo.

Para essa etapa opcional, use o código do pipeline no commit `80ab6ad` e
registre também o commit do repositório de artigos de onde obteve o script.
Com Python 3.12 instalado, crie um ambiente e instale as dependências fixadas
no `requirements.lock` do pipeline:

```powershell
py -3.12 -m venv "$env:USERPROFILE\.venvs\pipeline-repro"
& "$env:USERPROFILE\.venvs\pipeline-repro\Scripts\python.exe" -m pip install -r "C:\caminho\para\PipelineDadosEducacionais\requirements.lock"
```

No PowerShell, na raiz do repositório dos artigos, gere uma nova cópia do CSV:

```powershell
& "$env:USERPROFILE\.venvs\pipeline-repro\Scripts\python.exe" `
  ".\artigo_03_indicadores_educacionais\analisar_series.py" `
  --gold-dir "C:\PipelineDadosEducacionais\data\gold\fatos" `
  --output "$env:USERPROFILE\Desktop\resultados_descritivos_reproduzidos.csv"
```

Compare as 190 linhas geradas com o CSV versionado e registre eventuais
diferenças. Se o caminho dos fatos Gold for diferente, informe o diretório que
contém `fato_tdi.parquet`, `fato_ideb.parquet`, `fato_saeb.parquet` e
`fato_rendimento.parquet`.

## Interpretação

Se uma pessoa independente executar o roteiro em outro computador e os
relatórios aprovarem os mesmos controles e resultados, isso sustenta a
reprodução computacional externa do pipeline. A identidade binária dos
Parquets entre computadores não é requisito deste roteiro. A avaliação
independente da adequação das fontes, das regras de transformação e das
interpretações do artigo deve ser registrada separadamente.
