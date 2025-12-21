import datetime
import util.config as uco
# import config as uco


def within_time_range(date: datetime.datetime, config: dict) -> bool:
    # 指定時刻未満の場合Trueを返す
    # 指定時刻以後の場合Falseを返す
    e_h = int(config['param']['e_h'])
    e_m = int(config['param']['e_m'])
    # print(datetime.time(e_h, e_m))
    return date.time() <= datetime.time(e_h, e_m)


# 戻り値: 本日 True, 本日以外 False
def is_today(date: datetime.datetime) -> bool:
    today = datetime.date.today()
    if date.date() == today:
        return True
    else:
        return False


def add_day(date: datetime.datetime, config: dict) -> datetime.datetime:

    # 加算
    tar_date = date + datetime.timedelta(days=1)

    # 時刻はconfigで指定した時刻に
    s_h = int(config['param']['s_h'])
    s_m = int(config['param']['s_m'])
    tar_date = datetime.datetime(
                tar_date.year, tar_date.month, tar_date.day, s_h, s_m, 0)

    return tar_date


def calc_tar_date_e(date_s: datetime.datetime, config: dict) \
      -> datetime.datetime:

    # 加算
    MINUTE_INTERVAL = int(config['param']['movie_interval'])
    tar_date_e = date_s + datetime.timedelta(minutes=MINUTE_INTERVAL)

    # 計算結果が翌日の場合は 23:59:59 に補正
    if tar_date_e.date() != date_s.date():
        tar_date_e = \
            datetime.datetime(
                date_s.year, date_s.month, date_s.day, 23, 59, 59)
    return tar_date_e


def input_date(prompt: str = "日付を YYYYMMDD hhmmss形式で入力してください: ") \
      -> datetime.datetime:

    while True:
        s = input(prompt)
        try:
            dt = datetime.datetime.strptime(s, "%Y%m%d %H%M%S")
            return dt
        except ValueError:
            print("[ERROR] 日付の形式が正しくない、または存在しない日付です。再度入力してください。")


if __name__ == "__main__":
    # entered_date = input_date()
    # print("入力された日付:", entered_date, type(entered_date))
    # print("指定範囲内か: ", within_time_range(entered_date))

    # year_str = entered_date.strftime("%Y")  # 4桁の年
    # month_str = entered_date.strftime("%m")  # 2桁の月
    # day_str = entered_date.strftime("%d")  # 2桁の日
    # print(year_str, type(year_str))
    # print(month_str, type(month_str))
    # print(day_str, type(month_str))

    # hour_str = entered_date.strftime("%H")  # 2桁の時間
    # min_str = entered_date.strftime("%M")  # 2桁の分
    # sec_str = entered_date.strftime("%S")  # 2桁の秒
    # print(hour_str, type(hour_str))
    # print(min_str, type(min_str))
    # print(sec_str, type(sec_str))

    # configファイルを読み込み
    config_fname = 'config.yaml'
    config = uco.load_config(config_fname)

    the_time = datetime.datetime(2024, 12, 11, 22, 59, 0)
    print(within_time_range(the_time, config))
    # print(add_day(the_time, config))
