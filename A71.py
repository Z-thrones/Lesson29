tuplex = ('tuple' , True , 26 , 8.9)
print(tuplex)
tuplex = (1 , 2 , 3 , 4)
print(tuplex)
print("Tuples can't be modified")
tuplex = tuplex + tuplex
print("The combined tuple is " , tuplex)
tuplex= tuplex + (9, )
print(tuplex)
tuple1 = (10 , 20, 40 , 50 , 20 , 80 , 50 , 67 , 60 , 50)
print(tuple1.count(50))
tuplex = (10 , 50 , 90 , 130 , 170 , 210)
_slice = tuplex[3:5]
print(_slice)
_slice = tuplex[:6]
print(_slice)