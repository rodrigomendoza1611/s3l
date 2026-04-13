total_ingresos = 0 # variable global

def jornada_laboratorio():
    subtotal_sesion = 0

    def registrar_estudiante(nombre):
        global total_ingresos
        nonlocal subtotal_sesion # variable no local

        mensaje_registro = f"Se registró el ingreso de {nombre}"  # variable local
        total_ingresos += 1
        subtotal_sesion += 1

        print(mensaje_registro)
        print("Subtotal de esta sesión:", subtotal_sesion)
        print("Total general:", total_ingresos)
        print("-" * 30)

    registrar_estudiante("Ana")
    registrar_estudiante("Luis")
    registrar_estudiante("Carlos")

    print("Cierre de sesión:", subtotal_sesion)

jornada_laboratorio()
print("Total final del día:", total_ingresos)