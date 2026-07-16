salario_base = float(input("Ingrese el salario base: "))

aporte_salud = salario_base * 0.04
aporte_pension = salario_base * 0.04
descuento = aporte_salud + aporte_pension
salari_neto = salario_base - descuento

print("El aporte a salud es:", aporte_salud)
print("El aporte a pension es:", aporte_pension)
print("El descuento es de:", descuento)
print("salario neto a pagar es:", salari_neto)
