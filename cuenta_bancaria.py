class CuentaBancaria:
    """Cuenta bancaria con depósito y retiro."""

    def __init__(self, titular, numero_cuenta, tipo_cuenta, saldo_inicial=0.0):
        self.titular = titular
        self.numero_cuenta = numero_cuenta
        self.tipo_cuenta = tipo_cuenta
        self.saldo = saldo_inicial

    def depositar(self, monto):
        """Incrementa el saldo si el monto ingresado es mayor a cero."""
        if monto > 0:
            self.saldo += monto
            print(
                f"[{self.titular}] Depósito de ${monto:.2f} realizado. "
                f"Saldo actual: ${self.saldo:.2f}"
            )
        else:
            print("Error: El monto a depositar debe ser mayor a cero.")

    def retirar(self, monto):
        """Descuenta dinero del saldo si el monto es válido y hay fondos suficientes."""
        if monto <= 0:
            print("Error: El monto a retirar debe ser mayor a cero.")
        elif monto > self.saldo:
            print(
                f"[{self.titular}] Fondos insuficientes. "
                f"Saldo disponible: ${self.saldo:.2f}"
            )
        else:
            self.saldo -= monto
            print(
                f"[{self.titular}] Retiro de ${monto:.2f} realizado. "
                f"Saldo actual: ${self.saldo:.2f}"
            )

    def mostrar_informacion(self):
        """Imprime los datos y el saldo de la cuenta."""
        print(
            f"Titular: {self.titular} | Cuenta: {self.numero_cuenta} "
            f"({self.tipo_cuenta}) | Saldo: ${self.saldo:.2f}"
        )


if __name__ == "__main__":
    cuenta_1 = CuentaBancaria("Sara Machado", "12001356", "Ahorros", 750.00)
    cuenta_2 = CuentaBancaria("Eduard Casas", "22007837", "Corriente", 300.00)

    print("=== Estado inicial ===")
    cuenta_1.mostrar_informacion()
    cuenta_2.mostrar_informacion()

    print("\n=== Operaciones ===")
    cuenta_1.depositar(250.00)
    cuenta_1.retirar(60.00)
    cuenta_2.retirar(100.00)
    cuenta_2.depositar(50.00)

    print("\n=== Estado final ===")
    cuenta_1.mostrar_informacion()
    cuenta_2.mostrar_informacion()