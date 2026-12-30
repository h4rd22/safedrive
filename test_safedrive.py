import itertools
import statistics
import unittest
from unittest import mock

import safedrive as sd


class TestSafeDrive(unittest.TestCase):
    def test_mediana_ignora_o_sensor_com_defeito(self):
        self.assertEqual(sd.calcular_mediana(40, 41, 500), 41)
        for leituras in itertools.product([0, 1, 2], repeat=3):
            self.assertEqual(sd.calcular_mediana(*leituras), statistics.median(leituras))

    def test_distancia_segura(self):
        # 72 km/h = 20 m/s: 20 m reagindo + 400 / (2 * 0.8 * 9.81) m freando
        self.assertAlmostEqual(sd.calcular_distancia_segura(72, 1.0, 0.8), 45.484, places=3)

    def test_pista_molhada_exige_mais_distancia(self):
        self.assertGreater(sd.calcular_distancia_segura(72, 1.0, 0.4), sd.calcular_distancia_segura(72, 1.0, 0.8))

    def test_status_frontal(self):
        self.assertEqual(sd.status_frontal(80, 90, 1, 50), "SEGURO")  # o da frente está se afastando
        self.assertEqual(sd.status_frontal(80, 60, 50, 50), "SEGURO")
        self.assertEqual(sd.status_frontal(80, 60, 25, 50), "ATENÇÃO")
        self.assertEqual(sd.status_frontal(80, 60, 24.9, 50), "RISCO DE COLISÃO")

    def test_freio_automatico_so_no_risco_de_colisao(self):
        self.assertEqual(sd.status_aeb("RISCO DE COLISÃO"), "ACIONADO")
        self.assertEqual(sd.status_aeb("ATENÇÃO"), "não acionado")

    def test_margem_lateral_cresce_acima_de_80(self):
        self.assertEqual(sd.calcular_margem(80), 0.50)
        self.assertAlmostEqual(sd.calcular_margem(120), 0.90)

    def test_pior_status_define_o_geral(self):
        self.assertEqual(sd.status_geral("SEGURO", "PERIGO DE INVASÃO", "NORMAL"), "INTERVENÇÃO CRÍTICA EXIGIDA")
        self.assertEqual(sd.status_geral("SEGURO", "NORMAL", "ATENÇÃO"), "ATENÇÃO")
        self.assertEqual(sd.status_geral("SEGURO", "NORMAL", "NORMAL"), "NORMAL")

    def test_atrito_zero_e_recusado(self):
        with mock.patch("builtins.input", side_effect=["0", "abc", "0,4"]), mock.patch("builtins.print"):
            self.assertEqual(sd.ler_numero("Atrito: ", minimo=0.05), 0.4)


if __name__ == "__main__":
    unittest.main()
