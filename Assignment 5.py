#Task 1: Create a Dictionary of Student Marks
import numbers

print('Task 1: Create a Dictionary of Student Marks\n')

Dictionary={'Saravana':79,'Raja':69,'Ravi':89,'Rama':58,'Sathish':98}
user_input = input('Enter the Student\'s name:')
if user_input in Dictionary:
    print(f"{user_input}'s marks:{Dictionary.get(user_input)}")
else:
    print(user_input,'not found\n')


#Task 2: Demonstrate List Slicing

print('\nTask 2: Demonstrate List Slicing\n')

original_list=[1,2,3,4,5,6,7,8,9,10]
#       .......0,1,2,3,4,5,6,7,8,9======Index values
print('original_list',original_list)
Extracted =(original_list[:5])
print('Extracted first five elements:',Extracted)
Extracted.reverse()
print('Reversed extracted element:',Extracted)


