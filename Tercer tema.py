import numpy as np
# --- DATOS DE ENTRADA (3 Sistemas) ---
A1 = np.array([[4,1,2],[1,3,1],[1,2,5]],dtype=float); b1 = np.array([16,10,12],dtype=float)
A2 = np.array([[10,2,1],[1,5,1],[2,3,10]],dtype=float); b2 = np.array([7,-8,6],dtype=float)
A3 = np.array([[5,-1,2],[3,8,-2],[1,1,4]],dtype=float); b3 = np.array([12,-25,6],dtype=float)

def g_elim(A_in, b_in, e):
    A, b = A_in.copy(), b_in.copy(); n = len(b)
    for i in range(n):
        for j in range(i+1, n):
            m = A[j,i]/A[i,i]
            A[j,i:] -= m*A[i,i:]; b[j] -= m*b[i]
    x = np.zeros(n)
    for i in range(n-1,-1,-1):
        x[i] = (b[i]-np.dot(A[i,i+1:],x[i+1:]))/A[i,i]
    print(f"GAUSS ELIM Ej{e} | b:{b_in} | Sol: {x}")

def g_jor(A_in, b_in, e):
    n = len(b_in); Ab = np.hstack([A_in, b_in.reshape(-1,1)])
    for i in range(n):
        Ab[i] /= Ab[i,i]
        for j in range(n):
            if i != j: Ab[j] -= Ab[j,i]*Ab[i]
    print(f"GAUSS-JORDAN Ej{e} | b:{b_in} | Sol: {Ab[:,-1]}")

def jacobi(A, b, e, t=1e-4):
    n = len(b); x = np.zeros(n); d = np.diag(A); R = A - np.diag(d)
    for _ in range(50):
        xn = (b - np.dot(R,x))/d
        if np.linalg.norm(xn-x) < t: break
        x = xn
    print(f"JACOBI Ej{e} | b:{b} | Sol: {x}")

def g_sei(A, b, e, t=1e-4):
    n = len(b); x = np.zeros(n)
    for _ in range(50):
        xn = x.copy()
        for i in range(n):
            xn[i] = (b[i] - np.dot(A[i,:i],xn[:i]) - np.dot(A[i,i+1:],x[i+1:]))/A[i,i]
        if np.linalg.norm(xn-x) < t: break
        x = xn
    print(f"GAUSS-SEIDEL Ej{e} | b:{b} | Sol: {x}")

print("--- TEMA 3: SISTEMAS DE ECUACIONES ---")
g_elim(A1,b1,1); g_elim(A2,b2,2); g_elim(A3,b3,3)
g_jor(A1,b1,1); g_jor(A2,b2,2); g_jor(A3,b3,3)
jacobi(A1,b1,1); jacobi(A2,b2,2); jacobi(A3,b3,3)
g_sei(A1,b1,1); g_sei(A2,b2,2); g_sei(A3,b3,3)