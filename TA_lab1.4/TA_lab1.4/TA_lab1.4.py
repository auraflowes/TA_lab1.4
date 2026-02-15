#Завдання 1
print("Завдання 1")
num1 = int(input("Введіть перше число: "))
num2 = int(input("Введіть друге число: "))
if num1 < num2:
    my_list = (range(num1, num2 + 1))
else:
    my_list = (range(num2, num1 + 1))

print(my_list)

total_sum =0
for i in my_list:
    if i % 2 != 0:
        total_sum += i
print("Сума непарних чисел: ", total_sum)

#Завдання 2
print("Завдання 2")
words = input("Введіть рядок слів, розділених пробілом: ")
#text = words.split()
count_big = sum(1 for char in words if char.isupper())
count_small = sum(1 for char in words if char.islower())
print("Кількість великих літер: ", count_big)
print("Кількість малих літер: ", count_small)

#Завдання 3
print("Завдання 3")
num = int(input("Введіть число: "))
if num % 3 == 0 and num % 5 == 0:
    print("Так")
else:
    print("Ні")

#Зaвдання 4
print("Завдання 4")
N = int(input("Введіть число N: "))
for i in range(1, N + 1):
    if pow(2, i) < N:
        print(pow(2, i))
    else:
        break

# Завдання 5
print("Завдання 5")
numbers = []
nums5 = int(input("Введіть число (0 для завершення): "))
while nums5 != 0:
    numbers.append(nums5)
    nums5 = int(input("Введіть число (0 для завершення): "))

if numbers:
    average = sum(numbers) / len(numbers)
    print("Середнє: ", average)
    
    product = 1  
    found = False
    
    for num in numbers:
        if num > average:
            product *= num  
            found = True
            
    if found:
        print("Добуток чисел, більших за середнє: ", product)
    else:
        print("Чисел, більших за середнє, не знайдено.")
else:
    print("Немає введених чисел.")
