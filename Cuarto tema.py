import math

def trunc4(x):
    """Trunca a 4 cifras decimales sin redondear, según el problemario."""
    return int(x * 10000) / 10000

# --- MÉTODO 1: SIMPSON 1/3 ---
def simpson_13(f, a, b, n):
    if n % 2 != 0: return "n debe ser par"
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += (4 if i % 2 != 0 else 2) * f(a + i * h)
    return trunc4((h / 3) * s)

# --- MÉTODO 2: SIMPSON 3/8 ---
def simpson_38(f, a, b, n):
    if n % 3 != 0: return "n debe ser múltiplo de 3"
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        coef = 3 if (i % 3 != 0) else 2
        s += coef * f(a + i * h)
    return trunc4((3 * h / 8) * s)

# --- MÉTODO 3: REGLA DEL TRAPECIO ---
def trapecio(f, a, b, n):
    h = (b - a) / n
    s = f(a) + f(b)
    for i in range(1, n):
        s += 2 * f(a + i * h)
    return trunc4((h / 2) * s)

# --- EJECUCIÓN DE LOS 9 EJERCICIOS DEL PROBLEMARIO ---
print("--- TEMA 4: INTEGRACIÓN NUMÉRICA ---")

# Simpson 1/3
print(f"Simpson 1/3 Ej 1.1 (x^2): {simpson_13(lambda x: x**2, 0, 4, 4)}")
print(f"Simpson 1/3 Ej 1.2 (e^x): {simpson_13(math.exp, 0, 2, 4)}")
print(f"Simpson 1/3 Ej 1.3 (sen x): {simpson_13(math.sin, 0, math.pi, 6)}")

# Simpson 3/8
print(f"\nSimpson 3/8 Ej 2.1 (x^3): {simpson_38(lambda x: x**3, 0, 3, 3)}")
print(f"Simpson 3/8 Ej 2.2 (ln x): {simpson_38(math.log, 1, 4, 3)}")
print(f"Simpson 3/8 Ej 2.3 (cos x): {simpson_38(math.cos, 0, 3*math.pi, 6)}")

# Trapecio
print(f"\nTrapecio Ej 3.1 (x^2): {trapecio(lambda x: x**2, 0, 4, 4)}")
print(f"Trapecio Ej 3.2 (1/x): {trapecio(lambda x: 1/x if x!=0 else 0, 1, 3, 4)}")
print(f"Trapecio Ej 3.3 (e^x): {trapecio(math.exp, 0, 2, 6)}")