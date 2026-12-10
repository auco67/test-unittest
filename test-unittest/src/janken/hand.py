art_rock = """
     _____
____|  ___)
      (_____)
      (_____)
______(____)
      (___)
"""

art_paper = """
    _____
___|   ___)____
         ______)
         ________)
        _______)
____________)
"""

art_scissors = """
    _____
___|   ___)____
          ______)
       __________)
     (____)
____ (___)
"""

class Hand():
    def __init__(self, name, art):
        self.name = name
        self.art = art

rock = Hand("グー",art_rock)
paper = Hand("パー", art_paper)
scissors = Hand("チョキ", art_scissors)
