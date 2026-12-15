import pytest

from src.janken.player import Player, CHOICES
from src.janken.hand import rock, scissors, paper

class TestPlayer:
    @pytest.fixture(autouse=True)
    def setUpClass(self):
        print("前処理")
        self.rock = rock
        self.scissors = scissors
        self.paper = paper
        yield
        print("後処理")

    @pytest.fixture
    def setUp(self):
        print("\nsetUp 前処理\n")
        self.player = Player()
        yield
        print("\nsetUp 後処理\n")

    def test_rock_name(self):
        print(self.rock.art)
        assert self.rock.name == "グー"

    def test_scissors_name(self):
        print(self.scissors.art)
        assert self.scissors.name == "チョキ"

    def test_paper_name(self):
        print(self.paper.art)
        assert self.paper.name == "パー"

    def test_choice_rock(self, setUp):
        """ gの場合、グーの文字である """
        self.player.hand = CHOICES["g"]
        assert self.player.hand == self.rock

    def test_choice_paper(self,setUp):
        """ pの場合、パーの文字である """
        self.player.hand = CHOICES["p"]
        assert self.player.hand == self.paper

    def test_choice_scissors(self,setUp):
        """ cの場合、チョキの文字である """
        self.player.hand = CHOICES["c"]
        assert self.player.hand == self.scissors
