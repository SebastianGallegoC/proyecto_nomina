class CalculadoraBonos:
    """Módulo base para cálculo de bonos"""

    def calcular_bonos(self, empleado: dict) -> float:
        """
        Regla simple y determinista para el taller:
        Bono = 10% del salario_base.
        (Puedes cambiar la regla luego si tu profe lo pide.)
        """
        salario = float(empleado.get("salario_base", 0))
        return salario * 0.10
