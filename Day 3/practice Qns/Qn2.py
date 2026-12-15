# Wap to check if a list contains a palindrome of elements (Hint:Use copy() method)
list1=[1,2,3]
list2=[3,2,1]
copy_list1=list1.copy()
copy_list1.reverse()
if(copy_list1==list2):
    print("IT is Palindrome")
else:
    print("It is not palindrome")    