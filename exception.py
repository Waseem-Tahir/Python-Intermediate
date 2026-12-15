# exception method
# exception handling


while True:
    try:
        age = int(input ("enter your age: "))
        
        if age==0:
        #  th/4
         age/0
        break
    except ValueError:
        print("may be you type a no in string format 'try again'")   
    except Exception as e:
        print("unexpected error")
if age>18:

    print("you play the game")
else: 
    print("you can't play the game")