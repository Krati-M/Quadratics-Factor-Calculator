a = int(input("Enter A: "))
b = int(input("Enter B: "))
c = int(input("Enter C: "))

product = int(a)*int(c)
sum = int(b)
factor = 0
factor2 = 0
b1f1 = 0
b1f2 = 0
b2f1 = 0
b2f2 = 0

'''
Product = Positive
  Sum = Positive
  Sum = Negative
  
Product = Negtive
  Sum = Positive
  Sum = Negative
'''

if product > 0:
  if sum > 0:
    for i in range(1,product):
      if product%i == 0 and product/i + i == sum:
        factor = int(product/i)
        factor2 = i
        print(str(a) + "x^2 + " + str(factor) + "x + " + str(factor2) + "x + " + str(c))
        break
    if factor == 0 and factor2 == 0:
      print("No Solution")
        
    if a > factor:
      for i in range(1,a):
        if a%i == 0 and factor%i == 0:
          b1f1 = i
          b2f1 = int(a/i)
          b2f2 = int(factor/i)
    elif a < factor:
      for i in range(1,factor):
        if a%i == 0 and factor%i == 0:
          b1f1 = i
          b2f1 = int(a/i)
          b2f2 = int(factor/i)
    else:
      b1f1 = factor
      b2f1 = 1
print("(" + str(b1f1) + "x, " + str(b1f2) + ")(" + str(b2f1) + "x, " + str(b2f2) + ")")
