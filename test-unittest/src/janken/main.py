from .player import User, CPU
from .referee import Referee

def print_results(user, cpu, referee):
    print(f"あなた:{user.hand.art}")
    print(f"コンピュータ：{cpu.hand.art}")
    print(f"{referee.judgement_result}\n")

def round_of_game(user, cpu, referee):
    user.choice_hand()
    cpu.choice_hand()
    referee.evaluate_judge(user, cpu)
    print_results(user, cpu, referee)

def is_user_replay_decision():
    char = input("再戦する場合は何か入力してエンターキーを押してください：")
    if char:
        return True
    return False

def play_rounds(user, cpu, referee):
    while True:
        print("\nじゃんけん！")
        while not referee.game_decided:
            round_of_game(user, cpu, referee)
        if not is_user_replay_decision():
            break
        referee.reset_game()

def graceful_exit(user):
    pass

def play_game():
    user = User()
    cpu = CPU()
    referee = Referee()

    try:
        play_rounds(user, cpu, referee)
    except KeyboardInterrupt:
        graceful_exit(user)

    print(user.score.show())
    print("またね！")

if __name__ == "__main__":
    play_game()