numbers = [1,5,7,8,10,18,50]
count = 0

for num in numbers:
    if num % 2 == 0:
        count += 1

print("عدد الأعداد الزوجية:", count)

a = 8
b = -4
c = 100

largest = a

if b > largest:
    largest = b
if c > largest:
    largest = c

print("أكبر رقم:", largest)

numbers = [1,3,6,7]
total = 0

for num in numbers:
    total += num

print("مجموع القائمة:", total)

names = ["Regyt","Mirna","Syifa"]
reversed_list = []

for i in range(len(names)-1, -1, -1):
    reversed_list.append(names[i])

print(reversed_list)

numbers = [9,100,101,88,3,7]

largest = second = float('-inf')

for num in numbers:
    if num > largest:
        second = largest
        largest = num
    elif num > second and num != largest:
        second = num

print("ثاني أكبر رقم:", second)

numbers = [1,1,2,2,4,4,5,6]
unique = []

for num in numbers:
    if num not in unique:
        unique.append(num)

print(unique)

word = "katak"
is_palindrome = True

for i in range(len(word)//2):
    if word[i] != word[-i-1]:
        is_palindrome = False
        break

if is_palindrome:
    print("Palindrome")
else:
    print("Not Palindrome")

for i in range(1, 51):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)