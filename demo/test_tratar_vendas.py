import unittest
from pathlib import Path
from tratar_vendas import tratar

class TestDemo(unittest.TestCase):
    def test_reconcilia_amostra(self):
        v, rejeicoes, resumo = tratar(Path(__file__).with_name("vendas.csv"))
        self.assertEqual((len(v),len(rejeicoes),len(v)+len(rejeicoes)), (7,3,10))
        self.assertTrue(v.pedido.is_unique)
        self.assertEqual(int(v.valor_centavos.sum()), 22450)
        self.assertEqual(dict(zip(resumo.produto, resumo.receita_centavos)),
                         {"Café":8750,"Arroz":8000,"Feijão":5700})
        self.assertEqual(dict(zip(rejeicoes.pedido, rejeicoes.motivo)),
                         {"A02":"pedido duplicado","A05":"quantidade inválida","A08":"preço inválido"})
