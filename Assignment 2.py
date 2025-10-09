#Task 1: Check if a Number is Even or Odd

a=int(input('Enter a number:'))
if a%2==0:
    print(a,'An Even number')
else:
    print(a,'An Odd number ')


#Task 2: Sum of Integers from 1 to 50 Using a Loop

# Initialize sum variable
total_sum = 0

# Use a for loop to iterate from 1 to 50
for number in range(1, 51):
    total_sum += number

# Display the final sum
print("The sum of numbers from 1 to 50 is:", total_sum)
