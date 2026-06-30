# Problem 1: Hello World!
def hello_world():
    print("Hello, world!")

hello_world()

# Problem 2: Today's Mood
def todays_mood():
    mood = ":sunglasses:"
    print("Today's mood: " + mood)

todays_mood()

# Problem 3: Lunch Menu
def print_menu(menu):
    print("Lunch today is: " + menu)

# Problem 4: Sum of Two Integers
def sum(a, b):
    return a + b
print(sum(sum(1, 2), sum(3, 4)))

# Problem 5: Product of Two Integers
def product(a, b):
    return a * b
print(product(2, 3))

# Problem 6: Classify Age
def classify_age(age):
    if age < 18:
        return "Child"
    else:
        return "Adult"
    
classify_age(18)
classify_age(7)
classify_age(50)

# Problem 7: What time is it?
def what_time_is_it(hour):
    if hour == 2:
        return "taco time :taco:"
    elif hour == 12:
        return "peanut butter jelly time :sandwich:"
    else:
        return "nap time :sleeping:"
    
what_time_is_it(2)
what_time_is_it(7)
what_time_is_it(12)

# Problem 8: Blackjack
def blackjack(score):
    if score == 21:
        return "Blackjack!"
    elif score > 21:
        return "Bust!"
    elif score >= 17 and score < 21:
        return "Nice hand!"
    else:
        return "Hit me!"
    
blackjack(21)
blackjack(24)
blackjack(19)
blackjack(10)

# Problem 9: First Item
def get_first(lst):
    if len(lst) > 0:
        return lst[0]
    else:
        return None

get_first([1, 2, 3])

# Problem 10: Last Item
def get_last(lst):
    if len(lst) > 0:
        return lst[-1]
    else:
        return None
    
get_last([1, 2, 3])

# Problem 11: Counter
def counter(stop):
    for i in range(stop + 1):
        print(i)

counter(5)

# Problem 12: Sum of 1 to 10
def sum_ten():
    total = 0
    for i in range(1, 11):
        total += i
    return total

print(sum_ten())

# Problem 13: Total Sum
def sum_positive_range(stop):
    return sum(range(1, stop + 1))

print(sum_positive_range(5))

# Problem 14: Total Sum in Range
def sum_range(start, stop):
    return sum(range(start, stop + 1))

print(sum_range(3, 7))

# Problem 15: Negative Numbers
def print_negatives(lst):
    for num in lst:
        if num < 0:
            print(num)
        else:
            return None

print_negatives([1, -2, 3, -4, 5])

# Problem 1: Hello User!
def greet_user(name):
    print("Hello " + name)

greet_user("Michael")

# Problem 2: Calculate Difference
def difference(a, b):
    return a - b

print(difference(8, 3))

# Problem 3: List Concatenation
def concatenate_list(nums):
    return nums + nums

print(concatenate_list([1, 2, 3, 4]))

# Problem 4: Sleep Assessment
def sleep_assessment(hours):
    if hours < 8:
        print("Oof, go back to bed!")
    elif hours >= 8 and hours <= 10:
        print("You got a good night's rest!")
    else:
        print("You're a sleep prodigy!")

sleep_assessment(10)
sleep_assessment(4)
sleep_assessment(12)
sleep_assessment(9)

# Problem 5: Calculate Tip
def calculate_tip(bill, service_quality):
    if service_quality == "poor":
        return bill * 1.1
    elif service_quality == "average":
        return bill * 1.15
    elif service_quality == "excellent":
        return bill * 1.2
    else:
        return None

tip1 = calculate_tip(44.53, "average")
tip2 = calculate_tip(44.53, "poor")
tip3 = calculate_tip(44.53, "excellent")
print(tip1)
print(tip2)
print(tip3)

# Problem 6: Rock, Paper, Scissors
def rock_paper_scissors(player1, player2):
    if player1 == player2:
        print("It's a tie!")
    elif (player1 == "rock" and player2 == "scissors") or (player1 == "scissors" and player2 == "paper") or (player1 == "paper" and player2 == "rock"):
        print("Player 1 wins!")
    else:
        print("Player 2 wins!")

rock_paper_scissors("rock", "rock")
rock_paper_scissors("scissors", "rock")
rock_paper_scissors("scissors", "paper")
rock_paper_scissors("rock", "paper")
rock_paper_scissors("paper", "rock")

# Problem 7: Unscramble and Divide
def halve_lst(lst):
    result = []
    for number in lst:
        halved = number/2

# Problem 8: Above the Threshold


# Problem 9: Countdown


# Problem 10: Calculate Power


# Problem 11: Length of List


# Problem 12: Calculate Factorial


# Problem 13: Calculate the Squares


# Problem 14: Multiply List


# Problem 15: Count Evens
