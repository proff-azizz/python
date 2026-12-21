## When a function calls itself repeatedly
## print n to 1 backwards

def show(n):
    if(n==0):
        return 
    print(n)
    show(n-1)
show(7)        

### there is a important concept called call stack
# CALL STACK IN RECURSION
#
# A call stack is a place where Python keeps track of
# function calls that are currently running.
#
# When a function calls itself (recursion), Python adds
# a new function call to the call stack.
#
# Each function call waits for the next function call
# to finish before continuing its remaining work.
#
# When the base condition is reached, recursion stops.
#
# Python then starts removing function calls from the
# stack one by one, in reverse order (LIFO).
#
# LIFO = Last In, First Out.
#
# This process of returning from function calls is
# called STACK UNWINDING.
#
# IMPORTANT:
# 1. Function calls are added to the stack.
# 2. Base condition stops further recursive calls.
# 3. Functions return one by one.
# 4. The last function called returns first.