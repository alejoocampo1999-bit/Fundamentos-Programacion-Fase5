
# Problema 5: Registro de horas trabajadas

recursos = [
    ["Juan", 8, 8, 8, 8, 8],
    ["Maria", 9, 9, 9, 9, 9],
    ["Carlos", 7, 8, 8, 8, 8],
    ["Ana", 8, 8, 8, 8, 7]
]

def calcular_jornada(recurso):
    nombre = recurso[0]
    total = sum(recurso[1:6])

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return nombre, total, clasificacion


print("REPORTE SEMANAL DE HORAS TRABAJADAS")
print("-----------------------------------")

for recurso in recursos:
    nombre, total, clasificacion = calcular_jornada(recurso)

    print("Recurso:", nombre)
    print("Total de horas:", total)
    print("Clasificacion:", clasificacion)
    print("-----------------------------------")
