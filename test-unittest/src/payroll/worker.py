from datetime import datetime, timedelta

class Woker():
    """労働時間"""

    SCHEDULED_WORKINGTIME = 8.0 # 所定労働時間

    def __init__(
            self, 
            name:str, 
            starting_time:datetime, 
            finishing_time:datetime,
            break_time:timedelta,
            is_weekday:bool
    ):
        """
        :param: name: 氏名
        :param: starting_time: 出勤時間
        :param: finishing_time: 退勤時間
        :param: break_time: 休憩時間
        :param: is_weekday: 勤務日区分
        """

        self.name = name
        self.starting_time = starting_time
        self.finishing_time = finishing_time
        self.break_time = break_time
        self.is_weekday = is_weekday
        self.total_worktime = self.calc_total_worktime() # 総労働時間
        self.scheduled_worktime = self.calc_scheduled_worktime() # 平日所定内労働時間
        self.over_worktime = self.calc_overtime() # 平日所定外労働時間
        self.holiday_worktime = self.calc_holiday_worktime() # 休日労働時間

    def calc_total_worktime(self) -> float:
        """
        総労働時間の算出
        :return: 総労働時間（時単位）
        """
        return (self.finishing_time - self.starting_time - self.break_time).seconds / 3600

    def calc_scheduled_worktime(self) -> float:
        """
        所定内労働時間の算出
        :return: 平日所定内労働時間（時単位）
        """
        if self.is_weekday:
            over_worktime = self.total_worktime - self.SCHEDULED_WORKINGTIME
            if over_worktime > 0:
                return self.SCHEDULED_WORKINGTIME
            else:
                return self.total_worktime
        return 0.0

    def calc_overtime(self) -> float:
        """
        所定外労働時間の算出
        :return: 平日所定外労働時間（時単位）
        """
        if self.is_weekday:
            over_worktime = self.total_worktime - self.SCHEDULED_WORKINGTIME
            if over_worktime > 0:
                return over_worktime
            else:
                return 0.0
        return 0.0

    def calc_holiday_worktime(self) -> float:
        """
        休日労働時間の算出
        :return: 休日労働時間（時単位）
        """
        return self.total_worktime if not self.is_weekday else 0.0

if __name__ == "__main__":
    taro = Woker(
        name="Taro",
        starting_time=datetime(2026,12,3,8,30),
        finishing_time=datetime(2026,12,3,16,30),
        break_time=timedelta(hours=1),
        is_weekday=True
    )

    print(f"Taroさんの総合労働：{taro.total_worktime}時間")
    print(f"Taroさんの所定内労働：{taro.scheduled_worktime}時間")
    print(f"Taroさんの所定外労働：{taro.over_worktime}時間")
    print(f"Taroさんの休日労働：{taro.holiday_worktime}時間")


