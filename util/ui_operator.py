import os
import time
import logging
import datetime
from pywinauto.application import Application
from pywinauto import Desktop
from pywinauto.mouse import click
import util.common as uc
import util.config as uco


# Close DownloadResources
def close_downloadresources(logger: logging.Logger) -> bool:

    # batch downlodaの隣の×ボタンをクリック
    click(button='left', coords=(1525, 245))
    time.sleep(1)

    # Download Resourcesウインドウを閉じる
    click(button='left', coords=(1550, 185))
    time.sleep(1)

    return True


# Click Batch Downloadボタンをクリック
# 戻り値: 成功 True, 失敗 False
def click_batchdownload(logger: logging.Logger) -> bool:

    # Timeout
    timeout = 15  # 15秒

    # BatchDownloadボタンをクリック
    start_time = time.time()
    while True:
        if uc.click_image("img/BatchDownload.png", 0.88, (1375, 210, 200, 60)):
            logger.debug("BatchDownloadボタンをクリックしました")
            return True
        elif time.time() - start_time > timeout:
            logger.error("BatchDownloadが見つかりませんでした -> Timeout")
            return False
        else:
            time.sleep(1)

    # TODO: 必要あればエラー処理を追加する


# Input time
# 戻り値: 成功 True, 失敗 False
def input_time(
        tar_date_s: datetime.datetime, tar_date_e: datetime.datetime,
        logger: logging.Logger) -> bool:

    h_s = tar_date_s.strftime("%H")
    m_s = tar_date_s.strftime("%M")
    s_s = tar_date_s.strftime("%S")
    h_e = tar_date_e.strftime("%H")
    m_e = tar_date_e.strftime("%M")
    s_e = tar_date_e.strftime("%S")
    logger.debug("tar_time_s: %s:%s:%s", h_s, m_s, s_s)
    logger.debug("tar_time_e: %s:%s:%s", h_e, m_e, s_e)

    uc.in_s_h(h_s)
    uc.in_s_m(m_s)
    uc.in_s_s(s_s)
    uc.in_e_h(h_e)
    uc.in_e_m(m_e)
    uc.in_e_s(s_e)

    return True


# Click Download
# 戻り値: 成功 True, 失敗 False
def click_download(logger: logging.Logger) -> bool:

    # Timeout
    timeout = 1 * 60  # 1分

    # LOGINボタンをクリック
    start_time = time.time()
    while True:
        if uc.click_image("img/Download.png", 0.88, (1600, 0, 320, 1080)):
            break
        elif time.time() - start_time > timeout:
            logger.error("Downloadボタンが見つかりませんでした -> Timeout")
            return False
        else:
            time.sleep(1)

    # 動画一覧のloadに時間が掛かることがあるのでタイムアウト付きで待つ
    start_time = time.time()
    while True:
        # 正常にDownloadResourcesが表示された場合
        if uc.image_exists("img/DownloadResources.png", 0.88):
            logger.debug("DownloadResourcesが表示されました")
            time.sleep(1)
            return True
        # No Video Resourcesの場合
        elif uc.image_exists("img/NoVideoResources.png", 0.88):
            logger.error("NoVideoResources")
            return False
        # ConnectedFailedの場合
        elif uc.image_exists("img/ConnectedFailed.png", 0.88):
            logger.debug("ConnectedFailed")
            # Cancelボタンをクリック
            if uc.click_image("img/Cancel.png", 0.88):
                logger.debug("Cancelボタンをクリックしました")
                # 再度Downloadボタンをクリック
                if uc.click_image("img/Download.png", 0.88):
                    logger.debug("Downloadボタンをクリックしました")
                else:
                    logger.error("Downloadボタンが見つかりませんでした")
                    return False
            else:
                logger.error("Cancelボタンが見つかりませんでした")
                return False
        # Timeout
        elif time.time() - start_time > timeout:
            logger.error("動画一覧が取得出来ませんでした -> Timeout")
            return False
        else:
            time.sleep(1)


# Select day
# 戻り値: 成功 True, 失敗 False
def select_day(
        tar_date_s: datetime.datetime, logger: logging.Logger) -> bool:

    # 画像を取得
    day_str = tar_date_s.strftime("%d")
    img1_fname = os.path.join("day", day_str+".png")
    img1_fname = os.path.join("img", img1_fname)
    img2_fname = os.path.join("day", day_str+"b.png")
    img2_fname = os.path.join("img", img2_fname)
    logger.debug("img1_fname : %s", img1_fname)
    logger.debug("img2_fname : %s", img2_fname)

    # 該当日を選択
    region = (1680, 795, 240, 185)  # Region指定 (処理速度向上 & 誤判定防止)
    val_conf = 0.95
    if uc.click_image(img1_fname, val_conf, region):
        logger.debug("該当日を選択しました")
        return True
    elif uc.click_image(img2_fname, val_conf, region):
        logger.debug("該当日を選択しました")
        return True
    else:
        print("該当日が見つかりませんでした")
        return False


# Select Month
# 戻り値: 成功 True, 失敗 False
def select_month(
        tar_date_s: datetime.datetime, logger: logging.Logger) -> bool:

    # 画像を取得
    img_fname = tar_date_s.strftime("%Y") + "-" + \
        tar_date_s.strftime("%m") + ".png"
    img_fname = os.path.join("month", img_fname)
    img_fname = os.path.join("img", img_fname)
    logger.debug("Year-Month : %s", img_fname)

    # Timeout
    timeout = 1 * 60  # 1分

    # 該当月を選択
    start_time = time.time()
    while True:
        # Timeout
        if time.time() - start_time > timeout:
            logger.error("該当月が見つかりませんでした -> Timeout")
            return False
        # 該当月が見つからない場合
        if not uc.image_exists(img_fname, 0.97, (1600, 0, 320, 1080)):
            # 左矢印をクリック
            if uc.click_image("img/LeftArrow.png", 0.88):
                logger.debug("左矢印をクリックしました")
                time.sleep(1)
            else:
                logger.error("左矢印が見つかりませんでした")
                return False
        # 該当月が見つかった場合
        else:
            logger.debug("該当月を選択しました")
            return True


# Click CamID
# 戻り値: 成功 True, 失敗 False
def click_CamID(logger: logging.Logger) -> bool:

    # Timeout
    timeout = 15  # 15秒

    # LOGINボタンをクリック
    start_time = time.time()
    while True:
        if uc.click_image("img/CamID.png", 0.88, (1600, 0, 320, 1080)):
            logger.debug("CamIDボタンをクリックしました")
            return True
        elif time.time() - start_time > timeout:
            logger.error("CamIDが見つかりませんでした -> Timeout")
            return False
        else:
            time.sleep(1)


# Click CamName
# 戻り値: 成功 True, 失敗 False
def click_CamName(logger: logging.Logger) -> bool:

    # Timeout
    timeout = 15  # 15秒

    # LOGINボタンをクリック
    start_time = time.time()
    while True:
        if uc.click_image("img/CamName.png", 0.85, (1600, 0, 320, 1080)):
            logger.debug("CamNameボタンをクリックしました")
            return True
        elif time.time() - start_time > timeout:
            logger.error("CamNameが見つかりませんでした -> Timeout")
            return False
        else:
            time.sleep(1)


# Click PlayBack
# 戻り値: 成功 True, 失敗 False
def click_playback(logger: logging.Logger) -> bool:

    # Timeout
    timeout = 15  # 15秒

    # LOGINボタンをクリック
    start_time = time.time()
    while True:
        if uc.click_image("img/Playback.png", 0.88, (600, 920, 120, 160)):
            logger.debug("PlayBackボタンをクリックしました")
            return True
        elif time.time() - start_time > timeout:
            logger.error("Playbackボタンが見つかりませんでした -> Timeout")
            return False
        else:
            time.sleep(1)


# Click LOGIN
# 戻り値: 成功 True, 失敗 False
def click_login(logger: logging.Logger) -> bool:

    # Timeout
    timeout = 15  # 15秒

    # LOGINボタンをクリック
    start_time = time.time()
    while True:
        if uc.click_image("img/LOGIN.png", 0.88, (800, 590, 320, 90)):
            break
        elif time.time() - start_time > timeout:
            logger.error("LOGINボタンが見つかりませんでした -> Timeout")
            return False
        else:
            time.sleep(1)

    # LOGINに時間が掛かることがあるのでタイムアウト付きで待つ
    start_time = time.time()
    while True:
        # CamName.pngが見つかればLOGIN成功
        if uc.image_exists("img/CamName.png", 0.88, (1600, 0, 320, 1080)):
            logger.debug("LOGIN完了しました")
            return True
        # LoginFailed.pngが見つかった場合LOGIN失敗
        elif uc.image_exists(
                "img/LoginFailed.png", 0.88, (1600, 540, 320, 540)):
            logger.error("LOGINに失敗しました")
            return False
        # Timeout
        elif time.time() - start_time > timeout:
            logger.error("LOGINがタイムアウトしました -> Timeout")
            return False
        else:
            time.sleep(1)


# Focus window (windowを前面に出す)
# 戻り値: 成功 True, 失敗 False
def focus_window(logger: logging.Logger) -> bool:

    # windowが複数見つかった場合はError
    wins = Desktop(backend="uia").windows(title_re="CMS of EseeCloud")

    # windowが1個の場合set_focus
    if len(wins) == 1:
        wins[0].set_focus()
        # wins[0].maximize() # 必要なし -> 自動で最大化される模様
        logger.debug("EseeCloudのウインドウが見つかりました")
        return True
    # windosが0個の場合, または2個以上の場合は戻り値を返す
    else:
        if len(wins) == 0:
            logger.error("EseeCloudのウインドウが見つかりませんでした")
        else:
            logger.error("EseeCloudのウインドウが複数見つかりました")
        return False


# EseeCloud起動
def app_start(config: dict, logger: logging.Logger) -> Application:
    # EseeCloud起動
    app_path = config['path']['app_path']
    work_dir = config['path']['work_dir']
    app = Application().start(app_path, work_dir=work_dir)

    # 起動待ち
    # Memo: 起動完了を画面表示で確認したいがwindowが前面にあるとは限らないため数秒待つ
    time.sleep(1)
    logger.debug("EseeCloud起動完了")

    return app


if __name__ == "__main__":
    # configファイルを読み込み
    config_fname = 'config.yaml'
    config = uco.load_config(config_fname)

    # EseeCloud起動
    # app = app_start(config)

    # Focus window (windowを前面に出す)
    focus_window()
