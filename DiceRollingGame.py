###
# Dice Rolling Game 
# Write a program that simulates rolling a pair of dice. Each time the program runs, it
# should randomly generate two numbers between 1 and 6 (inclusive), representing
# the result of each die. The program should then display the results and ask if the
# user would like to roll again
###
import random

def dice_number(min_value, max_value, number_of_dice):
    if number_of_dice=="1":
        result=random.randint(1,6)
        return(result)
    elif number_of_dice=="2":
        result1=random.randint(1,6)
        result2=random.randint(1,6)
        return(result1, result2)
    else:
        print(number_of_dice, "is not a valid response.")
    
tentative_counter=0

while True:
    user_choice=input("Roll the dice? (Y/N)")
    choice_lower= user_choice.lower()
    if choice_lower=="y":
        number_of_dice=input("Would you like to roll 1 or 2 dices?")
        if number_of_dice=="1" or number_of_dice=="2":
            tentative_counter+=1
        else:
            print(number_of_dice, "is not a valid response.")
            continue
        print("Tentative number:", tentative_counter)
        dice_result=dice_number(1,6, number_of_dice)
        print(dice_result) 
    elif choice_lower=="n":
        print("Thank you for playing!")
        break
    else:
        print(choice_lower, "is not a valid response.")
   




