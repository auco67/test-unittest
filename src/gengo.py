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

if __name__ == "__main__":
    western_calender_year_to_gengo(2026)