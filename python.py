# Examplen1
#name = "Vartika"
#age = 21
#gpa = 3.75
#print ('name:', name , 'age:', age , 'gpa:', gpa)
 # Example 2
#x = 10
#x = 20
#a , b , c = 1 , "2" , 3
#print(a , b , c)
# Example 3
#print (4 ** 2)
#print (3 * 4)
#print (2 + 3)
#print (2 - 1)
# Example 4 
#x = 10 
#print (x == 10)
#print (x !=5 )
#print (x > 15)
#print (x <= 10)
# Example 5

# table_of = 9
# print(f"\nTable of {table_of} (1 to 12):")
# for i in range(1, 13):
#      print(f"  {table_of}  X {i:2} = {table_of * i:3}")
print("\n5x5 Multiplication Table:")
print("    ", end="")
for col in range(1, 6):
    print(f"{col:4}", end="")
print()
print("   " + "-" * 21)
for row in range(1, 6):
    print(f"{row:2} |", end="")
    for col in range(1, 6):
        print(f"{row * col:4}", end="")
    print()