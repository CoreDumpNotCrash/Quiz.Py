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

def clear_screen() -> None:
    os.system('cls' if os.name == 'nt' else 'clear')

def convert_score_to_grade(score: float | int) -> str:
    Grade = None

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

    return Grade

def ask_question(question: str, answer: float | int) -> int:
    print(Title)
    print(question)

    try:
        inputPlr = int(input("Enter here: "))
        if inputPlr == answer:
            return 1
    except ValueError:
        print("[ERROR] Please enter a valid number")
    
    return 0

def main() -> None:
    while True:
        print(Title)

        print("""\nThis test is going to contain Math Addition, Substraction, and Multiplication. 
        Enter [1] to continue, 
        Enter [2] to exit
        """)

        StartingInput = int(input("Enter here: "))

        if StartingInput == 1:
            time.sleep(0.5)
            clear_screen()
            break
        elif StartingInput == 2:
            print("Loser")
            print("\n" + Laugh_Emoji)
            sys.exit(0)
        else:
            time.sleep(0.5)
            print("[ERROR] Answer unknown. Please try again")
            time.sleep(2)
            clear_screen()
    time.sleep(0.2)

    score = 0

    # index 0: question label; index 1: the answer
    questions_and_answers = [
        ["1) 5 + 3 = ???", 8],
        ["2) 8 + 7 = ???", 15],
        ["3) 12 + 6 = ???", 18],
        ["4) 9 + 4 = ???", 13],
        ["5) 10 - 4 = ???", 6],
        ["6) 13 - 5 = ???", 8],
        ["7) 2 - 7 = ???", -5],
        ["8) 7 x 3 = ???", 21],
        ["9) 2 x 2 = ???", 4],
        ["10) 4 x 1 = ???", 4],
    ]

    # Questions Loop
    for index, question_and_answer in enumerate(questions_and_answers):
        question = question_and_answer[0]
        answer = question_and_answer[1]

        score += ask_question(question, answer)

        if not index == len(questions_and_answers) - 1:
            print("Next question.")
            time.sleep(1)
            clear_screen()


    print("Calculating Results...")
    time.sleep(1)

    Grade = convert_score_to_grade(score)

    clear_screen()

    print(Title)
    print("\n Congratulations you completed the quiz here are your test results")
    print("Your grade: " + Grade)
    print("Score: " + str(score) + "/10")

if __name__ == "__main__":
    main()
