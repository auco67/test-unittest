from .hand import rock, paper, scissors
from .player import User, CPU

class Referee():

    winnig_combinations = {
        rock: scissors,
        scissors: paper,
        paper: rock
    }

    def __init__(self):
        self.game_decided = False
        self.judgement_result = ""

    @classmethod
    def is_user_with(cls, user_hand, computer_hand):
        return cls.winnig_combinations[user_hand] == computer_hand
    
    def evaluate_judge(self, user:User, cpu: CPU):

        if user.hand == cpu.hand:
            self.game_decided = False
            self.judgement_result = "あいこ"
        elif self.is_user_with(user.hand, cpu.hand):
            user.score.increment_win()
            self.game_decided = True
            self.judgement_result = "勝ち！"
        else:
            user.score.increment_lose()
            self.game_decided = True
            self.judgement_result = "負け"

    def reset_game(self):
        self.game_decided = False
        self.judgement_result = ""