from banco import Banco

def pausa():
    input("\nPresione ENTER para continuar...")

def menu():
    print("""
=== SISTEMA BANCARIO HUMANO V2 ===
1. Crear nueva cuenta
2. Consultar saldo
3. Depositar dinero
4. Retirar dinero
5. Salir
""")
    return input("Seleccione una opción: ")

def main():
    banco = Banco()

    while True:
        opcion = menu()

        if opcion == "1":
            print("
--- Creación de Cuenta ---")
            numero = input("Número de cuenta: ").strip()
            titular = input("Nombre del titular: ").strip()
            saldo = float(input("Saldo inicial: "))

            if banco.crear_cuenta(numero, titular, saldo):
                print("✓ Cuenta creada exitosamente.")
            else:
                print("✗ Ya existe una cuenta con ese número.")

            pausa()

        elif opcion == "2":
            numero = input("\nNúmero de cuenta: ")
            cuenta = banco.obtener_cuenta(numero)

            if cuenta:
                print(f"Titular: {cuenta.titular}")
                print(f"Saldo actual: ${cuenta.saldo:,.2f}")
            else:
                print("✗ Cuenta no encontrada.")

            pausa()

        elif opcion == "3":
            numero = input("\nNúmero de cuenta: ")
            cuenta = banco.obtener_cuenta(numero)

            if not cuenta:
                print("✗ Cuenta no encontrada.")
                pausa()
                continue

            monto = float(input("Monto a depositar: "))
            if cuenta.depositar(monto):
                banco.guardar()
                print("✓ Depósito realizado.")
            else:
                print("✗ Monto inválido.")

            pausa()

        elif opcion == "4":
            numero = input("\nNúmero de cuenta: ")
            cuenta = banco.obtener_cuenta(numero)

            if not cuenta:
                print("✗ Cuenta no encontrada.")
                pausa()
                continue

            monto = float(input("Monto a retirar: "))
            if cuenta.retirar(monto):
                banco.guardar()
                print("✓ Retiro exitoso.")
            else:
                print("✗ No es posible realizar el retiro.")

            pausa()

        elif opcion == "5":
            print("\nGracias por usar el Sistema Bancario Humano V2.")
            break

        else:
            print("Opción inválida.")
            pausa()

if __name__ == "__main__":
    main()
