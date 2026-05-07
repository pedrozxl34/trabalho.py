cigarros = int(input("Cigarros por dia: "))
anos = int(input("Anos fumando: "))

total_cigarros = cigarros * 365 * anos
minutos = total_cigarros * 10
dias = minutos / (60 * 24)

print(f"Dias de vida perdidos: {dias:.2f}")