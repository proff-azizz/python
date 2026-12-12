while True: 
    print("=== Simple Calculator ===")
    print("We Can do These ")
    print("1.Addition +    2.Subtract -   ")
    print("3.Multiply *    4.Divison  /  ")
    print("5.Modulus  %    6.floor   //   ")
    a=float(input("What's the first number: "))
    b=float(input("What's the second number: "))
    get_user=input("select a number,operator or name: ").lower()
    if(get_user=="1" or get_user=="addition" or get_user=="+"):
            results=a+b
            print(results)
    elif(get_user=="2" or get_user=="subtract" or get_user=="-"):
            results=a-b
            print(results)
    elif(get_user=="3" or get_user=="multiply" or get_user=="*"):
            results=a*b
            print(results)        
    elif(get_user=="4" or get_user=="division" or get_user=="/"):
            if(b==0):
                    print("Invalid Input 0 can't be divided by 0 ")
            else:
                    results=a/b
                    print(results)

                    
    elif(get_user=="5" or get_user=="modulus" or get_user=="%"):
            if b!=0:
                    results=a%b
                    print(results)      
            else:
                    print("Something divide by 0 is undefined")
                            
    elif(get_user=="6" or get_user=="floor" or get_user=="//"):
        if b!=0:
                    results=a//b
                    print(results)  
        else:
                print("Something divide by 0 is undefined")         
    else:
            print("Enter a valid Input")
    print("Do you want to calculate again ? ")
    get_response=input().lower()

    if get_response=="no":
        break

