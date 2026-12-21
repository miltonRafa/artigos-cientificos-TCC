# Revisão científica interna de 20 de dezembro de 2026

A revisão verifica as afirmações dos manuscritos contra os dados e distingue os resultados já presentes no TCC das análises posteriores. O controle é local. A avaliação científica externa e a repetição por terceiros continuam abertas.

## Artigo 1

O TCC já descrevia a ponderação escolar de 2023. A análise adicional testa duas decisões distintas, localização e versão do agregado. Na comparação com a planilha do IDEB, 968 das 972 proficiências da série escolhida coincidem a duas casas. A localização urbana é definida pela nota do Inep para esse recorte. Concordância não estabelece a exatidão de toda a publicação.

As taxas de aprovação de GO e DF nos Anos Finais aparecem em ordem inversa em 2007 e 2009. As proficiências aparecem invertidas em 2007. Mantivemos as associações originais de cada publicação. Conferimos as [2.673 taxas](../artigo_01_engenharia_de_dados/aprovacao_ideb.csv) a uma casa decimal. Das 54 diferenças, 20 pertencem às quatro linhas de GO e DF. As outras 34 não têm explicação individual demonstrada. A etapa e suas séries têm dependência aritmética. A contagem mede campos diferentes e não a frequência de erros independentes.

A [comparação das linhas 132 e 136](../artigo_01_engenharia_de_dados/go_df.csv) usa dez campos para cada combinação de UF e ano nas planilhas de [2023](https://download.inep.gov.br/ideb/resultados/divulgacao_regioes_ufs_ideb_2023.zip) e [2025](https://download.inep.gov.br/ideb/resultados/divulgacao_regioes_ufs_ideb_2025.zip). As 40 comparações coincidem entre versões. A [Tabela 12 do Resumo Técnico do IDEB 2005–2015, p. 34](https://download.inep.gov.br/educacao_basica/portal_ideb/planilhas_para_download/2015/resumo_tecnico_ideb_2005-2015.pdf#page=34) confirma os índices de 3,5 para ambas em 2007 e 3,7 para GO e 3,9 para DF em 2009. Essa publicação não resolve a atribuição das taxas. Não localizamos errata que explique a associação entre as duas UFs. Em 2009 as proficiências coincidem com as da própria UF, o que contraria uma troca integral das linhas nesse ano. Não atribuímos o problema a uma publicação específica.

## Artigo 2

Mantivemos o experimento histórico com 324 ensaios e o teste de leitura direta da Raw. Reexecutamos o experimento sobre os arquivos anteriores à migração. As alterações deliberadas testam controles. Não são indícios de adulteração da fonte. Uma conferência por célula depende da especificação correta da população e da versão.

## Artigo 3

Nos Anos Finais, a variação média de Matemática em 2007–2023 é de 11,68 pontos com 27 UFs e 11,77 com as outras 25. Alterar apenas a atribuição das notas iniciais muda a trajetória de GO de +26,28 para +11,86 e a do DF de −5,12 para +9,30. A redução no DF depende da fonte de 2007. Os 29 casos de 2019–2023 não dependem desses registros. A decomposição informa a contribuição aritmética de rendimento e desempenho e não identifica causas de mudança na aprovação.

## Verificação técnica

O código científico está em [6b7d05a](https://github.com/miltonRafa/PipelineDadosEducacionais/tree/6b7d05ad06860c1d6e15eaa46f09f5a57e8c063b). A versão do aplicativo [1.3.0](https://github.com/miltonRafa/PipelineDadosEducacionais/tree/80ab6ad182bc736879d6b2fb4f1066e496aa36d8) foi testada localmente com os arquivos de uma instalação anterior em cópia isolada. O processo preservou os dois XLSX históricos e reproduziu os 63 Parquets. O TCC e o PBIX permaneceram inalterados. Consulte as [notas do aplicativo](https://github.com/miltonRafa/PipelineDadosEducacionais/blob/80ab6ad182bc736879d6b2fb4f1066e496aa36d8/docs/release_v1.3.0.md) e o [roteiro de reprodução](REPRODUZIR_ANALISES.md).

O [inventário com 124 registros](fontes_revisao_saeb_20261220.csv) inclui os arquivos analisados e seus hashes. Para arquivos textuais do portfólio, o hash usa LF, como no Git. Para os arquivos de origem e PDFs, usa os bytes originais. O hash de um PDF recompilado pode mudar com os metadados da compilação. Para os pacotes, a coluna de arquivo distingue o ZIP do membro extraído. O recorte de 2007–2023 é fixo mesmo quando a planilha inclui anos posteriores.
