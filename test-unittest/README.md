# ユニットテストフレームワーク

コードの修正、メンテナンス時（リファクタリング）に製品の品質を保証するための技術を「ユニットテスト」といい、「ユニット」は、関数やメソッドが意図したとおり正しく動作するかを検証する重要なテスト技法。

代表的なユニットテストフレームワークとして以下がある。今回は、pythonの標準ライブラリの`unittest`のテスト技法を学習する

- `unittest`:pythonの標準ライブラリ
- `pytest`: サードパーティライブラリのため`pip install`する必要がある

### 参考動画

[Python ユニットテスト入門 ～ テスト自動化・ バグの早期発見と修正・コードの品質向上・開発の効率化を実現する方法](udemy.com/course/pyhon-unittest-basic/?couponCode=CP261124JP)

### フォルダ構成

```
test-unittest
├─src           # pythonのソースコードを格納
| ├─janken      # じゃんけんアプリ
| ├─payroll     # 簡易給与計算アプリ
| ├─cal.py
| ├─can_drink.py
| ├─gengo.py
| └─lastday.py
└─test          # pythonのテストコードを格納
  ├─janken      # じゃんけんアプリのテストコードを格納
  ├─payroll     # 簡易給与計算アプリのテストコード格納
  ├─test_basic.py
  ├─test_cal.py
  ├─test_can_drink.py
  ├─test_gengo.py
  ├─test_lastday_month.py
  └─test_raises.py
```

### テスト対象

`unittest`ライブラリは、以下の特定の文字列を認識して実行される。
- `test`で始まるファイル名
    ```
    test_basic.py
    ```
- `unittest.TestCase`を継承したクラス
    ```
    from unittest import TestCase

    class TestUnitTestCode(TestCase):
        pass
    ```
- `test`で始まるメソッド
    ```
    from unittest import TestCase

    class TestUnitTestCode(TestCase):
        def test_add(self):
            pass
    ```

    例）tests/test_basic.py

    ```
    from unittest import TestCase

    """加算"""
    def add(a:int, b:int):
        return a + b

    """None返却"""
    def return_none():
        return None

    class TestUnitTestCode(TestCase):   ← unittest.TestCaseを継承したTestで始まるクラス

        def test_add(self):             ← testで始まるメソッド 
            result = add(1, 2)
            self.assertEqual(result,3)  ← unittest.TestCase.assertEqualメソッドで同値であるか評価する

        def test_none(self):
            result = return_none()
            self.assertIsNone(result)

        def test_add_two(self):
            result = add(1,2)
            assert result == 3
    ```

### 第一章

西暦年を和暦年に変換する関数について、`unittest`でユニットテストする。

`src/gengo.py`
```
def western_calender_year_to_gengo(year:int) -> str:
    """
    西暦年と和暦に変換する関数

    江戸以前：1868年より前
    明治：1868年～1911年
    大正：1912年～1925年
    昭和：1926年～1988年
    平成：1989年～2018年
    令和：2019年～
    """
    edo = { "name":"江戸", "end":1867 }
    meiji = { "name":"明治", "start":1868, "end":1911 }
    taisho = { "name":"大正", "start":1912, "end":1925 }
    showa = { "name":"昭和", "start":1926, "end":1988 }
    heisei = { "name":"平成", "start":1989, "end":2018 }
    reiwa = { "name":"令和", "start":2019 }

    if year < edo["end"]:
        print(f"{edo["name"]}以前")
        return f"{edo["name"]}以前"
    elif meiji["start"] <= year <= meiji["end"]:
        print(f"{meiji['name']}{year - edo["end"]}年")
        return f"{meiji['name']}{year - edo["end"]}年"
    elif taisho["start"] <= year <= taisho["end"]:
        print(f"{taisho["name"]}{year - meiji["end"]}年")
        return f"{taisho["name"]}{year - meiji["end"]}年"
    elif showa["start"] <= year <= showa["end"]:
        print(f"{showa["name"]}{year - taisho["end"]}年")
        return f"{showa["name"]}{year - taisho["end"]}年"
    elif heisei["start"] <= year <= heisei["end"]:
        print(f"{heisei["name"]}{year - showa["end"]}年")
        return f"{heisei["name"]}{year - showa["end"]}年"
    elif reiwa["start"] <= year:
        print(f"{reiwa["name"]}{year - heisei["end"]}年")
        return f"{reiwa["name"]}{year - heisei["end"]}年"
```

`tests/test_gengo.py`
```
from unittest import TestCase
from src.gengo import western_calender_year_to_gengo

class TestCaseGengo(TestCase):
    def test_edo_before(self):
        self.assertEqual(western_calender_year_to_gengo(1500),"江戸以前")

    def test_meiji(self):
        self.assertEqual(western_calender_year_to_gengo(1868),"明治1年")
        self.assertEqual(western_calender_year_to_gengo(1911),f"明治{1911-1867}年")

    def test_taisho(self):
        self.assertEqual(western_calender_year_to_gengo(1912),f"大正{1912-1911}年")
        self.assertEqual(western_calender_year_to_gengo(1925),f"大正{1925-1911}年")

    def test_showa(self):
        self.assertEqual(western_calender_year_to_gengo(1926),f"昭和{1926-1925}年")
        self.assertEqual(western_calender_year_to_gengo(1988),f"昭和{1988-1925}年")

    def test_heisei(self):
        self.assertEqual(western_calender_year_to_gengo(1989),f"平成{1989-1988}年")
        self.assertEqual(western_calender_year_to_gengo(2018),f"平成{2018-1988}年")

    def test_reiwa(self):
        self.assertEqual(western_calender_year_to_gengo(2019),f"令和{2019-2018}年")
        self.assertEqual(western_calender_year_to_gengo(2026),f"令和{2026-2018}年")
```

コンソール上で以下のコマンドを実行する

- テストファイルで実行する場合
    ```
    python -m unittest tests.test_gengo
    ```
    ```
    江戸以前
    .平成1年
    平成30年
    .明治1年
    明治44年
    .令和1年
    令和8年
    .昭和1年
    昭和63年
    .大正1年
    大正14年
    .
    ----------------------------------------------------------------------
    Ran 6 tests in 0.004s
    ```

    ※テスト順番はランダムとなる

- クラス名で実行する場合
    ```
    python -m unittest tests.test_gengo.TestCaseGengo
    ```
    ```
    江戸以前
    .平成1年
    平成30年
    .明治1年
    明治44年
    .令和1年
    令和8年
    .昭和1年
    昭和63年
    .大正1年
    大正14年
    .
    ----------------------------------------------------------------------
    Ran 6 tests in 0.004s
    ```

    ※テスト順番はランダムとなる

- メソッド名で実行する場合
    ```
    python -m unittest tests.test_gengo.TestCaseGengo.test_edo_before
    ```
    ```
    江戸以前
    .
    ----------------------------------------------------------------------
    Ran 1 test in 0.002s

    OK
    ```


### 第二章

input関数を使って、コンピュータとユーザーでじゃんけんするアプリケーションを、`unittest`でユニットテストする。

1. アプリケーションの構成

    ```
    test-unittest
    ├─src
    | └─janken
    |   ├─hand.py       # じゃんけんのグー、チョキ、パーの文字の設定
    |   ├─main.py       # じゃんけんアプリケーション本体
    |   ├─player.py     # プレイヤーの設定
    |   ├─referee.py    # ジャッジの設定
    |   └─score.py      # スコアの設定
    └─test
      └─janken
        ├─test_player.py
        ├─test_referee.py
        └─test_score.py
    ```

1. `src/janken/main.py`を実行とデバックで実行してアプリケーションの動作を確認する
    ```
    じゃんけん！
    あなたの手をアルファベットで入力してください。
    g: グー
    c: チョキ
    p: パー
    ```

    「g」を入力する

    ```
    あなた:
        _____
    ____|  ___)
        (_____)
        (_____)
    ______(____)
        (___)

    コンピュータ：
        _____
    ___|   ___)____
            ______)
            ________)
            _______)
    ____________)

    負け

    再戦する場合は何か入力してエンターキーを押してください：
    ```

    Enterキーを入力する

    ```
    あなたの成績は0勝 1敗 でした
    またね！
    ```

1. `unittest`するテストコードを用意する

    - test_player.py

        プレイヤーが入力値（g、p、c）した場合、対象の文字が表示されるかを評価する

        例）gを入力した場合
        ```
            _____
        ____|  ___)
            (_____)
            (_____)
        ______(____)
            (___)
        ```
    - test_referee.py

        プレイヤーの手とコンピューターの手から、勝利する組み合わせ、惨敗する組み合わせを評価する

        例）プレイヤーが勝利する組み合わせ
        ```
        プレイヤー：　　グー
        コンピューター：チョキ
        プレイヤー：　　チョキ
        コンピューター：パー
        プレイヤー　　：パー
        コンピューター：グー
        ```

    - test_score.py

        プレイヤーが勝った場合または負けた場合の勝利スコア、惨敗スコアをの値を評価する

        例）プレイヤーが勝った場合
        ```
        勝利スコア：１
        惨敗スコア：０
        ```

1. プレイヤーが入力値（g、p、c）した場合、対象の文字が表示されるかを評価する

    `tests/janken/test_player.py`
    ```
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

    ```

    解説：
    - TestCase.setUpClass：テストクラスの前処理で、テキストファイルを生成などに利用する
    - TestCase.tearDownClass：テストクラスの後処理で、テスト終了通知させる時に利用する
    - TestCase.setUp：テストメソッドが実行される前に実行される関数で、クラスのインスタンス化をする場合に利用する
    - TestCase.tearDown：テストメソッドが実行された後に実行される関数

    コンソール上で以下のコマンドを実行する
    ```
    python -m unittest tests.test_player
    ```
    ```
    setUpClass　←　TestPlayerクラスで最初に一度だけ実行される
    setUp   　　←　TestPlayerクラスのメソッドが実行前に実行される
    tearDown　　←　TestPlayerクラスのメソッドが実行後に実行される
    .
    setUp
    tearDown
    .
    setUp
    tearDown
    .
    setUp
    tearDown
    .
    tearDownClass　←　TestPlayerクラスで最後に一度だけ実行される
    ----------------------------------------------------------------------
    Ran 4 tests in 0.005s
    OK
    ```


1. プレイヤーの手とコンピューターの手から、勝利する組み合わせ、惨敗する組み合わせを評価する

    ２つのクラスを用意する
    - TestRefereeクラス：勝敗の組み合わせやメッセージを評価する
    - TestUserScoreクラス：勝敗時のスコア値を評価する

    `tests/janken/test_referee.py`
    ```
    from unittest import TestCase

    from src.janken.hand import rock, paper, scissors
    from src.janken.player import User, CPU
    from src.janken.referee import Referee

    class TestReferee(TestCase):

        def setUp(self):
            """
            テストメソッドの前処理：Userクラス、CPUクラス、Refereeクラスをインスタンス化する
            """
            self.user = User()
            self.cpu = CPU()
            self.referee = Referee()

        def test_user_win_rock_vs_scissors(self):
            """グーvsチョキで勝利する"""
            self.user.hand = rock
            self.cpu.hand = scissors
            result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
            self.assertTrue(result)

        def test_user_win_paper_vs_rock(self):
            """パーvsグーで勝利する"""
            self.user.hand = paper
            self.cpu.hand = rock
            result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
            self.assertTrue(result)

        def test_user_win_scissors_vs_paper(self):
            """チョキvsパーで勝利する"""
            self.user.hand = scissors
            self.cpu.hand = paper
            result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
            self.assertTrue(result)

        def test_user_lose_rock_vs_paper(self):
            """グーvsパーで負ける"""
            self.user.hand = rock
            self.cpu.hand = paper
            result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
            self.assertFalse(result)    

        def test_user_lose_paper_vs_scissors(self):
            """パーvsチョキで負ける"""
            self.user.hand = paper
            self.cpu.hand = scissors
            result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
            self.assertFalse(result)   

        def test_user_lose_scissors_vs_rock(self):
            """チョキvsグーで負ける"""
            self.user.hand = scissors
            self.cpu.hand = rock
            result = self.referee.is_user_with(self.user.hand, self.cpu.hand)
            self.assertFalse(result) 

        def test_draw_rock_vs_rock(self):
            """グーvsグーで引き分け"""
            self.user.hand = rock
            self.cpu.hand = rock
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertFalse(self.referee.game_decided)

        def test_draw_paper_vs_paper(self):
            """パーvsパーで引き分け"""
            self.user.hand = paper
            self.cpu.hand = paper
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertFalse(self.referee.game_decided)

        def test_draw_scissors_vs_scissors(self):
            """チョキvsチョキで引き分け"""
            self.user.hand = scissors
            self.cpu.hand = scissors
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertFalse(self.referee.game_decided)

        def test_game_decided_user_win(self):
            """プレイヤーが勝ちの場合"""
            self.user.hand = rock
            self.cpu.hand = scissors
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertTrue(self.referee.game_decided)

        def test_game_decided_user_lose(self):
            """プレイヤーが負けの場合"""
            self.user.hand = scissors
            self.cpu.hand = rock
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertTrue(self.referee.game_decided)

        def test_judge_message_win(self):
            """勝った場合のメッセージ：勝ち！"""
            self.user.hand = rock
            self.cpu.hand = scissors
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertTrue(self.referee.judgement_result,"勝ち!")

        def test_judge_message_lose(self):
            """負けた場合のメッセージ：負け"""
            self.user.hand = scissors
            self.cpu.hand = rock
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertTrue(self.referee.judgement_result,"負け")

        def test_judge_message_draw(self):
            """引き分けた場合のメッセージ：あいこ"""
            self.user.hand = rock
            self.cpu.hand = rock
            self.referee.evaluate_judge(self.user, self.cpu)
            self.assertTrue(self.referee.judgement_result,"あいこ")

    class TestUserScore(TestCase):
        def setUp(self):
            """
            テストメソッドの前処理：Userクラス、CPUクラス、Refereeクラスをインスタンス化
            """
            self.user = User()
            self.cpu = CPU()
            self.referss = Referee()

        def test_user_win(self):
            """勝った場合のスコア：win:1 lose:0"""
            self.user.hand = rock
            self.cpu.hand = scissors
            self.referss.evaluate_judge(self.user, self.cpu)
            self.assertEqual(self.user.score.win, 1)
            self.assertEqual(self.user.score.lose, 0)

        def test_user_lose(self):
            """負けた場合のスコア：win:0 lose:1"""
            self.user.hand = rock
            self.cpu.hand = paper
            self.referss.evaluate_judge(self.user, self.cpu)
            self.assertEqual(self.user.score.win, 0)
            self.assertEqual(self.user.score.lose, 1)

        def test_user_draw(self):
            """引き分けた場合のスコア：win:0 lose:0"""
            self.user.hand = rock
            self.cpu.hand = rock
            self.referss.evaluate_judge(self.user, self.cpu)
            self.assertEqual(self.user.score.win, 0)
            self.assertEqual(self.user.score.lose, 0)

    ```

    コンソール上で以下のコマンドを実行する
    ```
    python -m unittest tests.janken.test_referee.TestReferee
    ```
    ```
    ..............
    ----------------------------------------------------------------------
    Ran 14 tests in 0.001s
    OK
    ```

    ```
    python -m unittest tests.janken.test_referee.TestUserScore
    ```
    ```
    ...
    ----------------------------------------------------------------------
    Ran 3 tests in 0.000s
    OK
    ```

1. プレイヤーが勝った場合または負けた場合の勝利スコア、惨敗スコアをの値を評価する

    `test/janken/test_score.py`
    ```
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
    ```

    コンソール上で以下のコマンドを実行する
    ```
    python -m unittest tests.janken.test_score.TestScore
    ```
    ```
    ...
    ----------------------------------------------------------------------
    Ran 3 tests in 0.001s

    OK
    ```

### 第三章

勤怠時間を入力して給与計算するアプリケーションを、`unittest`でユニットテストする。

1. アプリショーションの構成
    ```
    test-unittest
    ├─src
    | └─payroll
    |   ├─payroll.py
    |   └─worker.py
    └─tests
      └─payroll
        ├─test_payroll.py
        └─test_workder.py
    ```

1. `src/payroll/worker.py`を実行とデバックで実行してアプリケーションの動作を確認する

    所定内労働時間：8時間とした場合、Taroさんの労働時間を設定する
    ```
    氏名:Taro
    出勤時間:2026-12-03 08:30
    退勤時間:2026-12-03 16:30
    休憩時間:1
    勤務日区分:平日
    ```

    ```
    Taroさんの総合労働：7.0時間
    Taroさんの所定内労働：7.0時間
    Taroさんの所定外労働：0.0時間
    Taroさんの休日労働：0.0時間
    ```
1. 労働時間を算出するテストコードを用意する

    ３つのクラスを用意する
    - TestWeekdayScheduledWorkerクラス：所定内労働時間を評価する
    - TestWeekdayOvertimeWorkerクラス：所定外労働時間を評価する
    - TestHolidayWorkerクラス：休日労働時間を評価する

    `tests/payroll/test_worker.py`
    ```
    from unittest import TestCase
    from src.payroll.worker import Woker
    from datetime import datetime, timedelta

    class TestWeekdayScheduledWorker(TestCase):
        """
        所定内労働者：Taroさんの勤怠時間
        出勤時間：2026-12-03 09:00
        退勤時間：2026-12-03 18:00
        休憩時間:1
        勤務日区分:平日
        """
        taro = Woker(
            "Taro",
            datetime(2026,12,3,9,0),
            datetime(2026,12,3,18,0),
            timedelta(hours=1),
            True
        )
        def test_total_worktime(self):
            """総合労働時間の評価"""
            self.assertEqual(self.taro.total_worktime,8.0)

        def test_scheduled_worktime(self):
            """所定内労働時間の評価"""
            self.assertEqual(self.taro.scheduled_worktime,8.0)

        def test_overtime(self):
            """所定外労働時間の評価"""
            self.assertEqual(self.taro.over_worktime,0.0)

        def test_holiday_overtime(self):
            """休日労働時間の評価"""
            self.assertEqual(self.taro.holiday_worktime,0.0)

    class TestWeekdayOvertimeWorker(TestCase):
        """
        所定外労働者：Jiroさんの勤怠時間
        出勤時間：2026-12-03 08:30
        退勤時間：2026-12-03 18:30
        休憩時間:1
        勤務日区分:平日
        """
        jiro = Woker(
            "Jiro",
            datetime(2026,12,3,8,30),
            datetime(2026,12,3,18,30),
            timedelta(hours=1),
            True
        )

        def test_total_worktime(self):
            """総合労働時間の評価"""
            self.assertEqual(self.jiro.total_worktime, 9.0)

        def test_scheduled_worktime(self):
            """所定内労働時間の評価"""
            self.assertEqual(self.jiro.scheduled_worktime, 8.0)

        def test_overtime(self):
            """所定外労働時間の評価"""
            self.assertEqual(self.jiro.over_worktime, 1.0)

        def test_holiday_worktime(self):
            """休日労働時間の評価"""
            self.assertEqual(self.jiro.holiday_worktime, 0.0)

    class TestHolidayWorker(TestCase):
        """
        所定外労働者：Saburoさんの勤怠時間
        出勤時間：2026-12-05 08:30
        退勤時間：2026-12-05 16:30
        休憩時間:1
        勤務日区分:休日
        """
        saburo = Woker(
            "Saburo",
            datetime(2026,12,5,8,30),
            datetime(2026,12,5,16,30),
            timedelta(hours=1),
            False
        )

        def test_total_worktime(self):
            """総合労働時間の評価"""
            self.assertEqual(self.saburo.total_worktime,7.0)

        def test_shceduled_worktime(self):
            """所定内労働時間の評価"""
            self.assertEqual(self.saburo.scheduled_worktime,0.0)

        def test_overtime(self):
            """所定外労働時間の評価"""
            self.assertEqual(self.saburo.over_worktime, 0.0)

        def test_holiday_worktime(self):
            """休日労働時間の評価"""
            self.assertEqual(self.saburo.holiday_worktime,7.0)
        
    ```

    コンソール上で以下のコマンドを実行する
    ```
    python -m unittest tests.payroll.test_worker.TestWeekdayScheduledWorker
    ```
    ```
    ....
    ----------------------------------------------------------------------
    Ran 4 tests in 0.000s

    OK
    ```

    ```
    python -m unittest tests.payroll.test_worker.TestWeekdayOvertimeWorker
    ```
    ```
    ....
    ----------------------------------------------------------------------
    Ran 4 tests in 0.000s

    OK
    ```

    ```
    python -m unittest tests.payroll.test_worker.TestHolidayWorker
    ```
    ```
    ....
    ----------------------------------------------------------------------
    Ran 4 tests in 0.000s

    OK
    ```

1. 給与計算のテストコードを用意する

    ３つのクラスを用意する
    - TestPayrollWeekdayScheduledWorkerクラス：所定内労働時間の賃金を評価する
    - TestPayrollWeekdayOvertimeWorkerクラス：所定外労働時間の賃金を評価する
    - TestPayrollHolidayWorkerクラス：休日労働時間の賃金を評価する

    `tests/payroll/test_payroll.py`
    ```
    from unittest import TestCase
    from datetime import datetime, timedelta
    from src.payroll.worker import Woker
    from src.payroll.payroll import Payroll

    class TestPayrollWeekdayScheduledWorker(TestCase):
        """
        所定内労働の場合（時給：1000円）
        氏名：Hanako
        出勤時間：2026-12-08 09:00
        退勤時間：2026-12-08 18:00
        休憩時間:1
        勤務日区分:平日
        """
        hanako = Woker(
            "Hanako",
            datetime(2026,12,8,9,0),
            datetime(2026,12,8,18,0),
            timedelta(hours=1),
            True
        )
        payroll = Payroll(hanako, 1000)

        def test_scheduled_salary(self):
            """総合労働時間の賃金"""
            self.assertEqual(self.payroll.scheduled_salary, 8000)

        def test_overtime_salary(self):
            """所定内労働時間の賃金"""
            self.assertEqual(self.payroll.overtime_salary,0)

        def test_holiday_salary(self):
            """所定外労働時間の賃金"""
            self.assertEqual(self.payroll.holiday_salary,0)

        def test_total_salary(self):
            """休日労働時間の賃金"""
            self.assertEqual(self.payroll.total_salary,8000)

    class TestPayrollWeekdayOvertimeWorker(TestCase):
        """
        所定外労働の場合（時給：1000円）
        氏名：Taro
        出勤時間：2026-12-08 09:00
        退勤時間：2026-12-08 20:00
        休憩時間:1
        勤務日区分:平日
        """
        taro = Woker(
            "Taro",
            datetime(2026,12,8,9,0),
            datetime(2026,12,8,20,0),
            timedelta(hours=1),
            True
        )
        payroll = Payroll(taro, 1000)

        def test_scheduled_salary(self):
            """所定内労働時間の賃金"""
            self.assertEqual(self.payroll.scheduled_salary,8000)

        def test_overtime_salary(self):
            """所定外労働時間の賃金"""
            self.assertEqual(self.payroll.overtime_salary, 2500)

        def test_holiday_salary(self):
            """休日労働時間の賃金"""
            self.assertEqual(self.payroll.holiday_salary,0)

        def test_total_salary(self):
            """総合労働時間の賃金"""
            self.assertEqual(self.payroll.total_salary,10500)

    class TestPayrollHolidayWorker(TestCase):
        """
        休日労働の場合（時給：1000円）
        氏名：Jiro
        出勤時間：2026-12-12 09:00
        退勤時間：2026-12-12 17:00
        休憩時間:1
        勤務日区分:休日
        """
        jiro = Woker(
            "Jiro",
            datetime(2026,12,12,9,0),
            datetime(2026,12,12,17,0),
            timedelta(hours=1),
            False
        )
        payroll = Payroll(jiro, 1000)

        def test_scheduled_salary(self):
            """所定内労働時間の賃金"""
            self.assertEqual(self.payroll.scheduled_salary,0)

        def test_overtime_salary(self):
            """所定外労働時間の賃金"""
            self.assertEqual(self.payroll.overtime_salary,0)

        def test_holiday_salary(self):
            """休日労働時間の賃金"""
            self.assertEqual(self.payroll.holiday_salary,9450)

        def test_total_salary(self):
            """総合労働時間の賃金"""
            self.assertEqual(self.payroll.total_salary, 9450)
    ```

    コンソール上で以下のコマンドを実行する
    ```
    python -m unittest tests.payroll.test_payroll.TestPayrollWeekdayScheduledWorker
    ```
    ```
    ....
    ----------------------------------------------------------------------
    Ran 4 tests in 0.000s

    OK
    ```

    ```
    python -m unittest tests.payroll.test_payroll.TestPayrollWeekdayOvertimeWorker
    ```
    ```
    ....
    ----------------------------------------------------------------------
    Ran 4 tests in 0.000s

    OK
    ```

    ```
    python -m unittest tests.payroll.test_payroll.TestPayrollHolidayWorker
    ```
    ```
    ....
    ----------------------------------------------------------------------
    Ran 4 tests in 0.000s

    OK
    ```