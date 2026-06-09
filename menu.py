# Menú simple y bonito con while True

while True:
    print("\n" + "=" * 40)
    print("        🌟 MENÚ PRINCIPAL 🌟")
    print("=" * 40)
    print("  1️⃣  Saludar")
    print("  2️⃣  Mostrar fecha")
    print("  3️⃣  Calculadora simple")
    print("  0️⃣  Salir")
    print("=" * 40)

    opcion = input("👉 Selecciona una opción: ")

    if opcion == "1":
        print("\n👋 ¡Hola! Bienvenido al programa.")

    elif opcion == "2":
        from datetime import datetime
        print(f"\n📅 Fecha y hora actual: {datetime.now()}")

    elif opcion == "3":
        a = float(input("Primer número: "))
        b = float(input("Segundo número: "))
        print(f"➕ Resultado: {a + b}")

    elif opcion == "0":
        print("\n🚪 Saliendo del programa...")
        break

    else:
        print("\n❌ Opción no válida. Intenta nuevamente.")

    input("\n⏸️ Presiona Enter para continuar...")