import math

def reporte(real, aprox, subtema, n):
    e_abs = abs(real - aprox)
    e_rel = e_abs / abs(real)
    print(f"[{subtema}] Ejercicio {n}: Abs: {e_abs:.8f}, Rel: {e_rel:.8f}")


print("--- SUBTEMA: TRUNCAMIENTO ---")

reporte(math.pi, 3.141, "Truncamiento", 1)
reporte(math.sqrt(2), 1.414, "Truncamiento", 2)
reporte(math.exp(1), 2.718, "Truncamiento", 3)

print("\n--- SUBTEMA: REDONDEO ---")

reporte(math.pi, 3.1416, "Redondeo", 1)
reporte(1/7, 0.1429, "Redondeo", 2)
reporte(math.sqrt(10), 3.1623, "Redondeo", 3)


print("\n--- SUBTEMA: REDONDEO BINARIO (SISTEMAS) ---")

reporte(0.1, 0.10000000000000000555, "Binario", 1)
reporte(0.2, 0.20000000000000001110, "Binario", 2)
reporte(0.3, 0.30000000000000004441, "Binario", 3)


print("\n--- SUBTEMA: EXACTITUD ---")

reporte(100.0, 99.98, "Exactitud", 1)
reporte(5.0, 5.01, "Exactitud", 2)
reporte(0.5, 0.499, "Exactitud", 3)


print("\n--- SUBTEMA: PRECISIÓN ---")

reporte(1.234567, 1.234568, "Precisión", 1)
reporte(0.00001, 0.000011, "Precisión", 2)
reporte(10.0000, 10.0001, "Precisión", 3)