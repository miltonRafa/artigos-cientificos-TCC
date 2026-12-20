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
            valores = re.findall(r"[-+]?\d+,\d+", numeros.replace("--", " a "))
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


if __name__ == "__main__":
    unittest.main()
