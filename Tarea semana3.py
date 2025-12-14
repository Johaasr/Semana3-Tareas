# Función  para la entrada de datos diarios (temperaturas) y el cálculo del promedio semanal.
temperaturas= []
# Entrada de datos (7 días)
for dia in range(1, 8):
    temp = float(input(f"Ingrese la temperatura del día {dia}: "))
    temperaturas.append(temp)

# Cálculo del promedio semanal
promedio = sum(temperaturas) / len(temperaturas)

print("\nTemperaturas ingresadas:", temperaturas)
print("El promedio semanal de temperatura es:", promedio)

