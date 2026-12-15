import pytest

from src.janken.score import Score

class TestScore:
    @pytest.fixture
    def setUp(self):
        print("前処理")
        self.score = Score()
        yield
        print("後処理")

    def test_score_increment_win(self,setUp):
        """勝利時のスコア：win:1 lose:0"""
        self.score.increment_win()
        assert self.score.win == 1
        assert self.score.lose == 0

    def test_score_increment_lose(self,setUp):
        """惨敗時のスコア：win:0 lose:1"""
        self.score.increment_lose()
        assert self.score.win == 0
        assert self.score.lose == 1

    def test_score_show(self,setUp):
        """スコア表示時のメッセージ"""
        self.score.win = 3
        self.score.lose = 2
        assert self.score.show() == "あなたの成績は3勝 2敗 でした"