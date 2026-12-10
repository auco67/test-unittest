import random
from .hand import rock, scissors, paper
from .score import Score

CHOICES = {
    "g":rock,
    "c":scissors,
    "p":paper
}

class Player():

    def __init__(self):
        self.hand = None

    def choice_hand(self):
        pass

class User(Player):

    def __init__(self):
        super().__init__()
        self.score = Score()

    def choice_hand(self):

        print("あなたの手をアルファベットで入力してください。")
        choices = "".join(f"{key}: {hand.name}\n" for key, hand in CHOICES.items())
        choice = ""
        while choice not in CHOICES:
            choice = input(f"{choices}").lower()
            if choice not in CHOICES:
                print(f"{" ".join(CHOICES)}のいずれかを入力してください。")
        self.hand = CHOICES[choice]

class CPU(Player):

    def choice_hand(self):
        self.hand = random.choice(list(CHOICES.values()))