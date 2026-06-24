l = [1 , 3 , 5 , 7 , 9]
print("The original list is " , l)
count = 0
for i in l:
    count += i
avg = count / len(l)
print("The total sum is " , count , "and the average is " , avg)
l.sort()
print(l[0])
print(l[-1])