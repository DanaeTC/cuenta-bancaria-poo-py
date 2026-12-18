# Actividad Práctica: Programación Orientada a Objetos en Python

Programa básico en Python desarrollado en Visual Studio Code que modela una **Cuenta Bancaria** aplicando clase, atributos, métodos y creación de objetos.

**Unversidad Estatal Amazónica**   
**Lenguaje:** Python   
**Entorno de desarrollo:** Visual Studio Code

## Archivo incluido
- `cuenta_bancaria.py`: contiene la clase `CuentaBancaria` y la prueba con dos objetos diferentes.

## Clase `CuentaBancaria`

### Atributos
- `titular`: nombre del propietario de la cuenta.
- `numero_cuenta`: número identificador de la cuenta.
- `tipo_cuenta`: tipo de cuenta (Ahorros o Corriente).
- `saldo`: monto disponible en la cuenta.

### Métodos
- `depositar(monto)`: suma dinero al saldo si el monto es mayor a cero.
- `retirar(monto)`: resta dinero del saldo si el monto es válido y hay fondos suficientes.
- `mostrar_informacion()`: muestra el titular, número, tipo de cuenta y saldo actual.

### Objetos creados
- `cuenta_1`: cuenta de ahorros de Sara Machado con saldo inicial de $750.00.
- `cuenta_2`: cuenta corriente de Eduard Casas con saldo inicial de $300.00.

## Ejecución
```bash
py cuenta_bancaria.py