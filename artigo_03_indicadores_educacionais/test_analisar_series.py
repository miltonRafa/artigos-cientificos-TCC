import unittest

import pandas as pd

from analisar_series import UFS, resumir_grupo


class ResumirGrupoTests(unittest.TestCase):
    def setUp(self):
        self.grupo = pd.DataFrame(
            {
                "UF": sorted(UFS),
                "TDI": list(range(1, 28)),
            }
        )

    def test_summarizes_one_value_per_federative_unit(self):
        resultado = resumir_grupo(
            self.grupo,
            indicador="TDI",
            variavel="TDI",
            ano=2023,
            etapa="ANOS_INICIAIS",
            subgrupo="",
        )

        self.assertEqual(resultado["N_UFS"], 27)
        self.assertEqual(resultado["MEDIA_UF"], 14)
        self.assertEqual(resultado["MEDIANA_UF"], 14)
        self.assertEqual(resultado["UF_MINIMO"], "AC")
        self.assertEqual(resultado["UF_MAXIMO"], "TO")
        self.assertEqual(resultado["AMPLITUDE_UF"], 26)

    def test_rejects_missing_or_duplicate_federative_units(self):
        grupos = (
            self.grupo.iloc[:-1],
            pd.concat([self.grupo.iloc[:-1], self.grupo.iloc[[0]]]),
            self.grupo.replace({"UF": {"DF": "BR"}}),
        )
        for grupo in grupos:
            with self.subTest(rows=len(grupo)):
                with self.assertRaises(ValueError):
                    resumir_grupo(
                        grupo,
                        indicador="TDI",
                        variavel="TDI",
                        ano=2023,
                        etapa="ANOS_INICIAIS",
                        subgrupo="",
                    )

    def test_preserves_tied_extreme_ufs(self):
        grupo = self.grupo.copy()
        grupo.loc[1, "TDI"] = 1
        grupo.loc[25, "TDI"] = 27

        resultado = resumir_grupo(
            grupo,
            indicador="TDI",
            variavel="TDI",
            ano=2023,
            etapa="ANOS_INICIAIS",
            subgrupo="",
        )

        self.assertEqual(resultado["UF_MINIMO"], "AC; AL")
        self.assertEqual(resultado["UF_MAXIMO"], "SP; TO")


if __name__ == "__main__":
    unittest.main()
