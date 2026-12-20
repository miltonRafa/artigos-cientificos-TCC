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
        for etapa, divergentes, sensibilidade in (("ANOS_INICIAIS", 10, 9), ("ANOS_FINAIS", 15, 13)):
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
