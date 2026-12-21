"""Verificações locais dos dados e das referências dos três manuscritos."""

import csv
import re
import unittest
from collections import Counter
from pathlib import Path

AUDITORIA = Path(__file__).resolve().parent
ARTIGOS = sorted(AUDITORIA.parent.glob("artigo_0*"))


def linhas(arquivo):
    with arquivo.open(encoding="utf-8-sig", newline="") as entrada:
        return list(csv.DictReader(entrada))


class Consistencia(unittest.TestCase):
    def test_pdfs_e_posicao_das_ilustracoes(self):
        for numero, pasta in enumerate(ARTIGOS, 1):
            with self.subTest(artigo=numero):
                pdf = pasta / f"Artigo {numero}.pdf"
                self.assertEqual(pdf.read_bytes()[:5], b"%PDF-")
                texto = (pasta / "main.tex").read_text(encoding="utf-8")
                texto = re.sub(r"\\input\{(fluxo_\w+)\}",
                               lambda m: (pasta / f"{m[1]}.tex").read_text(encoding="utf-8"),
                               texto)
                texto = re.sub(r"(?m)^%[^\n]*\n", "", texto)
                blocos = list(re.finditer(r"\\begin\{(figure|table)\}(.*?)\\end\{\1\}", texto, re.S))
                self.assertEqual(len(blocos), {1: 7, 2: 4, 3: 6}[numero])
                for bloco in blocos:
                    self.assertTrue(bloco[2].startswith("[H]"))
                    self.assertRegex(texto[:bloco.start()], r"\n\s*\n\Z")
                    self.assertRegex(texto[bloco.end():], r"^\s*\n\s*\n")

    def test_busca_e_triagem(self):
        consultas = linhas(AUDITORIA / "consultas_estruturadas.csv")
        ocorrencias = linhas(AUDITORIA / "recuperacao_bibliografica.csv")
        triagem = linhas(AUDITORIA / "triagem_bibliografica.csv")
        frequencias = Counter(r["id"] for r in ocorrencias)
        decisoes = {r["id"]: r["decisao"] for r in triagem}
        self.assertEqual(len(decisoes), len(triagem))
        self.assertEqual(dict(frequencias), {r["id"]: int(r["ocorrencias"]) for r in triagem})
        self.assertTrue(all(r["motivo"].strip() for r in triagem))
        categorias = {
            "incluidos_agora": "Incluído nesta rodada",
            "ja_citados": "Já incluído",
            "excluidos_apos_consulta_texto": "Excluído após consulta ao texto",
            "excluidos_triagem": "Excluído",
        }
        self.assertEqual(set(decisoes.values()), set(categorias.values()))
        vistos = set()
        for consulta in consultas:
            nome = consulta["consulta"]
            with self.subTest(consulta=nome):
                ids = [r["id"] for r in ocorrencias if r["consulta"] == nome]
                novos = set(ids) - vistos
                vistos.update(ids)
                self.assertEqual(len(ids), int(consulta["exportados"]))
                self.assertEqual(len(novos), int(consulta["ids_novos"]))
                self.assertEqual(len(ids) - len(novos), int(consulta["repeticoes"]))
                totais = Counter(decisoes[i] for i in novos)
                for campo, categoria in categorias.items():
                    self.assertEqual(totais[categoria], int(consulta[campo]))
        self.assertEqual(vistos, set(decisoes))
        self.assertEqual(sum(int(c["exportados"]) for c in consultas), len(ocorrencias))

    def test_citacoes_fichas_e_doi(self):
        self.assertEqual(len(ARTIGOS), 3)
        chaves_globais = []
        identificadores = set()
        for pasta in ARTIGOS:
            with self.subTest(artigo=pasta.name):
                tex = (pasta / "main.tex").read_text(encoding="utf-8")
                bib = (pasta / "referencias.bib").read_text(encoding="utf-8")
                chamadas = re.findall(r"\\cite\w*(?:\[[^\]]*\])?\{([^{}]+)\}", tex)
                citadas = {k.strip() for grupo in chamadas for k in grupo.split(",")}
                chaves = re.findall(r"@\w+\{([^,]+),", bib)
                self.assertEqual(len(chaves), len(set(chaves)))
                self.assertEqual(citadas, set(chaves))
                chaves_globais.extend(chaves)
                fichas = linhas(pasta / "matriz_bibliografica.csv")
                por_id = {r["id"]: r for r in fichas}
                self.assertEqual(len(fichas), len(por_id))
                self.assertTrue(citadas <= por_id.keys())
                for chave in citadas:
                    for campo, valor in por_id[chave].items():
                        if campo != "doi":
                            self.assertTrue(valor.strip(), (chave, campo))
                doi = {d.lower() for d in re.findall(r"\bdoi\s*=\s*\{([^}]+)\}", bib)}
                self.assertEqual(doi, {por_id[k]["doi"].lower() for k in citadas} - {""})
                identificadores.update(doi)
        self.assertEqual((len(chaves_globais), len(set(chaves_globais))), (38, 32))
        registro = linhas(AUDITORIA / "registro_doi.csv")
        self.assertEqual(identificadores, {r["doi"].lower() for r in registro})
        self.assertEqual(len(registro), len(identificadores))

    def test_tabela_e_trajetorias(self):
        pasta = ARTIGOS[2]
        tex = (pasta / "main.tex").read_text(encoding="utf-8")
        dados = linhas(pasta / "resultados_descritivos.csv")
        series = {
            (r["INDICADOR"], r["ETAPA"], r["SUBGRUPO"], int(r["ANO"])): r
            for r in dados
        }
        self.assertEqual(len(series), len(dados))
        self.assertEqual(len(series), 190)
        self.assertTrue(all(r["N_UFS"] == "27" for r in dados))
        grupos = {
            "aprovação": "APROVACAO", "reprovação": "REPROVACAO",
            "abandono": "ABANDONO", "Portuguesa": "LP", "Matemática": "MT",
        }
        conferidas = set()
        for linha in tex.splitlines():
            if not re.match(r"^(TDI|SAEB|Rendimento|IDEB) --", linha):
                continue
            rotulo, numeros = linha.split("&", 1)
            etapa = "ANOS_INICIAIS" if "Iniciais" in rotulo else "ANOS_FINAIS"
            grupo = next((v for k, v in grupos.items() if k in rotulo), "")
            chave = (rotulo.split()[0].upper(), etapa, grupo)
            self.assertNotIn(chave, conferidas)
            conferidas.add(chave)
            inicio = float(series[(*chave, 2007)]["MEDIA_UF"])
            ultimo = series[(*chave, 2023)]
            fim = float(ultimo["MEDIA_UF"])
            esperado = [inicio, fim, fim - inicio, float(ultimo["MINIMO_UF"]), float(ultimo["MAXIMO_UF"])]
            valores = re.findall(r"[-+]?\d+,\d+", numeros.replace("{,}", ",").replace("--", " a "))
            self.assertEqual(len(valores), 5, chave)
            for valor, calculo in zip(valores, esperado):
                self.assertAlmostEqual(float(valor.replace(",", ".")), calculo, delta=0.0050001, msg=rotulo)
        self.assertEqual(len(conferidas), 14)
        resultados = tex.split(r"\section{Resultados}")[1].split(r"\section{Discussão}")[0]
        for indicador, grupo, campo, anos in [
            ("SAEB", "MT", "MEDIA_UF", [2019, 2021, 2023]),
            ("IDEB", "", "MEDIA_UF", [2019, 2021, 2023]),
            ("TDI", "", "AMPLITUDE_UF", [2007, 2021, 2023]),
        ]:
            for ano in anos:
                valor = float(series[(indicador, "ANOS_INICIAIS", grupo, ano)][campo])
                self.assertIn(f"{valor:.2f}".replace(".", ","), resultados)

    def test_taxas_e_atribuicao_de_uf(self):
        painel = linhas(ARTIGOS[0] / "aprovacao_ideb.csv")
        taxas = {(int(r["ano"]), r["etapa"], r["uf"], r["serie"]): r for r in painel}
        self.assertEqual(len(taxas), 2673)
        self.assertEqual(len(painel), len(taxas))
        for r in painel:
            self.assertEqual(r["coincide"], str(r["ideb"] == r["rendimento"]))
        self.assertEqual(Counter(r["ano"] for r in painel if r["coincide"] == "False"),
                         {"2007": 42, "2009": 12})
        dados = linhas(ARTIGOS[0] / "go_df.csv")
        self.assertEqual({(int(r["ano"]), r["uf_ideb"]) for r in dados},
                         {(ano, uf) for ano in (2007, 2009) for uf in ("GO", "DF")})
        self.assertEqual(len(dados), 4)
        tabela = (ARTIGOS[0] / "main.tex").read_text(encoding="utf8").split(
            r"\label{tab:go-df}")[1].split(r"\bottomrule")[0]
        for r in dados:
            ano, uf, outra = int(r["ano"]), r["uf_ideb"], r["uf_rendimento"]
            self.assertNotEqual(uf, outra)
            valores = [r[k] for k in ("etapa", "ano6", "ano7", "ano8", "ano9")]
            self.assertIn(" & ".join([str(ano), uf, outra, *valores]).replace(".", ","), tabela)
            series = ("etapa", "6", "7", "8", "9")
            ufs = {sigla for a, etapa, sigla, _ in taxas if a == ano and etapa == "AF"}
            self.assertEqual(len(ufs), 27)
            correspondencias = {
                sigla for sigla in ufs
                if [taxas[ano, "AF", sigla, serie]["rendimento"] for serie in series] == valores
            }
            self.assertEqual(correspondencias, {outra})
            for serie, valor in zip(series, valores, strict=True):
                self.assertEqual(taxas[ano, "AF", uf, serie]["ideb"], valor)
                self.assertEqual(taxas[ano, "AF", outra, serie]["rendimento"], valor)
            self.assertAlmostEqual(float(r["P"]), 4 / sum(100 / float(v) for v in valores[1:]), places=6)
            produto = float(r["N"]) * float(r["P"])
            self.assertAlmostEqual(float(r["produto"]), produto, places=6)
            self.assertEqual(float(r["ideb"]), round(produto, 1))

    def test_sensibilidade_2007(self):
        dados = {(r["ano"], r["uf"]): r for r in linhas(ARTIGOS[0] / "concordancia_saeb_ideb.csv")
                 if r["etapa"] == "AF" and r["disciplina"] == "MT"}
        ufs = {u for ano, u in dados if ano == "2007"}
        for campo, go, df, quedas in [("urbana_publicada", 26.28, -5.12, 3), ("ideb", 11.86, 9.30, 2)]:
            delta = {u: float(dados["2023", u]["urbana_publicada"]) - float(dados["2007", u][campo])
                     for u in ufs}
            self.assertEqual(round(sum(delta.values()) / 27, 2), 11.68)
            self.assertEqual(sum(v < 0 for v in delta.values()), quedas)
            self.assertAlmostEqual(delta.pop("GO"), go)
            self.assertAlmostEqual(delta.pop("DF"), df)
            self.assertEqual(round(sum(delta.values()) / 25, 2), 11.77)
            self.assertEqual(sum(v < 0 for v in delta.values()), 2)

    def test_fluxo_concordancia(self):
        pasta = ARTIGOS[0]
        dados = linhas(pasta / "concordancia_saeb_ideb.csv")
        figura = (pasta / "fluxo_concordancia.tex").read_text(encoding="utf-8")
        grupos = [[r for r in dados if int(r["ano"]) >= 2011]]
        grupos.extend([r for r in dados if r["ano"] == ano] for ano in ("2007", "2009"))
        self.assertEqual([len(g) for g in grupos], [756, 108, 108])
        totais = []
        for grupo in grupos:
            n = sum(r["urbana_publicada"] == r["ideb"] for r in grupo)
            self.assertIn(r"\textbf{" + f"{n} de {len(grupo)}" + "}", figura)
            totais.append(n)
        soma = " + ".join(map(str, totais))
        self.assertIn(f"{soma} = {sum(totais)}", figura)
        self.assertEqual(sum(totais), 968)

    def test_populacao_e_edicao(self):
        painel = linhas(ARTIGOS[0] / "concordancia_saeb_ideb.csv")
        chave = {(int(r["ano"]), r["uf"], r["etapa"], r["disciplina"]): r for r in painel}
        self.assertEqual(len(chave), 972)
        self.assertEqual(len(painel), 972)
        for (ano, uf, etapa, disc), r in chave.items():
            igual = r["urbana_publicada"] == r["ideb"]
            self.assertEqual(r["coincide"], str(igual))
            if ano == 2007 and uf in {"GO", "DF"} and etapa == "AF":
                outro = "DF" if uf == "GO" else "GO"
                self.assertFalse(igual)
                self.assertEqual(r["urbana_publicada"], chave[ano, outro, etapa, disc]["ideb"])
            else:
                self.assertTrue(igual)
        for anos, campo, n in [(range(2011, 2024), "total_historico", 1),
                               (range(2011, 2024), "urbana_historica", 756),
                               ([2007], "urbana_historica", 0), ([2009], "urbana_historica", 1)]:
            self.assertEqual(sum(r[campo] == r["ideb"] for r in painel if int(r["ano"]) in anos), n)
        for arquivo, coluna in [("mudancas_total_uf.csv", "total_historico"),
                                ("mudancas_uf.csv", "urbana_publicada")]:
            grupo = linhas(ARTIGOS[2] / arquivo)
            self.assertEqual(len(grupo), 54)
            for r in grupo:
                etapa = "AF" if r["etapa"] == "ANOS_FINAIS" else "AI"
                for disc in ("MT", "LP"):
                    x, y = (float(chave[ano, r["UF"], etapa, disc][coluna]) for ano in (2019, 2023))
                    self.assertAlmostEqual(y - x, float(r[disc]))
            if coluna == "total_historico":
                anteriores = {(r["etapa"], r["UF"]) for r in grupo if float(r["MT"]) < 0 < float(r["IDEB"])}
                self.assertEqual(len(anteriores), 25)
                dados = linhas(ARTIGOS[2] / "decomposicao_ideb.csv")
                self.assertEqual(sum((r["etapa"], r["UF"]) in anteriores and
                                     float(r["parcela_N"]) < 0 for r in dados), 23)

    def test_decomposicao_ideb(self):
        pasta = ARTIGOS[2]
        dados = linhas(pasta / "decomposicao_ideb.csv")
        pares = {(r["etapa"], r["UF"]): r for r in linhas(pasta / "mudancas_uf.csv")}
        self.assertEqual(len(dados), 54)
        self.assertEqual({(r["etapa"], r["UF"]) for r in dados}, set(pares))
        casos, alternativos = [], []
        for r in dados:
            par = pares[r["etapa"], r["UF"]]
            n0, n1, p0, p1, i0, i1 = [float(r[f"{campo}_{ano}"])
                                      for campo in ("N", "P", "IDEB") for ano in (2019, 2023)]
            self.assertEqual((round(n0*p0, 1), round(n1*p1, 1)), (i0, i1))
            self.assertAlmostEqual(i1-i0, float(par["IDEB"]))
            self.assertAlmostEqual(float(r["delta_MT_saeb"]), float(par["MT"]))
            self.assertAlmostEqual(float(r["parcela_N"]), (n1-n0)*(p0+p1)/2)
            self.assertAlmostEqual(float(r["parcela_P"]), (p1-p0)*(n0+n1)/2)
            self.assertAlmostEqual(float(r["delta_produto"]), n1*p1-n0*p0)
            selecionado = i1 > i0 and float(par["MT"]) < 0
            self.assertEqual(r["alta_IDEB_queda_MT"], str(selecionado))
            if selecionado:
                casos.append(r)
            if i1 > i0 and float(r["MT_planilha_2023"]) < float(r["MT_planilha_2019"]):
                alternativos.append(r)
        self.assertEqual((len(casos), len({r["UF"] for r in casos})), (29, 18))
        self.assertEqual({(r["etapa"], r["UF"]) for r in casos if float(r["parcela_N"]) >= 0},
                         {("ANOS_INICIAIS", uf) for uf in ("GO", "PB", "AP")}
                         | {("ANOS_FINAIS", uf) for uf in ("AM", "PA")})
        estritos = [r for r in casos if float(r["delta_MT_saeb"]) < -1]
        self.assertEqual(len(estritos), 23)
        self.assertTrue(all(float(r["parcela_N"]) < 0 for r in estritos))
        self.assertTrue(all(r in alternativos for r in casos))
        self.assertEqual(len(alternativos), 29)
        self.assertEqual(sum(float(r["parcela_N"]) < 0 for r in alternativos), 24)
        self.assertTrue(all(float(r["parcela_P"]) > 0 for r in alternativos))
        es = next(r for r in casos if r["UF"] == "ES" and r["etapa"] == "ANOS_INICIAIS")
        self.assertEqual(round(float(es["N_2023"]) * float(es["P_2019"]), 3), 5.891)
        exemplo = (pasta / "main.tex").read_text(encoding="utf-8").split(
            r"\label{tab:componentes}")[1].split(r"\section{Discussão}")[0].replace("{,}", ".")
        self.assertIn(f'linha {es["linha"]}', exemplo)
        for ano in (2019, 2023):
            n, p = (float(es[f"{campo}_{ano}"]) for campo in ("N", "P"))
            self.assertIn(fr"{n:.6f} \times {p:.6f} \approx {n*p:.5f}", exemplo)
        for campo in ("N", "P"):
            self.assertIn(f'{float(es[f"parcela_{campo}"]):+.7f}', exemplo)
        self.assertIn(f'{float(es["delta_produto"]):.5f}', exemplo)
        tabela = (pasta / "main.tex").read_text(encoding="utf-8").split(
            r"\label{tab:componentes}")[1].split(r"\bottomrule")[0]
        for nome in ("Anos Iniciais", "Anos Finais"):
            grupo = [r for r in casos if r["etapa"] == nome.upper().replace(" ", "_")]
            valores = [len(grupo), sum(float(r["parcela_N"]) < 0 for r in grupo),
                       sum(float(r["parcela_P"]) > 0 for r in grupo)]
            valores += [round(sum(float(r[k]) for r in grupo)/len(grupo), 3)
                        for k in ("parcela_N", "parcela_P", "delta_produto")]
            linha = next(s for s in tabela.splitlines() if s.startswith(nome + " &"))
            self.assertEqual([float(x) for x in re.findall(r"[+-]?\d+(?:\.\d+)?",
                                                           linha.replace("{,}", "."))], valores)

    def test_confronto_saeb(self):
        dados = linhas(ARTIGOS[0] / "comparacao_saeb.csv")
        self.assertEqual(len({(r["UF"], r["METRICA"]) for r in dados}), 108)
        self.assertEqual(len(dados), 108)
        for r in dados:
            diferenca = float(r["CALCULADO"]) - float(r["OFICIAL"])
            self.assertAlmostEqual(diferenca, float(r["DIFERENCA"]))
            self.assertAlmostEqual(abs(diferenca), float(r["DIF_ABS"]))
            self.assertNotEqual(round(float(r["CALCULADO"]), 2), round(float(r["OFICIAL"]), 2))
        for metrica, media in (("AI_LP", 0.94), ("AI_MT", 1.01), ("AF_LP", 1.82), ("AF_MT", 1.79)):
            grupo = [r for r in dados if r["METRICA"] == metrica]
            self.assertEqual(len(grupo), 27)
            self.assertEqual([r["UF"] for r in grupo if float(r["DIFERENCA"]) < 0], ["AL"])
            self.assertEqual(round(sum(float(r["DIF_ABS"]) for r in grupo) / 27, 2), media)

    def test_ensaios_e_repeticao(self):
        hashes = linhas(ARTIGOS[1] / "repeticao_saeb.csv")
        self.assertEqual(len({r["arquivo"] for r in hashes}), 11)
        for r in hashes:
            self.assertRegex(r["A"], r"^[0-9a-f]{64}$")
            self.assertEqual(r["A"], r["B"])
        ensaios = linhas(ARTIGOS[1] / "ensaios_saeb.csv")
        self.assertEqual(len(ensaios), 324)
        self.assertEqual(len({r["uf"] for r in ensaios}), 27)
        for fim, cenarios in {
            "estrutura": ("remocao", "duplicata", "dominio"),
            "cotejo": ("incremento", "troca", "linhagem"),
            "aceito": ("original", "ordem", "referencia_alterada"),
        }.items():
            for caso in cenarios:
                grupo = [r for r in ensaios if r["caso"] == caso]
                self.assertEqual(len({(r["ano"], r["etapa"], r["disciplina"]) for r in grupo}), 36)
                self.assertEqual({r["resultado"] for r in grupo}, {fim}, caso)

    def test_comparacoes_pareadas_saeb(self):
        pasta = ARTIGOS[1]
        dados = linhas(pasta / "confronto_raw_saeb.csv")
        originais = linhas(pasta / "ensaios_saeb.csv")
        tex = (pasta / "main.tex").read_text(encoding="utf-8")
        tabela = tex.split(r"\label{tab:direto}")[1].split(r"\end{tabularx}")[0]
        numeros = re.findall(r"& (\d+) & (\d+) & (\d+)", tabela)
        campos = ("ano", "etapa", "disciplina", "uf")
        def alvos(grupo):
            return {tuple(r[c] for c in campos) for r in grupo}
        base = alvos([r for r in originais if r["caso"] == "referencia_alterada"])
        self.assertEqual(len(base), 36)
        self.assertEqual(len(dados), 216)
        casos = ("original", "ordem", "referencia_alterada", "siglas", "coluna", "linha")
        for caso, valores in zip(casos, numeros, strict=True):
            grupo = [r for r in dados if r["caso"] == caso]
            self.assertEqual(alvos(grupo), base)
            self.assertEqual({r["anterior"] for r in grupo}, {"aceito"})
            esperado = "aceito" if caso in ("original", "ordem") else "rejeitado"
            self.assertEqual({r["com_raw"] for r in grupo}, {esperado})
            self.assertTrue(all(bool(r["mensagem"]) == (esperado == "rejeitado") for r in grupo))
            rejeitados = sum(r["com_raw"] == "rejeitado" for r in grupo)
            self.assertEqual(tuple(map(int, valores)), (len(grupo), 0, rejeitados))
        hashes = linhas(pasta / "inventario_raw_saeb.csv")
        self.assertEqual(len({r["arquivo"] for r in hashes}), 63)
        self.assertEqual(Counter(r["arquivo"].split("/")[0] for r in hashes),
                         {"bronze": 48, "silver": 5, "gold": 10})
        for r in hashes:
            self.assertRegex(r["90d5f19b"], r"^[0-9a-f]{64}$")
            self.assertEqual(r["90d5f19b"], r["b2fda528"])

    def test_pares_e_quartis(self):
        pasta = ARTIGOS[2]
        pares = linhas(pasta / "variacoes_pareadas.csv")
        self.assertEqual(len(pares), 62)
        for r in pares:
            self.assertEqual(sum(int(r[k]) for k in ("queda", "igual", "alta")), 27)
        mudancas = linhas(pasta / "mudancas_uf.csv")
        for etapa, divergentes, sensibilidade in (("ANOS_INICIAIS", 13, 9), ("ANOS_FINAIS", 16, 14)):
            grupo = [r for r in mudancas if r["etapa"] == etapa]
            self.assertEqual(len({r["UF"] for r in grupo}), 27)
            altas = [float(r["MT"]) for r in grupo if float(r["IDEB"]) > 0]
            self.assertEqual(sum(x < 0 for x in altas), divergentes)
            self.assertEqual(sum(x < -1 for x in altas), sensibilidade)
        quartis = linhas(pasta / "dispersao_tdi.csv")
        self.assertEqual(len({(r["ano"], r["etapa"]) for r in quartis}), 34)
        for r in quartis:
            ordem = [float(r[k]) for k in ("minimo", "q1", "mediana", "q3", "maximo")]
            self.assertEqual(ordem, sorted(ordem))
            self.assertAlmostEqual(ordem[3] - ordem[1], float(r["aiq"]))

    def test_tabela_pareada(self):
        pasta = ARTIGOS[2]
        tex = (pasta / "main.tex").read_text(encoding="utf-8").replace("{,}", ",")
        tabela = tex.split(r"\label{tab:pares}")[1].split(r"\end{tabular*}")[0]
        dados = linhas(pasta / "variacoes_pareadas.csv")
        termos = {"IDEB": ("IDEB", ""), "Matemática": ("SAEB", "MT"),
                  "Língua Portuguesa": ("SAEB", "LP"), "Aprovação": ("RENDIMENTO", "APROVACAO")}
        vistos = set()
        for linha in tabela.splitlines():
            partes = [x.strip() for x in linha.split("&")]
            if len(partes) != 7 or partes[1] not in termos:
                continue
            if partes[0]:
                etapa = "ANOS_" + partes[0].upper()
            indicador, grupo = termos[partes[1]]
            r, = [r for r in dados if r["indicador"] == indicador and r["grupo"] == grupo
                  and r["etapa"] == etapa and r["inicio"] == "2019" and r["fim"] == "2023"]
            campos = ["media_delta", "mediana_delta", "queda", "igual", "alta"]
            for valor, campo in zip(partes[2:], campos, strict=True):
                numero = float(valor.strip("$\\ ").replace(",", "."))
                self.assertAlmostEqual(numero, float(r[campo]), delta=0.005)
            vistos.add((etapa, indicador, grupo))
        self.assertEqual(len(vistos), 8)


if __name__ == "__main__":
    unittest.main()
