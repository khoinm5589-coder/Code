import numpy as np
#nhap kich thuoc ma tran 
m = int(input("Nhap so hang (m)"))
n = int(input("Nhap so cot (n)"))

#Khoi tao ma tran rong 
A = np.zeros((m, n))
#nhap tung phan tu
for i in range(m):
    for j in range(n):
        A[i, j] = float(input(f"Nhap phan tu A[{i+1}][{j+1}]: "))
print("Ma tran A ")
print(A)
