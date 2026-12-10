from unittest import TestCase
from src.janken.player import Player, CHOICES
from src.janken.hand import rock, scissors, paper

class TestPlayer(TestCase):
    @classmethod
    def setUpClass(cls):
        """ テストクラスの前処理：最初に一度だけ実行される """
        print("\nsetUpClass\n")

    @classmethod
    def tearDownClass(cls):
        """ テストクラスの後処理：最後に一度だけ実行される """
        print("\ntearDownClass\n")

    def setUp(self):
        """ テストメソッドの前処理：テストめせっどの前に実行される """
        print("\nsetUp\n")
        self.player = Player()

    def tearDown(self):
        """ テストメソッドの後処理：テストメソッドの後に実行される """
        print("\ntearDown\n")

    def test_choice_rock(self):
        """ gの場合、グーの文字である """
        self.player.hand = CHOICES["g"]
        self.assertEqual(self.player.hand, rock)

    def test_choice_paper(self):
        """ pの場合、パーの文字である """
        self.player.hand = CHOICES["p"]
        self.assertEqual(self.player.hand, paper)

    def test_choice_scissors(self):
        """ cの場合、チョキの文字である """
        self.player.hand = CHOICES["c"]
        self.assertEqual(self.player.hand, scissors)

    