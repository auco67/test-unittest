import pytest

from src.janken.hand import rock, paper, scissors
from src.janken.player import User, CPU
from src.janken.referee import Referee

class TestReferee:
    @pytest.fixture(autouse=True)
    def setUpClass(self):
        print("前処理")
        self.user = User()
        self.cpu = CPU()
        self.referee = Referee()
        yield
        print("後処理")

    def test_user_win_rock_vs_scissors(self):
        """グーvsチョキで勝利する"""
        self.user.hand = rock
        self.cpu.hand = scissors
        result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
        assert result == True

    def test_user_win_paper_vs_rock(self):
        """パーvsグーで勝利する"""
        self.user.hand = paper
        self.cpu.hand = rock
        result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
        assert result == True

    def test_user_win_scissors_vs_paper(self):
        """チョキvsパーで勝利する"""
        self.user.hand = scissors
        self.cpu.hand = paper
        result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
        assert result == True

    def test_user_lose_rock_vs_paper(self):
        """グーvsパーで負ける"""
        self.user.hand = rock
        self.cpu.hand = paper
        result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
        assert result == False

    def test_user_lose_paper_vs_scissors(self):
        """パーvsチョキで負ける"""
        self.user.hand = paper
        self.cpu.hand = scissors
        result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
        assert result == False

    def test_user_lose_scissors_vs_rock(self):
        """チョキvsグーで負ける"""
        self.user.hand = scissors
        self.cpu.hand = rock
        result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
        assert result == False

    def test_draw_rock_vs_rock(self):
        """グーvsグーで引き分け"""
        self.user.hand = rock
        self.cpu.hand = rock
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.game_decided == False

    def test_draw_paper_vs_paper(self):
        """パーvsパーで引き分け"""
        self.user.hand = paper
        self.cpu.hand = paper
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.game_decided == False

    def test_draw_scissors_vs_scissors(self):
        """チョキvsチョキで引き分け"""
        self.user.hand = scissors
        self.cpu.hand = scissors
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.game_decided == False

    def test_game_decided_user_win(self):
        """プレイヤーが勝ちの場合"""
        self.user.hand = rock
        self.cpu.hand = scissors
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.game_decided == True

    def test_game_decided_user_lose(self):
        """プレイヤーが負けの場合"""
        self.user.hand = scissors
        self.cpu.hand = rock
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.game_decided == True

    def test_judge_message_win(self):
        """勝った場合のメッセージ：勝ち！"""
        self.user.hand = rock
        self.cpu.hand = scissors
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.judgement_result == "勝ち！"

    def test_judge_message_lose(self):
        """負けた場合のメッセージ：負け"""
        self.user.hand = scissors
        self.cpu.hand = rock
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.judgement_result =="負け"

    def test_judge_message_draw(self):
        """引き分けた場合のメッセージ：あいこ"""
        self.user.hand = rock
        self.cpu.hand = rock
        self.referee.evaluate_judge(self.user, self.cpu)
        assert self.referee.judgement_result == "あいこ"


class TestUserScore:
    @pytest.fixture
    def setUp(self):
        print("前処理")
        self.user = User()
        self.cpu = CPU()
        self.referss = Referee()
        yield
        print("後処理")

    def test_user_win(self, setUp):
        """勝った場合のスコア：win:1 lose:0"""
        self.user.hand = rock
        self.cpu.hand = scissors
        self.referss.evaluate_judge(self.user, self.cpu)
        assert self.user.score.win == 1
        assert self.user.score.lose == 0

    def test_user_lose(self,setUp):
        """負けた場合のスコア：win:0 lose:1"""
        self.user.hand = rock
        self.cpu.hand = paper
        self.referss.evaluate_judge(self.user, self.cpu)
        assert self.user.score.win == 0
        assert self.user.score.lose == 1

    def test_user_draw(self,setUp):
        """引き分けた場合のスコア：win:0 lose:0"""
        self.user.hand = rock
        self.cpu.hand = rock
        self.referss.evaluate_judge(self.user, self.cpu)
        assert self.user.score.win == 0
        assert self.user.score.lose == 0