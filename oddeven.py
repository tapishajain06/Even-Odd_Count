even = 0
odd = 0
even_count = 0
odd_count = 0
for i  in range (211,678):
       if i % 2 == 0:
         print (i,end = " ")
         even = even + i
         even_count = even_count+1
       else:
            odd = odd + i
            odd_count = odd_count + 1

print("sum of even",even)
print("sum of odd",odd)
print("count 0f even",even_count)
print("count of odd",odd_count)
