import numpy as np

a = np.array([1,2,3,4])
b = np.array([5,6,7,8])

print("Addition:",a+b)
print("Difference:",a-b)
print("Product:",a*b)

c = a.reshape(2,2)
print("Reshapes Array:")
print(c)

print(np.zeros((2, 3)))
print(np.ones((3, 2)))
print(np.arange(0, 10))
print(np.linspace(0,1,5))
