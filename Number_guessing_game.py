import random   # importing a module 
lowest_num=1
highest_num=100
answer= random.randint(lowest_num,highest_num)
guesses=0
# is_running=True
print("Python Number Guessing Game:")
print(f"Select a number between {lowest_num} to {highest_num} :")

while True:
    guess= input("Enter your guess:")
    if guess.isdigit():     # Check if the input is a valid whole number
        guess=int(guess)    # convert the string to an integer
        guesses += 1         # Increment the guess counter 
        
        if guess < lowest_num or guess > highest_num:
            print(f"{guess} is out of range try again:")
            
        elif guess < answer:
            print("too low!Try again:")
        elif guess > answer:
              print("too high ! Try again:")
        else: 
          print(f"Correct! You guessed it in {guesses} guesses")
        
    else:
        print("Invalid Guess")
        print(f"please select a number between {lowest_num} and {highest_num}:")
                           