from datetime import datetime, timedelta
from src.payroll.worker import Woker
import pytest

class TestWeekdayScheduledWorker:

    @pytest.fixture
    def setUp(self):
        """
        所定内労働者：Taroさんの勤怠時間
        出勤時間：2026-12-03 09:00
        退勤時間：2026-12-03 18:00
        休憩時間:1
        勤務日区分:平日
        """
        self.taro = Woker(
            name="Taro",
            starting_time=datetime(2026,12,3,9,0),
            finishing_time=datetime(2026,12,3,18,0),
            break_time=timedelta(hours=1),
            is_weekday=True
        )

    def test_total_worktime(self,setUp):
        """総合労働時間の評価"""
        assert self.taro.total_worktime == 8.0

    def test_scheduled_worktime(self,setUp):
        """所定内労働時間の評価"""
        assert self.taro.scheduled_worktime == 8.0

    def test_overtime(self,setUp):
        """所定外労働時間の評価"""
        assert self.taro.over_worktime == 0.0

    def test_holiday_overtime(self,setUp):
        """休日労働時間の評価"""
        assert self.taro.holiday_worktime == 0.0

class TestWeekdayOvertimeWorker:

    @pytest.fixture
    def setUp(self):
        """
        所定外労働者：Jiroさんの勤怠時間
        出勤時間：2026-12-03 08:30
        退勤時間：2026-12-03 18:30
        休憩時間:1
        勤務日区分:平日
        """
        self.jiro = Woker(
            name="Jiro",
            starting_time=datetime(2026,12,3,8,30),
            finishing_time=datetime(2026,12,3,18,30),
            break_time=timedelta(hours=1),
            is_weekday=True
        )

    def test_total_worktime(self,setUp):
        """総合労働時間の評価"""
        assert self.jiro.total_worktime == 9.0

    def test_scheduled_worktime(self,setUp):
        """所定内労働時間の評価"""
        assert self.jiro.scheduled_worktime == 8.0

    def test_overtime(self,setUp):
        """所定外労働時間の評価"""
        assert self.jiro.over_worktime == 1.0

    def test_holiday_overtime(self,setUp):
        """休日労働時間の評価"""
        assert self.jiro.holiday_worktime == 0.0

class TestHolidayWorker:

    @pytest.fixture
    def setUp(self):
        """
        所定外労働者：Saburoさんの勤怠時間
        出勤時間：2026-12-05 08:30
        退勤時間：2026-12-05 16:30
        休憩時間:1
        勤務日区分:休日
        """
        self.saburo = Woker(
            name="Saburo",
            starting_time=datetime(2026,12,3,8,30),
            finishing_time=datetime(2026,12,3,16,30),
            break_time=timedelta(hours=1),
            is_weekday=False
        )

    def test_total_worktime(self,setUp):
        """総合労働時間の評価"""
        assert self.saburo.total_worktime == 7.0

    def test_scheduled_worktime(self,setUp):
        """所定内労働時間の評価"""
        assert self.saburo.scheduled_worktime == 0.0

    def test_overtime(self,setUp):
        """所定外労働時間の評価"""
        assert self.saburo.over_worktime == 0.0

    def test_holiday_overtime(self,setUp):
        """休日労働時間の評価"""
        assert self.saburo.holiday_worktime == 7.0