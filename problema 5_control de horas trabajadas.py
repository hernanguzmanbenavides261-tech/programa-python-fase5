# =========================================
# FUNDAMENTOS DE PROGRAMACIÓN - FASE 5
# Problema 5
# =========================================

recursos = []

# Ingreso de datos
for i in range(4):

    print("\nRegistro del recurso", i + 1)

    nombre = input("Ingrese el nombre: ")

    lunes = int(input("Horas lunes: "))
    martes = int(input("Horas martes: "))
    miercoles = int(input("Horas miércoles: "))
    jueves = int(input("Horas jueves: "))
    viernes = int(input("Horas viernes: "))

    recursos.append([
        nombre,
        lunes,
        martes,
        miercoles,
        jueves,
        viernes
    ])


# Función
def calcular_jornada(horas):

    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# Reporte
print("\n====== REPORTE FINAL ======\n")

for recurso in recursos:

    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_jornada(horas)

    print("Nombre:", nombre)
    print("Total horas:", total)
    print("Clasificación:", clasificacion)
    print("--------------------------")