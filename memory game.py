import os
import csv
import random
import string
import time
import msvcrt
import datetime


File = "highscores.csv"

def save_score(points_given, player_name, current_score):
    scores = []
    if os.path.exists(File):
        with open(File, "r", newline="") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) != 3:
                    continue

                place = row[0]
                try:
                   score = int(row[1])
                except ValueError:
                   continue
                name = row[2]

                scores.append([score, name])
            scores.append([round(points_given), player_name])
            sorted_list = sorted(scores, key=lambda x: x[0], reverse=True)
            keep_10 = sorted_list[:10]
            if player_name in keep_10:
                print(f"Congratulations, your score of {current_score} ranked in the top ten")
            with open(File, "w", newline="") as file:
                writer = csv.writer(file)
                place = 1
                for score, name in keep_10:
                    writer.writerow([place,score,name])
                    place += 1
            return reader, keep_10


def display_score():
    file_exists = os.path.exists(File)

    if os.path.exists(File):
        with open(File, "r") as file:
            reader = csv.reader(file)
            print("#" * 30)
            print("# Place  |  Score   |  Name  #")
            for row in reader:
                place, score, name = row
                print(f"# {place.ljust(5)} | {score.ljust(5)} | {name.ljust(10)} #")
                time.sleep(.25)
            time.sleep(4)
            if os.name == 'nt':
                os.system('cls')
            else:
                os.system('clear')
    else:
        print("doesnt exist")

def process_game(length, current_score):
    start = ""
    minimum_rounds = 0
    done = 0
    from datetime import datetime
    while start not in ("P", "q") and minimum_rounds == 0:
        start = input("press p to play or q to quit: ").lower().strip()
        if start == "q":
            print("Have a nice day")
            return 0, 1
        elif start == "p":
            if os.name == 'nt':
                os.system('cls')
            else:
                os.system('clear')
            minimum_rounds += 1
            
            display_score()

            random_string = random.choices(string.ascii_letters, k = length)
            guess = (''.join(random_string).upper())

            print(guess)

            
            
            time.sleep(5)

            if os.name == 'nt':
                os.system('cls')
            else:
                os.system('clear')
            while msvcrt.kbhit(): 
                msvcrt.getch()
        elif start != "p" or "q":
            print("what you entered was not one of the options")
        
    
    time1 = datetime.now()
    user_guess = input("enter what you think you saw: ")
    time2 = datetime.now()

    time_difference = time2 - time1
    total_seconds = time_difference.total_seconds()

    cleaned_guess = user_guess.strip().upper()

    if cleaned_guess == guess:
        if total_seconds > 10:
            points_given = 0
        else:
            points_given = 10 - total_seconds
        print(f"you got it right and scored {points_given:.0f} points since it took you {total_seconds} seconds.")
        input("Press Enter to advance to the next round. ")
    
    if cleaned_guess != guess:
        print(f"sorry, that is incorrect. The answer was {guess}")
        print(" ")
        time.sleep(1.5)
        if os.name == 'nt':
            os.system('cls')
        else:
            os.system('clear')
        done = 1
        points_given = 0

    return points_given, done

def main():
    keep_10 = []
    guess = ""
    current_score = 0
    length = 5
    player_name = input("please enter your name first: ")
    while True:
        points_given, done = process_game(length, current_score)
        current_score += points_given
        length += 1                

        if done == 1:
            save_score(current_score, player_name, current_score)
            break
    return length, player_name, current_score


if __name__ == "__main__":
    main()