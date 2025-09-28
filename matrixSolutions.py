## Code by Jay Mali ch24b067
import numpy as np

def crout_lu_decomposition(A,B):
   
    n = A.shape[0]
    L = np.zeros((n, n))
    U = np.identity(n)  
    Y = np.arange(5,dtype=np.float64)
    X = np.arange(5,dtype=np.float64)

    for j in range(n):
        for i in range(j, n):
            sum = np.dot(L[i, :j], U[:j, j])
            L[i, j] = A[i, j] - sum

        for i in range(j + 1, n):
            sum = np.dot(L[j, :j], U[:j, i])
            U[j, i] = (A[j, i] - sum) / L[j, j]
    
    for i in range(n):
     subs=0
     for k in range(i):
       subs += L[i][k]*Y[k]

     Y[i]=(B[i]-subs)/L[i][i]
    
    for i in range(n):
     subs=0
     for k in range(i):
       subs += U[n-i-1][n-k-1]*X[n-k-1]
     X[n-1-i]=Y[n-1-i]-subs

    return L, U , Y, X

def gauss_elimination(A,B):
   
   n = A.shape[0]
   for i in range(n):
     for j in range(n):
       max = A[j][np.argmax(np.abs(A[j]))]
       A[j]=A[j]/max
       B[j]=B[j]/max
   
     print("\nAfter Scaling A: ")
     print(A) 
     print("\nAfter Scaling B: ")
     print(B)
     for k in range(i+1,n):
       x=A[k][i]/A[i][i]
       A[k]=A[k]-x*A[i]
       B[k]=B[k]-x*B[i]
     print("\nAfter Row pivoting A:")
     print(A)
     print("\nB: ")
     print(B)

   X = np.arange(5,dtype=np.float64)
   for i in range(n):
     subs=0
     for k in range(i):
       subs += A[n-i-1][n-k-1]*X[n-k-1]
     X[n-1-i]=B[n-1-i]-subs
   
   print("\nFinal Solutions by back substition X:\n")
   print(X)
   
    




