# Title

Title = ("""
'########:'########::'######::'########:
... ##..:: ##.....::'##... ##:... ##..::
::: ##:::: ##::::::: ##:::..::::: ##::::
::: ##:::: ######:::. ######::::: ##::::
::: ##:::: ##...:::::..... ##:::: ##::::
::: ##:::: ##:::::::'##::: ##:::: ##::::
::: ##:::: ########:. ######::::: ##::::
:::..:::::........:::......::::::..:::::
""")

Laugh_Emoji = """
                                                                     
                                                                     
                                                                     
                                                                     
                                                                     
                         ++==============+=+                         
                     +===------::::::------===++                     
                  +==---:..................:---===+                  
                ===--:.........................:--==+                
              ==---:.............................:--==+              
            +==--:.................................:--==             
           +=---:...................................:--==+           
          +=--::.....................................:---=*          
         +=--::::::::::::::::::::::::::::::::::::::::::---=+         
         =---:::::-####=:::::::::::::::::::::*###*::::::--=+         
        +=--::::=#**-:::::::::::::::::::::::::::+*#*-::::--=#        
       #==--::-***-:::::::::::::::::::::::::::::::=*#+:::--=+        
       *=--:::+#-:=*##*****##+-:::::::-*##****###+-:+#=::--==        
       *=--::::::*#**#+====+**#-:::::+#*++====***##-:::::--==        
       *=---::-=*+: -*::::::::::::::::::::::::-*: -+*-:::--=+        
        +=--=*+=....+*=-::::::::::::::::::::-=**-....+**---=*        
        %=*++-.....:+++*#%################%##*+*=......=+*++%        
        %*+--......-+=:::..................::::++......:-=+#         
        %+=:::....:=*#*+=:....        .....-+*##+=:....::-=*%        
        %*=::::::--+******################*******=-::::::-=*         
         #+=-:::-=++-+*+++++++++++++++++++++++*--*+=-::--=*#         
          @#*+++*+-::::=+++++++++++++++++++++-::::=**++**%@          
              @*=--:::::.:=+++++====++++++:.::::::--=%@              
                %*=---:::::::...:::::...:::::::--=+%@                
                  @%*=---::::::::::::::::::---==*%                   
                     @%#+==---------------==*#%                      
                          @@%#*++++++**#@@@                          
"""


import time
import os
import sys

while True:
    print(Title)

    print("""\nThis test is going to contakm Math Addition, Substraction, and Multiplication. 
    Enter [1] to continue, 
    Enter [2] to exit
    """)

    StartingInput = int(input("Enter here: "))

    if StartingInput == 1:
        time.sleep(0.5)
        print("\nFirst Question")
        time.sleep(1)
        os.system('cls' if os.name == 'nt' else 'clear')
        break
    elif StartingInput == 2:
        print("Loser")
        print("\n" + Laugh_Emoji)
        sys.exit(0)
        
    else:
        time.sleep(0.5)
        print("Error: Answer unkown Please try again")
        time.sleep(2)
        os.system('cls' if os.name == 'nt' else 'clear')
time.sleep(0.2)

score = 0

#1st Question
print(Title)
print("1) 5 + 3 = ???")

answer = int(input("Enter here: "))

if answer == 8:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 2nd Question
print(Title)
print("2) 8 + 7 = ???")

answer = int(input("Enter here: "))

if answer == 15:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 3rd Question
print(Title)
print("3) 12 + 6 = ???")

answer = int(input("Enter here: "))

if answer == 18:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 4th Question
print(Title)
print("4) 9 + 4 = ???")

answer = int(input("Enter here: "))

if answer == 13:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 5th Question
print(Title)
print("5) 10 - 4 = ???")

answer = int(input("Enter here: "))

if answer == 6:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 6th Question
print(Title)
print("6) 13 - 5 = ???")

answer = int(input("Enter here: "))

if answer == 8:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 7th Question
print(Title)
print("7) 2 - 7 = ???")

answer = int(input("Enter here: "))

if answer == -5:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')    

# 8th Question
print(Title)
print("8) 7 x 3 = ???")

answer = int(input("Enter here: "))

if answer == 21:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 9th Question
print(Title)
print("9) 2 x 2 = ???")

answer = int(input("Enter here: "))

if answer == 4:
    score += 1
else:
    pass
    
print("Next Question...")
time.sleep(1)

os.system('cls' if os.name == 'nt' else 'clear')

# 10th Question
print(Title)
print("10) 4 x 1 = ???")

answer = int(input("Enter here: "))

if answer == 4:
    score += 1
else:
    pass
    
print("Calculating Results...")
time.sleep(1)

Grade = "N"

if score == 10:
    Grade = "A+"
    
elif score >= 9:
    Grade = "A"
    
elif score >= 8:
    Grade = "B"
    
elif score >= 7:
    Grade = "C"
    
elif score >= 6:
    Grade = "D"
    
else:
    Grade = "F"
    
os.system('cls' if os.name == 'nt' else 'clear')
print(Title)
print("\n Congratulations you completed the quiz here are you're test results")
print("Your grade: " + Grade)
print("Score: " + str(score) + "/10")

