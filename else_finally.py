# else_finally
# else mehod help to define the body of try in another specific place .
# finally we understand in comming chapters deeply.
while True:
 try:
    i=int(input("enter an integer : "))
 except ValueError:
    print("may be you type a string not a no 'please try again'")
 except:
    print("unexpected error")
 else: # else is execute if the try condition is true and you want to write the code that execute after try 
    print(f"user entered {i} no")                                                    # condition.
    break                                                
 finally:
    print("it is formal wheather the upper condition is true or not it execute.")
