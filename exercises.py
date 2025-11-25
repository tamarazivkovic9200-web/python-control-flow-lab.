# Exercise 1:

def check_letter ():
    letter = input ("Enter a letter (a-z): ").lower()

    if len(letter) != 1 or not letter.isalpha():
        print("Invalid, Please enter a single letter. ")
        return
    vowels = "aeiou"

    if letter in vowels:
        print(f"The letter {letter} is a vowel.")
    else:
        print (f"The letter {letter} is a consonant.")

check_letter()

# Ex 2

# Exercise 2: 

def check_voting_eligibility():
    try:
        age = int(input("Please enter your age: "))
    except ValueError:
        print("Invalid entry! Please enter a number.")
        return

    if age < 0:
        print("Age cannot be negative!")
        return

    voting_age = 18 

    if age >= voting_age:
        print(f"You are {age} years old. You are eligible to vote!")
    else:
        print(f"You are {age} years old. You are NOT eligible to vote yet.")


check_voting_eligibility()

# Exercise 3

def calculate_dog_years():
    try:
        age = int(input("Input a dog's age:"))
    except ValueError:
        print("Invalid, please enter a number.")
        return

    if age < 0:
        print("Age cannot be negative")
        return

     if age <= 2:
        dog_years = age * 10
    else:
        dog_years = (2 * 10) + (age - 2) * 7

    print(f"The dog's age in dog years is {dog_years}.")


calculate_dog_years()

# Exercise 4

def weather_advice():
    cold = input("Is it cold? (yes/no): ").lower()
    rain = input("Is it raining? (yes/no): ").lower()

    is_cold = (cold == "yes")
    is_raining = (rain == "yes")

    if is_cold and is_raining:
        print("Wear a waterproof coat.")
    elif is_cold and not is_raining:
        print("Wear a warm coat.")
    elif not is_cold and is_raining:
        print("Carry an umbrella.")
    else:
        print("Wear light clothing.")

weather_advice()

# Exercise 5

def determine_season():
    month = input("Enter the month of the year (Jan - Dec): ").capitalize()
    day_input = input("Enter the day of the month: ")

    # Validate day
    try:
        day = int(day_input)
        if day < 1 or day > 31:
            print("Invalid day!")
            return
    except ValueError:
        print("Invalid day! Must be a number.")
        return

   
    valid_months = ("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec")

    if month not in valid_months:
        print("Invalid month!")
        return

    
    season = ""

    if (month == "Dec" and day >= 21) or month in ("Jan", "Feb") or (month == "Mar" and day <= 19):
        season = "Winter"
    elif (month == "Mar" and day >= 20) or month in ("Apr", "May") or (month == "Jun" and day <= 20):
        season = "Spring"
    elif (month == "Jun" and day >= 21) or month in ("Jul", "Aug") or (month == "Sep" and day <= 21):
        season = "Summer"
    elif (month == "Sep" and day >= 22) or month in ("Oct", "Nov") or (month == "Dec" and day <= 20):
        season = "Fall"
    else:
        season = "Unknown"

    print(f"{month} {day} is in {season}.")


determine_season()

# Exercise 6:

def guess_number():
    target = 42 
    
    print("Guess the number (1 to 100). You have 5 attempts.")

    for attempt in range(1, 6): 
        try:
            guess = int(input(f"Attempt {attempt}: Enter your guess: "))
        except ValueError:
            print("Invalid input! Please enter a number.")
            continue

        if guess == target:
            print("Congratulations, you guessed correctly!")
            return
        
       
        if guess < target:
            print("Your guess is too low.")
        elif guess > target:
            print("Your guess is too high.")

         
        if attempt == 5:
            print("Last chance!")

   
    print("Sorry, you failed to guess the number in five attempts.")


   guess_number()