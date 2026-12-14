"""Testes do port scanner em Python. Usam apenas 127.0.0.1, sem rede externa.

Rodar a partir de python/port_scanner:
    python3 -m unittest discover -s tests -v
"""

import os
import socket
import sys
import unittest

# Permite importar port_scanner.py da pasta acima.
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import port_scanner  # noqa: E402


def porta_livre():
    """Pede ao sistema uma porta livre e a fecha em seguida (fica fechada)."""
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        return s.getsockname()[1]


class TestHostValido(unittest.TestCase):
    def test_aceita_ip_e_nome(self):
        for host in ["127.0.0.1", "localhost", "scanme.example", "::1"]:
            self.assertTrue(port_scanner.host_valido(host), host)

    def test_recusa_caracteres_de_shell(self):
        for host in ["127.0.0.1;id", "a b", "$(id)", "host|nc", "a&b"]:
            self.assertFalse(port_scanner.host_valido(host), host)

    def test_recusa_vazio_e_hifen_inicial(self):
        self.assertFalse(port_scanner.host_valido(""))
        self.assertFalse(port_scanner.host_valido("-e"))


class TestLerPortas(unittest.TestCase):
    def test_lista_e_intervalo(self):
        self.assertEqual(port_scanner.ler_portas("80,22,20-23"), [20, 21, 22, 23, 80])

    def test_limites(self):
        self.assertEqual(port_scanner.ler_portas("1,65535"), [1, 65535])

    def test_recusa_portas_invalidas(self):
        for texto in ["0", "70000", "abc", "", "30-20", "22,", "1-70000"]:
            with self.assertRaises(ValueError, msg=texto):
                port_scanner.ler_portas(texto)


class TestVarredura(unittest.TestCase):
    def setUp(self):
        # Abre um servidor local para ter uma porta aberta de verdade.
        self.servidor = socket.socket()
        self.servidor.bind(("127.0.0.1", 0))
        self.servidor.listen()
        self.aberta = self.servidor.getsockname()[1]

    def tearDown(self):
        self.servidor.close()

    def test_porta_aberta(self):
        self.assertTrue(port_scanner.verificar_porta("127.0.0.1", self.aberta))

    def test_porta_fechada(self):
        self.assertFalse(port_scanner.verificar_porta("127.0.0.1", porta_livre()))

    def test_varrer_varias_portas(self):
        fechada = porta_livre()
        resultado = port_scanner.varrer("127.0.0.1", [self.aberta, fechada])
        self.assertEqual(resultado, {self.aberta: True, fechada: False})


if __name__ == "__main__":
    unittest.main()
