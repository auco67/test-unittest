from unittest import TestCase
from src.janken.score import Score

class TestScore(TestCase):
    def setUp(self):
        """
        テストメソッドの前処理：Scoreクラスをインスタンス化する
        """
        self.score = Score()

    def test_score_increment_win(self):
        """勝利時のスコア：win:1 lose:0"""
        self.score.increment_win()
        self.assertEqual(self.score.win, 1)
        self.assertEqual(self.score.lose, 0)

    def test_score_increment_lose(self):
        """惨敗時のスコア：win:0 lose:1"""
        self.score.increment_lose()
        self.assertEqual(self.score.win, 0)
        self.assertEqual(self.score.lose, 1)

    def test_score_show(self):
        """スコア表示時のメッセージ"""
        self.score.win = 3
        self.score.lose = 2
        self.assertEqual(self.score.show(),"あなたの成績は3勝 2敗 でした")