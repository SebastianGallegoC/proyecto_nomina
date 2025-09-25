import pytest

from modulos.calculadora_impuestos import CalculadoraImpuestos
from drivers.test_driver import TestDriver
from nomina_sistema import NominaSistema


class TestNivelBase:

    def setup_method(self):
        self.calc = CalculadoraImpuestos()
        self.driver = TestDriver(self.calc)

    def test_isr_salario_bajo(self):
        
        salario = 8000
    
        resultado = self.calc.calcular_isr(salario)
        
        assert resultado == 400  # 5% de 8000

    def test_isr_salario_medio(self):
        resultado = self.calc.calcular_isr(15_000)
        assert resultado == 1500  # 10% de 15000

    def test_seguro_social(self):
        resultado = self.calc.calcular_seguro_social(10_000)
        assert resultado == 625  # 6.25% de 10000

    def test_driver_registra_exito(self):
        msg = self.driver.ejecutar_prueba_unitaria(
            "calcular_isr", (8000,), 400
        )
        assert msg.startswith("✓")
        assert self.driver.resultados[-1]["exito"] is True


class TestIntegracion:

    def setup_method(self):
        self.sistema = NominaSistema()

    def test_nomina_neta(self):
        empleado = {"salario_base": 12_000}
        # Bono 10% = 1200, ISR 10% = 1200, Seguro = 750
        esperado = 11_250.0
        obtenido = self.sistema.calcular_nomina_neta(empleado)
        assert obtenido == esperado
