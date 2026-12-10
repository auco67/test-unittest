def can_drink_alcohol(age):

    if isinstance(age, float):
        raise TypeError("整数を入力してください")

    elif not isinstance(age, int):
        raise TypeError("整数以外は判定できません")

    elif age < 0:
        raise ValueError("正の数を入力してください")

    elif age < 20:
        raise ValueError("飲酒不可です")

    return "飲酒可能です"