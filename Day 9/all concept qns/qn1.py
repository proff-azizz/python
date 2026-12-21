# Q1. Count Even Numbers
# # Write a function that takes a list as a parameter and returns the total number of even numbers in that list.
arr=[1,2,3,4,5,6]
def count_even(numbers):
        count=0
        for element in numbers:
            if element%2==0:
                  count+=1
        return count
print(count_even(arr))