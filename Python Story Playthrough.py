import time
class Name:
    def __init__(self,name,age,gender,personality,strength, intelligence, charm):
        self.name=name
        self.age=age
        self.gender=gender
        self.personality=personality
        self.strength = strength
        self.intelligence = intelligence
        self.charm = charm
    def intro_char(self):
        print(f'''
        Name: {self.name}
        Age: {self.age}
        Gender: {self.gender}
        Personality: {self.personality}
        Strength: {self.strength}
        Intelligence: {self.intelligence}
        Charm: {self.charm}
    ''')
import random
name=input('What is your name?')
while name.isalpha() != True:
    print("Need a name!")
    name=input('What is your name?')
age=input('What is your age?')
while age.isdigit() != True:
    print("Need a number!")
    age=input('What is your age?')
gender=input('What is your gender? (male/female)')
while gender.lower() != 'male' and gender.lower() != 'female':
    print("Sorry, I didn't understand your response.")
    gender = input('What is your gender? (male/female)')
player = Name(name, age, gender, 'Enthusiastic, animate, smart', 7, 6, 3)
witch = Name("Witch", 179, 'Female', "Mean, angry, tricky", 5, 7, 5)
# Define a list of obstacles and challenges
obstacles = ["A fallen tree blocks your path.", "You hear a growling sound in the distance.", "You slip on a wet rock and almost fall down a hill."]
# Define a function to display a question and wait for user input
def ask_question(question):
    print(question)
    return input()
# Define the main game loop
def play_game():
# Ask the player if they want to play
    response = ask_question("Do you want to play the game? (Y/N)")
    while response.upper() != 'Y' and response.upper() != 'N':
        print("Sorry, I didn't understand your response.")
        response = ask_question("Do you want to play the game? (Y/N)")
    if response.upper() == "Y":
        print('Introducing your character')
        if gender.lower()=='female':
            print(r'''
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢰⣶⢂⣲⢷⣬⡄⠠ ⣀⣐⠲⠿⢿⣷⣦⡀
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣮⣭⣴⡦⠘⣿⣿⣶⣞⣛⣋⡉⣉⡙⠛⠲⢾⣯⡻⣆ ⣀⣀
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢏⣋⣤⣤⠿⠿⢿⣿⡾⠛⣙⠋⠉⠉⠉⠉⠛⠻⠷⣦⣄⡈⠻⢿⡆ ⠘⠋⣉⣀⣀⣀⣀
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣟⠉⢉⣥⠭⠭⣿⣶⣯⣳⣼⣿⣶⣿⣯⣛⠛⠲⠦⢤⣅⣉⠛⢶⣄⢹⣀⣐⣤⢾⣿⣈⣙⣛⠋⠓⢦⡄
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⠿⢿⡿⠿⢷⡲⣸⣿⣀⣤⣴⣾⣿⣿⣿⣿⣿⣾⣿⣮⣻⣦⣤⣀⡀⠉⠻⢦⣙⢷⣿⡻⣦⡀ ⢀⡉⠻⣷⣆⡀⢈
    ⡀
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠏ ⢩⡏ ⢀⣼⢷⣹⣿⣿⣿⣿⠿⠿⠿⠿⠛⠿⣿⣿⣿⠉⢻⡝⣿⡝⠳⠦⣄⡉⠳⣌⠻⡄⣿⣀⡨⠽⣦⡈⠻⣯⣹
    ⡿⣳⣦⡀
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠇ ⢠⡞ ⣠⡾⠁⢈⣿⣿⠋⠋ ⠈⣿⡿ ⠘⠃⠘⣿⣶⡀ ⠈⢓⡯⣌⡉⠛⢶⣄⠙⠦ ⠻
    ⣽⡆⣝⣿⣦
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿ ⢀⣠⣾⠴⠞⠉⣀⣤⣿⣿⠟ ⢰⡏ ⢀⣠⣽⠻⣷⣄ ⠹⣮⠙⢶⣬⣻⢿⡀
    ⠙⣷⢹⡎⣿⡇
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠂⣈⣥⡶⠒⣻⣿⣿⣿⡿⠋ ⣀⣠⣤⣶⣶⡷⢶⣶⣦⣬⡻⣦ ⠲⡟⣿⣿⣿⡋⠛⠷⠦⢤⣶⣶⣹⣆⠈⢿⣿⣷⢿⣆
    ⠘⣇⡇⣾⣇
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋⣠⣾⢻⡿⠋⣰⣿⣿⡿⠋⠉ ⢸⣿⠟⡉ ⣀⣀ ⠈⠙⣮⣷⡄⠻⠸⣿⣿⣿⣳⡦⠤ ⠈⠻⢯⣙⠓⢨⣻⣟⣆⠙⢦
    ⡀ ⢹⣾⣟⠁
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿ ⣾⣿⣿⡜ ⣿⣿⣿⣧⣤⣤⡀ ⣠⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿ ⣸⣿⣿⣿⣿⣿⣿⣛⡺⠿⣿⣿⢿⡇⢏⣿⣦
    ⢿⢠⢼⡿⠋
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⠻⣿⡟⠿⣦⣄⠙⢿⣿⣉⠤⢭⡙ ⢋⣿⡿⠛⣿⣿⣿⣿⡿⢏⣿⠛⢤⣶⣿⠿⣿⣿⣿⡟⡿⣭⣭⣿⣶⢶⣿⠃⡞⡞⠁
    ⠘⣿⠟
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣌⡙⠳⣿⣿⣶⣼⣿⣿⢸⣿⣿⣿⡆ ⠸⣿⢦⡴⠶⠟⠋⠋⠉⠸⢽⣧⣸⡠⣿ ⣸⣿⣿⣱⡇⠰⣶⠞⢻⣼⣿⣐⠃⣇⣦⣴
    ⣿⠇
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠉⢻⣦⡘⢿⣿⣿⣿⣿⣄⣿⣿⡟⡇ ⣠⠐ ⢀⡀⠠⠐ ⠈⣻⣿⡄⠙⠋⠘⣳⡿ ⢸⡱⡟⢿⣧⡙⢮⡹
    ⣍⢯⡉
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣧ ⠼⠋⠻⣆⣿⣿⣿⣿⠟⠈⢁⣼⠃ ⠩⠝⠐⠈⠁ ⢹⣿⡇⢀⣴⡟ ⣀⣴⣾⣷⡿⢃⣻⣆⠉⠳⢮⣟
    ⢮⡷⢿⣷⣄
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣇⠁ ⢠⣿⣿⣟⣿⣿ ⢰⡟⢵⣆⡀⢀⣄ ⢀⣿⣿⣝⣟⣁⣠⣽⣿⡶⠿⣟⣿⣿⡿⣦ ⢰⣽
    ⣞⣧⡀⠙⣿⣧
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣄⡘⠻⣿⣿⣽⣇ ⠻⢦⣌⠹⠿⠛ ⢠⣤⢾⣿⣸⣷⣬⣻⡧⠘⣷⣤⠤⢿⣿⣿⡇⣿⣽⣿⣿
    ⣿⡿⣷ ⢹⡿
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢋⡥⣙⣻⣿⣷⣿⣿⣿⣿⡄ ⠈⣩⣥⣶⣦⣤⣤⣀⡀ ⢠⣾⡏⣷⣼⠧⠬⠻⢿⣏⣤⣶⣿⣿⣿⣻⣿⣿⣿⣯
    ⣻⡿⢮⣷⡟
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡾⢃⣆⣾⣿⣿⣿⣿⣿⣿⡿⣦ ⠿⣿⣿⣿⣿⣿⠟⠁ ⣠⡟⢸⣿⢹⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣾⣿⣿⣿⡇
    ⣿⣿⣿⣽⠃
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⢫⣥⣬⣶⣿⣿⡋⢙⢻⣿⣿⣿⣿⠇⣿⣿⡄⠘⢿⡿⠟⠁ ⣠⡾⠋⡄⢀⣽⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿
    ⣿⣟⡿⡃
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠂⣰⣶⣿⣿⣿⣿⣟⡒⠈⠆⠖⠶⣛⣻ ⢹⣿⣿⣆ ⢀⣠⠶⠛⠉ ⢠⡅⣼⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠛⠿⣿⣿⣿⣿⣿⣿
    ⣿⣟⠹⣿⣿⡇
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠏⢠⣾⣿⣿⣿⣿⣿⣿⡟⡫⢀⣾⣿⣿⣿⣿⡄⢸⣿⣿⡿⠷⣤⣤⣤⡶⠾⣯⡁ ⠋⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⡀⢀⣀⣩⣿⣿⣿⠿⣟
    ⡉⢿⣟⣞⠋
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠿⣿⣿⣿⣿⣿⣿⠿⢋⡔⡓ ⢻⣿⣿⣛⣿⣷⣼⣿⡉ ⠉ ⢸⣇ ⢀⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠛⠛⠉⠛⢽⣆⡀⠈
    ⠛⢦⣌⠁
    ⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠁ ⠹⣿⣿⣿⣿⡿⢇⣸⣿⣿⣶⣿⣿⠉⣿⡿⠇⠉⢻⣿⡄ ⠘⣿ ⢀⢘⣿⣿⣿⣿⣿⣿⣿⠻⣿⠿ ⢹⣿⡀
    ⣦ ⠙⣧
    ⣿⣿⣿⣿⣿⣿⣿⣿⡿⠟⠉ ⠈⠛⡿⢛⣡⣴⣿⣿⣿⡟⠛⢱⣾⡿⠃ ⠈⠟⠁ ⣿ ⢐⣴⣿⣿⣿⣿⣿⣿⣿⡟ ⣿ ⣷⣇
    ⢻⡄ ⠘⡇
    ⣿⣿⣿⣿⣿⠿⠋⠁ ⢀⡴⣣⣿⣿⡿⠿⠿⠋⣄⣿⡿⠁ ⢀⣠⡤⠶⣚⡿⢩⣿⢀⣼⣿⢟⣾⣿⣿⣿⣿⣿⣿⡇ ⣿ ⢹⠙
    ⠘⡇ ⣷
    ⣿⣿⡿⠋⠁ ⢀⡴⣿⣾⡿⠿⠘⠃ ⠠⣿⡿⣤⣀⣀⣀⣀⣠⣤⠶⠛⣉⡵⠖⠋⠉⠉⣹⣿⣾⠟⢁⣼⣿⠋ ⠈⠙⣿⢿⣦⣿ ⡿⣤
    ⣻⢁ ⢸⡀
    ⠟⠁ ⣴⣿⣾⣟⠟⠃ ⢀⡀⣰⣿⣹⠇⠉⠉⠉⠉ ⠈⠁ ⣠⣿⡿⢃⡴⠟⣹⠇ ⢹⡄⢻⡿ ⢰⡇⡏
    ⣸⣻⢸⡀⢸⡇
    ⣠⣾⣿⣿⡬⠴⠶⠞⠛⠛⠛⠛⠉⣹⣿⡟⠐ ⢐⣫⣷⣿⡷⠋ ⡿ ⢸⡇⠸⣷ ⣼⣹⠃
    ⡿⡿⠠⡇⢸⡇
    ⢀⣴⠏⠁ ⠛⠛⠛⠛⠛⠉⣿⡀ ⣀⡄ ⣠⣴⣿⣿⠟⠋ ⣼⡇ ⢸⣧ ⣿⣟⣓⣶⠤ ⢰⢧⡟⢸
    ⢣⡇ ⣇⠸⡇
    ⢀⣠⠾⠋⠁ ⢰⡟⣷⡀ ⢀⡤⠞⢉⣴⣾⡿⣿⡿⠁ ⣾ ⠈⣿ ⢹⡄⠉⠉⠛⠳⢶⣄⡟⣼⠁⡟
    ⣼ ⢻ ⡇
    ⢀⣴⠾⠛⠁ ⣸⠁⠈⠻⣦⣴⠞⠋ ⢠⡟⢻⡅⣰⡟ ⣤⡟ ⢸⡟⡇ ⣷ ⠈⠙⢷⣦⣱
    ⡏ ⢸⡀⣿
    ''')
        if gender.lower()=='male':
            print(r''' ⣀⣤⣴⣶⠶⠶⣦⣄⡀
    ⣠⣾⠟⠋⠁ ⠈⢳⡄
    ⢀⣾⠟⠁ ⡇ ⡠⡤
    ⢀⡿⠁ ⡀⠤⣤⡤⠲⠤⠉⣉⠉⠉⠉⠓⢶⣄ ⡺⠋ ⠑⠄
    ⢀⣼⠁ ⢀⣴⡾⠗⠐⠁ ⡖⠚⠳⡒⠨⢁⢹⣧ ⢂⠂⢀⠜
    ⢀⡴⠋⠙ ⣴⡿⠋ ⠣ ⠹⡄⣀⡼⢃⢔⠕⠁⠉⠁
    ⢸⡃ ⢀⣾⠟ ⠠⠒⠉⠙⠒⠤⣀ ⢶⡄⠻⣁⠠⢦⡥⠤⣤⣀
    ⠘⢧⡀⢺⡏ ⢌⠢⢀ ⣈⣙⡢⠤⠂⠈⢁⠌ ⠘⡄ ⠙⣷⡀
    ⠉⢳⡇ ⠁ ⠈ ⡠⠄⠁ ⢀⠃ ⢸⡇
    ⠈⢿⡀ ⢠⠪⡭⢐⣒⣂⣒⣚⢄ ⢀⠠⠊⡀ ⣸⡇
    ⡻⠤⠤ ⠈ ⢷⣦⣤⣤⣶⣶⣾⠋ ⠉ ⢡ ⣰⡿
    ⢸⡇⠐⡖⠄⢠ ⢈⢏⠉⠙⠍⠙⡏⡄ ⢸⠞⠋
    ⠹⢦⣬⣈⡼⣦⡀⠁⢑ ⢊⠜ ⣠⠏
    ⠈⠻⣦⣀⠈⠉ ⢀⣠⣾⠏
    ⠉⠛⠷⢶⣦⣶⣶⠾⠟⠋ ''')
        player.intro_char()
        time.sleep(1.4)
        print("\nYou are walking through an uncharted forest. Your goal is to reach the end without getting harmed.")
    # Loop through obstacles until the player reaches the end of the forest
        while True:
        # Display a random obstacle and ask the player how to overcome it
            obstacle = random.choice(obstacles)
            response = ask_question(obstacles[0] + " \n\nWhat do you want to do? (Climb over / Go around / Try to chop it down)")
            time.sleep(2)
            while response.lower() != 'climb over' and response.lower() != 'go around':
                if response.lower() == "try to chop it down":
                    print("You try to chop down the obstacle, but it's too tough. You'll have to find another way around.")
                    response = ask_question(obstacles[0] + " \nWhat do you want to do? (Climb over / Go around / Try to chop it down)")
                else:
                    print("Sorry, I didn't understand your response.")
                    response = ask_question(obstacles[0] + " \nWhat do you want to do? (Climb over / Go around / Try to chop it down)")
            if response.lower() == "climb over":
                print("You climb over the obstacle and continue on your way.")
            elif response.lower() == "go around":
                print("You find a way around the obstacle and continue on your way.")
    # the player encounters the witch
            if str(random.randint(1, 10)) in "123456":
                time.sleep(.3)
                print("\nYou hear a cackling laugh and turn around to see a witch blocking your path.")
                time.sleep(.3)
                response = ask_question("\nThe witch offers you a warm bed for the night. Do you accept? (Y/N)")
                while response.upper() != 'Y' and response.upper() != 'N':
                    print("Sorry, I didn't understand your response.")
                    response = ask_question("\nThe witch offers you a warm bed for the night. Do you accept? (Y/N)")
                if response.upper() == "Y":
                    print("\nYou spend the night in the witch's house, but when you wake up, you find that she's cast a spell on you. You're unable to move and soon die.")
                    break
                elif response.upper() == "N":
                    print("\nYou politely decline the witch's offer and continue on your way.")
            time.sleep(.3)
            print('\n\nAs you keep walking you hear rustling in the bushes')
            response = ask_question("\nDo you wanna check it out? (Y/N)")
            while response.upper() != 'Y' and response.upper() != 'N':
                print("Sorry, I didn't understand your response.")
                response = ask_question("\nDo you wanna check it out? (Y/N)")
            time.sleep(.3)
            if response.upper() == "Y":
                print('\nYou find a witch stalking you')
                time.sleep(.5)
                response = ask_question("\nShe says: Fight me and you shall proceed, decline and you die. Do you accept? (Y/N)")
                while response.upper() != 'Y' and response.upper() != 'N':
                    print("Sorry, I didn't understand your response.")
                    response = ask_question("\nShe says: Fight me and you shall proceed, decline and you die. Do you accept? (Y/N)")
                time.sleep(.5)
                if response.upper() == "Y":
                    print('INTRODUCING THE WITCH')
                    time.sleep(1)
                    print(r''' ⠠⣄⡀
    ⠘⣿⣦⡀
    ⢠⠂⢉⣉⠉⠒⠢⢤⣀ ⠹⣿⣿⣆
    ⣠⣶⣿⣿⣦⣄ ⠠⠋⢁⣈⣽⣷⣶⣬⣓⢄⡀ ⣠⣿⣿⣿⣧
    ⣤⠶⠄ ⢟⣁ ⠉⢻⣷⣦⣄⡀ ⠈ ⠈ ⠈⠙⠿⡿⣿⣷⣦⣤⠤⣤⣶⣶⣶⣾⣿⣿⣿⣿⣿⣿⣶⣄⡀ ⢀
    ⠸⣇⣀⣠⣴⣶⣶⣶⣦⣤⣄⣀⣤⣾⣿⣿⣿⣿⣷⣦⣤⣀⡀⠉⣉⣒⣚⡳⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣯⡉⠉⠹⠃ ⢠⣾⣿⣆
    ⠈⠉⠛⠻⠿⠛⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣭⣵⣿⣿⣿⣿⠁ ⢸⣿⣿⠟
    ⠿⠛⠉⣹⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣆⠁ ⠴⠖⠲⡄ ⢸⣿⣿⡄
    ⢀⡾⠛⢻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠿⠟⣿⣿⣿⣿⣿⣿⣿⣆ ⡇ ⣸⣿⣿⣿
    ⠁ ⣼⠋⢉⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠃⢀⣼⣿⣿⣿⣿⣿⠟⠻⣿⣧⡀ ⢠⡇ ⢠⣿⣿⣿⣿
    ⠃ ⢀⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠋⠉⢉⣠⣴⣿⣿⣿⠟⠉⠹⣿⣆ ⠈⠻⣿⣦⣀ ⠘⣇ ⣿⣿⣿⣿⣿
    ⠠⠶⠿⠿⣿⣿⠋⠉⠉⢹⣿⣿⡿⠻⣿⣧⣴⣾⣿⣿⣿⣿⣿⣷⡀ ⠈⠻⢷⣄⡀ ⠙⠿⣷⣤⡀ ⠈⠓⢿⣿⣿⣿⣽⡶⠄
    ⠈⠁ ⠸⣿⠟⠁ ⣸⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣄⡀ ⠙⠻⣦⣄⡀ ⢉⣻⣷⣶⡦⠶⠒⠛⠉⠉
    ⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀⣀ ⠻⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣶⣤⠴⠶⠟⠻⠿⠋⠉⠁
    ⠿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠷⠶⠶⠶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡇
    ⠈⣿⣿⣿⣿⣿⡿⠿⠛⠛⠛⢛⣉⣩⣥⣴⣶⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⠟⠁
    ⠈⠉⠉⠉⣁⣤⣶⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⠋
    ⡞⠉ ⠘⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟⠁
    ⠓⠂ ⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡟
    ⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⣿⣿⣿⣿⡿
    ⠙⠿⠿⠛⢩⣿⣿⣿⣿⣿⣿⣿⠟⠉⢛⣥⣴⡟⠉⢿⣿⠋
    ⢰⣿⣿⡿⠟ ⢹⣿⡟ ⣿⡏
    ⣿⡟ ⠹⠃
    ⠈ )''')
                    print(witch.intro_char())
                    time.sleep(1)
                    print("\nThen we shall begin")
                    witchhealth=100
                    playerhealth=100
                    print('\nThe witch casts a spell: broken glass')
                    playerhealth-=5
                    print('The witch did 5 damage!')
                    print('You heal those 5 damage back!')
                    playerhealth+=5
                    time.sleep(2)
                    while playerhealth>0 and witchhealth >0:
                        print('\nNew turn:')
                        print(f'''\nwitch health = {witchhealth}
                        player health = {playerhealth}''')
                        print('''\n
    Players move
    Your attacks, pick one:
    1. Heal yourself (Intellegence)
    2. Cannon ball attack (Strength)
    3. Punchbag attack (Strength)
    4. Freeze enemy for one turn (Charm)
    NOTE: for a spell to work it has to land on a number of that attribute that is higher then 2''')
                        response = ask_question('Which do you wanna use?')
                        while response.isdigit() != True:
                            print("Need a number!")
                            response = ask_question('Which do you wanna use?')
                        response = int(response)
                        print()
                        if response==1:
                            time.sleep(1)
                            num=random.randint(1,player.intelligence)
                            print(f'You rolled a {num}')
                            if num>2:
                                print('\nHealing worked')
                                print(f'\nIt healed for {num*3}')
                                playerhealth+=num*3
                                print(f'''\nplayer health = {playerhealth}''')
                            else:
                                print('\nSpell failed')
                        elif response==2:
                            time.sleep(1)
                            num=random.randint(1,player.strength)
                            print(f'You rolled a {num}')
                            if num>2:
                                print('\nCannonball attack worked')
                                print(f'\nIt hit for {num*3}')
                                witchhealth-=num*3
                                print(f'''\nwitch health = {witchhealth}''')
                            else:
                                print('\nCannonball failed')
                        elif response==3:
                            time.sleep(1)
                            num=random.randint(1,player.strength)
                            print(f'You rolled a {num}')
                            if num>2:
                                print('\nPunchbag attack worked')
                                print(f'\nIt hit for {num*3}')
                                witchhealth-=num*3
                                print(f'''\nwitch health = {witchhealth}''')
                            else:
                                print('\nPunchbag failed')
                        elif response==4:
                            time.sleep(1)
                            continue
                        elif response==420:
                            print('You found the most powerful spell of all')
                            print('You cast Avada Kedavra on the witch and kill her immediately')
                            print('*HOFF* That was way too easy')
                            break
                        time.sleep(2)
                        print()
                        if witchhealth<=0:
                            break
                        if response ==1 or response == 2 or response == 3:
                            print('\nIts the witchs turn!')
                            dice=random.randint(1,3)
                            if dice ==1:
                                num=random.randint(1,witch.intelligence)
                                print(f'The witch rolled a {num}')
                                if num>2:
                                    print('\nHealing worked')
                                    print(f'\nIt healed the witch for {num*2}')
                                    witchhealth+=num*2
                                else:
                                    print('\nHeal failed')
                            elif dice==2:
                                num=random.randint(1,witch.strength)
                                time.sleep(.3)
                                print(f'The witch rolled a {num}')
                                if num>2:
                                    print('\nInferno attack worked')
                                    print(f'\nIt hit for {num*3}')
                                    playerhealth-=num*3
                                else:
                                    print('\nSpell failed')
                            elif dice==3:
                                num=random.randint(1,player.strength)
                                print(f'The witch rolled a {num}')
                                if num>2:
                                    print('\nBroken glass attack worked')
                                    print(f'\nIt hit for {num*3}')
                                    playerhealth-=num*3
                                else:
                                    print('\nSpell failed')
                elif response.upper() == "N":
                    print("\nThe witch casts avada kedavra and kills you.")
                    break
                if playerhealth<=0 and witchhealth<=25:
                    print('\nYou fought well so I shall let you go!')
                    playerhealth+=20
                    print("\nI healed you for 20 health which should be enough for the rest of your journey! GOOD LUCK!")
                elif playerhealth<=0 and witchhealth>25:
                    print('\nYou are a weakling and dont deserve to live!')
                    break
                else:
                    print('\nThank you for the honor to fight you *DIES*')
            elif response.upper()=='N':
                print('The witch that was hiding in the bushes sneaks up on you and kills you')
                break
            print()
            print('As you keep walking down the path you see a sign that says "SHORTCUT"')
            response = ask_question('Do you wanna take it? (Y/N)')
            while response.upper() != 'Y' and response.upper() != 'N':
                print("Sorry, I didn't understand your response.")
                response = ask_question('Do you wanna take it? (Y/N)')
            if response.upper() == "Y":
                print('\nYou meet a sphinx sitting on a golden statue and it says\n')
                response = ask_question("\nHere is your riddle if you want to go down this path:\nWhat walks on four feet in the morning, \ntwo in the afternoon and three at night?\n(Man/Time)")
                time.sleep(1)
                while response.upper() != 'MAN' and response.upper() != 'TIME':
                    print("\nSorry, I didn't understand your response.")
                    response = ask_question("\nHere is your riddle if you want to go down this path:\nWhat walks on four feet in the morning, \ntwo in the afternoon and three at night?\n(Man/Time)")
                if response.lower() == "man":
                    print("\nCorrect! you get to take the short cut!")
                elif response.lower() == "time":
                    print("\nIncorrect, you have two more attempts.")
                    response = ask_question("\nHere is your second question:What can run, but never walks? Has a mouth, but never talks? Has a head, but never weeps? Has a bed, but never sleeps?\n(River/Scientist)")
                    while response.upper() != 'RIVER' and response.upper() != 'TEETH':
                        print("\nSorry, I didn't understand your response.")
                        response = ask_question("\nHere is your second question:What can run, but never walks? Has a mouth, but never talks? Has a head, but never weeps? Has a bed, but never sleeps?\n(River/Scientist)")
                    if response.lower() =="river":
                        print("\nCorrect!you get the take the short cut now!")
                    elif response.lower() == "teeth":
                        print("\nIncorrect, my sincere apologies but your journey ends here\n")
                        print('The spinx leaps towards you and ***** **** **** ***')
                        break
            print('''\nAs you keep going you finally see light at the end of the path and a sense of
    relief fills you
    You are thrilled to finally make it out and you can barely control yourself''')
            response = ask_question("\nDo you wanna run towards the exit?")
            while response.upper() != 'Y' and response.upper() != 'N':
                print("\nSorry, I didn't understand your response.")
                response = ask_question("\nDo you wanna run towards the exit?")
            if response.upper()=='Y':
                print('\nAs you sprint towards the light without a care in the world, you trip over a malicious branch and sadly die before making it to the exit')
                break
            else:
                print('\nAs you finally make it to the end joy fills you but as you look around you realize you are back to where you started and that the forest is just one big loop')
                break
    # If the player reaches the end of the forest, they win
    elif response.upper() == "N":
        print("Okay, maybe next time.")
    else:
        print("Sorry, I didn't understand your response.")
# Start the game
play_game()