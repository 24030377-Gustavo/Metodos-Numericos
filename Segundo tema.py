import math
def f1(x): return x**2-2
def df1(x): return 2*x
def f2(x): return x**3+4*x**2-10
def df2(x): return 3*x**2+8*x
def f3(x): return math.cos(x)-x
def df3(x): return -math.sin(x)-1
def bis(f,a,b,t,e):
    for i in range(50):
        m=(a+b)/2
        if f(a)*f(m)<0: b=m
        else: a=m
        if abs(b-a)<t: break
    print(f"BISECCIÓN Ej{e} | Int: [{a},{b}] | Raíz: {m:.6f}")
def fpos(f,a,b,t,e):
    for i in range(50):
        m=b-(f(b)*(a-b))/(f(a)-f(b))
        if abs(f(m))<t: break
        if f(a)*f(m)<0: b=m
        else: a=m
    print(f"FALSA POSICIÓN Ej{e} | Int: [{a},{b}] | Raíz: {m:.6f}")
def newt(f,df,x0,t,e):
    for i in range(50):
        x1=x0-f(x0)/df(x0)
        if abs(x1-x0)<t: break
        x0=x1
    print(f"NEWTON Ej{e} | x0: {x0:.2f} | Raíz: {x1:.6f}")
def sec(f,x0,x1,t,e):
    for i in range(50):
        if f(x1)-f(x0)==0: break
        x2=x1-(f(x1)*(x1-x0))/(f(x1)-f(x0))
        if abs(x2-x1)<t: break
        x0,x1=x1,x2
    print(f"SECANTE Ej{e} | x0: {x0:.1f}, x1: {x1:.1f} | Raíz: {x2:.6f}")
print("--- TEMA 2: RESULTADOS CON DATOS DE ENTRADA ---")
bis(f1,1,2,1e-4,1); bis(f2,1,2,1e-4,2); bis(f3,0,1,1e-4,3)
fpos(f1,1,2,1e-4,1); fpos(f2,1,2,1e-4,2); fpos(f3,0,1,1e-4,3)
newt(f1,df1,1.5,1e-4,1); newt(f2,df2,1.5,1e-4,2); newt(f3,df3,0.5,1e-4,3)
sec(f1,1,2,1e-4,1); sec(f2,1,2,1e-4,2); sec(f3,0,1,1e-4,3)