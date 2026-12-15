# exception handling

while True:
    try:
        age = int(input ("enter your age: "))
        # if age==0:
        #  10/age
        break
    # except ValueError:
        # print("may be you type a no in string format 'try again'") 
        # break  
    # except Exception as e:
        # print("unexpected error",e)
if age>18:

    print("you play the game")
else: 
    print("you can't play the game")