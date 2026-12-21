# Auditoria bibliográfica de 19/12/2026, revista em 21/12/2026

As bibliografias têm 14 entradas no Artigo 1, 12 no Artigo 2 e 12 no Artigo 3. As 38 entradas correspondem a 32 obras distintas. O TCC e a nota informativa do IDEB são comuns aos três textos. A nota técnica de concepção do IDEB e o trabalho de Soares et al. estão nos Artigos 1 e 3. As matrizes registram as fontes e seus limites.

A revisão acrescentou quatro documentos institucionais à busca bibliográfica anterior. A nota informativa do IDEB 2023, pp. 2–3, delimita a população. Os relatórios de amostragem do SAEB 2007 e 2009, p. 4, tratam do recálculo. A nota técnica do SAEB 2023, item 8.9, descreve os agregados. Os endereços das planilhas e os documentos consultados para conferir os resultados constam no [inventário](fontes_revisao_saeb_20261220.csv). A busca de artigos científicos e a triagem histórica continuam com seus totais originais.

A [busca estruturada](../PROTOCOLO_BIBLIOGRAFICO.md) acrescentou Bertucini et al., Silva et al. e Dhruv e Dubey ao Artigo 2 e Buranello et al. e Venâncio et al. ao Artigo 3. Barros et al. também foi recuperado por título no OpenAlex sem DOI indexado. A correspondência com a edição da SBC foi conferida pela primeira página, autoria, título e paginação.

## Identificadores, avisos e versões

O [registro por DOI](registro_doi.csv) cobre os 17 identificadores distintos informados pelas fontes citadas. Quinze têm metadados no Crossref, um no DataCite e um foi verificado no periódico. Os campos de atualização e relações são os efetivamente devolvidos pela base; relações com traduções, figuras e versões não são, por si, avisos de retratação.

Para os 17 identificadores, o campo de retratação do OpenAlex retornou falso. O cruzamento com o campo `OriginalPaperDOI` das 74.813 linhas do conjunto Retraction Watch consultado em 19/12 não encontrou correspondências. Esse resultado tem data e cobertura específicas. Para Barros et al., a consulta OpenAlex usou W7215978479 por título. [Base Retraction Watch distribuída pela Crossref](https://gitlab.com/crossref/retraction-watch-data/-/raw/main/retraction_watch.csv). SHA-256 do CSV consultado: `42d1e52935f03ad6a6ffba7873a50587d25f0c9809dc7b5cb71ccef369741fee`.

| Caso | Verificação e decisão |
|---|---|
| Barros et al. | O PDF e o portal imprimem 10.5753/jidm.2024.3570. O resolvedor e a API Crossref retornaram 404. O artigo mantém o DOI como informação editorial, explicita a ressalva e oferece o [link funcional do periódico](https://journals-sol.sbc.org.br/index.php/jidm/article/view/3570). |
| Soares et al. | O DataCite identifica o depósito da versão do capítulo e as relações com os anais e o registro de versões. As páginas 299–307 pertencem aos anais. |
| Cito e Marôco | O PDF Springer tem 27 páginas e o preprint arquivado tem 35. O resumo e a seção de limitações na edição publicada sustentam as alegações nas pp. 1 e 23. |
| de Visser et al. | A folha de rosto e o registro Crossref incluem Anna Niehues após Peter A. C. ’t Hoen. A lista de onze autores foi corrigida no BibTeX e na ficha. |
| Bertucini et al. e Silva et al. | Os PDFs da SBC e os registros Crossref identificam os anais ERBD 2023, pp. 31–40, e SBBD 2025, pp. 630–643. Para o primeiro, a chamada usa a posição da página no PDF avulso. |
| Dhruv e Dubey | A referência identifica periódico, DOI e o manuscrito aberto v2. As páginas 2–5 remetem a esse manuscrito, cuja paginação começa em 1. |
| DataIF | A folha de rosto identifica três autores. O catálogo descreve a monografia sob o nome do aluno e registra os outros nomes como orientadores. O BibTeX segue a autoria impressa no texto citado. |
| Fontes sem DOI informado | Wanderley et al. e a dupla Andrade e Andrade têm publicação em periódico; Ilha e DataIF têm registro institucional; Garcia tem PDF fixado por commit. As quatro fontes do Inep e a documentação Microsoft têm autoria institucional e localizador por página ou seção. O catálogo da UFSM diferencia dissertação de preprint. Não se aplica a esses documentos a inferência automática por DOI. |
| PROV-DM | A [errata dm-1 da W3C](https://www.w3.org/2011/prov/errata.html) trata do namespace XSD na seção 1.4. O Artigo 2 cita a conceituação de entidades, atividades e agentes nas seções 2.1 e 5.1. |

As fichas distinguem consulta de texto integral, cotejo de seções, leitura histórica registrada e exclusão por escopo. A obtenção de um PDF ou um resultado negativo em uma base de avisos não certifica a validade do trabalho. Para localizar os arquivos de origem e as passagens, consultar as matrizes por artigo, os inventários em `referencias/` e a [conferência das citações](CONFERENCIA_FIDELIDADE_CITACOES.md).
