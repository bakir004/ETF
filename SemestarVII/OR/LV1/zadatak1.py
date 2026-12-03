import copy

L1 = [0, 1, 2, 3, 4]
L2 = L1
L2[0] = 10
print("L1 =", L1)
print("L2 =", L2)
print("L1 is L2:", L1 is L2)

L1 = [0, 1, 2, 3, 4]
L2 = L1.copy()
L2[0] = 10
print("\nNakon plitke kopije:")
print("L1 =", L1)
print("L2 =", L2)

A = [[1, 2], [3, 4]]
B = copy.copy(A)
B[0][0] = 100
print("\nPlitka kopija ugniježđene liste:")
print("A =", A)
print("B =", B)

A = [[1, 2], [3, 4]]
B = copy.deepcopy(A)
B[0][0] = 100
print("\nDuboka kopija ugniježđene liste:")
print("A =", A)
print("B =", B)
print("A[0] is B[0]:", A[0] is B[0])
