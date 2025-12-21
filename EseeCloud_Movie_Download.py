import datetime
import logging
import warnings

import util.time as ut
import util.log as ul
import util.config as uco
import util.ui_operator as uio
import util.file_watch as uf

CONFIG_FNAME = "config.yaml"


# 1本の動画をdonwload
# 戻り値: 該当動画無し 1,　正常終了 0, 異常終了(Retry) -1
def download_video_one(
        tar_date_s: datetime.datetime, tar_date_e: datetime.datetime,
        config: dict, logger: logging.Logger) -> int:

    # EseeCloud起動
    app = uio.app_start(config, logger)

    # Windowを前面に出す
    ret = uio.focus_window(logger)
    if not ret:
        app.kill()
        return -1

    # LOGINボタンをクリック
    ret = uio.click_login(logger)
    if not ret:
        app.kill()
        return -1

    # Playbackボタンをクリック
    ret = uio.click_playback(logger)
    if not ret:
        app.kill()
        return -1

    # カメラを選択
    ret = uio.click_CamName(logger)
    if not ret:
        app.kill()
        return -1

    # カメラIDを選択
    ret = uio.click_CamID(logger)
    if not ret:
        app.kill()
        return -1

    # 該当月を選択
    ret = uio.select_month(tar_date_s, logger)
    if not ret:
        app.kill()
        return -1

    # 該当日を選択
    ret = uio.select_day(tar_date_s, logger)
    if not ret:
        app.kill()
        return -1

    # Downloadボタンをクリック
    ret = uio.click_download(logger)
    if not ret:
        app.kill()
        return -1

    # 時刻を入力
    ret = uio.input_time(tar_date_s, tar_date_e, logger)
    if not ret:
        app.kill()
        return -1

    # Initial filesの取得: ファイル監視用
    initial_files = uf.get_current_files(config)

    # Batch Downloadボタンをクリック
    ret = uio.click_batchdownload(logger)
    if not ret:
        app.kill()
        return -1

    # 動画donwload監視(download完了まで待つ)
    # 戻り値: 該当動画無し 1, 正常終了 0
    logger.info(f"動画donwload: {tar_date_s} ～ {tar_date_e}")
    print(f"動画donwload: {tar_date_s} ～ {tar_date_e}")
    download_ret = uf.watch_files(initial_files, config, logger)

    # 該当動画無しの場合
    # memo: 該当動画無しの場合はapp再起動する (BatchDonwloadボタンが機能しなくなることがあるため)
    # memo: また、本関数(download_video_one)の中で、tar_date_s, tar_date_eの更新は行わない
    if download_ret == 1:
        logger.info(f"該当動画無し: {tar_date_s} ～ {tar_date_e}")
        print(f"該当動画無し: {tar_date_s} ～ {tar_date_e}")
    # 正常終了の場合
    elif download_ret == 0:
        logger.info(f"動画donwload成功: {tar_date_s} ～ {tar_date_e}")
        print(f"動画donwload成功: {tar_date_s} ～ {tar_date_e}")

    # DownloadResourcesを閉じる
    uio.close_downloadresources(logger)

    # アプリケーションを終了させる
    app.kill()

    # 戻り値を返す
    return download_ret


# 複数の動画をdownload（単日）
def donwload_videos_one_day(
        date_s: datetime.datetime, config: dict, logger: logging.Logger) \
        -> bool:

    # 日時指定
    tar_date_s = date_s
    tar_date_e = ut.calc_tar_date_e(date_s, config)

    # 同条件でdownloadチャレンジする回数
    try_num_limit = int(config['param']['retry_num'])

    # 動画download（単日, 複数時間帯の動画をdonwload）
    ret = True
    try_num = 0
    while True:

        # 1本の動画をdonwload
        ret = download_video_one(tar_date_s, tar_date_e, config, logger)

        # 正常終了の場合
        if ret == 1 or ret == 0:

            # # tar_date_eの時刻が23:59:59の場合、該当日のdownload終了
            # if tar_date_e.hour == 23 and tar_date_e.minute == 59 \
            #    and tar_date_e.second == 59:
            #     logger.info("該当日の動画donwloadが終了しました")
            #     print("該当日の動画donwloadが終了しました")
            #     return True

            # 次の30分を設定
            try_num = 0
            tar_date_s = tar_date_e
            tar_date_e = ut.calc_tar_date_e(tar_date_e, config)

            # tar_date_sが指定時間を超えた場合、該当日のdownload終了
            if not ut.within_time_range(tar_date_s, config):
                logger.info("該当日の動画donwloadが終了しました")
                print("該当日の動画donwloadが終了しました")
                return True

        # 異常終了(Retry)の場合
        else:
            logger.error(f"動画donwload失敗: {tar_date_s} ～ {tar_date_e}")
            print(f"動画donwload失敗: {tar_date_s} ～ {tar_date_e}")
            try_num += 1
            if try_num >= try_num_limit:
                logger.error("Try数が上限に達しました")
                return False


# 複数の動画をdownload（複数日）
def donwload_videos_multi_day(
        date_s: datetime.datetime, config: dict, logger: logging.Logger):

    # 日時初期化
    tar_date_s = date_s

    # while
    while True:
        # 動画download
        ret = donwload_videos_one_day(tar_date_s, config, logger)
        if ret:
            # day+1
            tar_date_s = ut.add_day(tar_date_s, config)
            # tar_date_sが今日の場合は終了 (昨日分までをdownloadする)
            if ut.is_today(tar_date_s):
                logger.info("該当期間の動画donwloadが終了しました")
                print("該当期間の動画donwloadが終了しました")
                break
        else:
            break

    return


if __name__ == "__main__":

    # 特定のwarningを無視: EseeCloud(32bit), Python(64bit)の場合に表示されるwarning
    warnings.filterwarnings(
        "ignore",
        category=UserWarning,
        message=".*32-bit application should be automated.*")

    # configファイルを読み込み
    config = uco.load_config(CONFIG_FNAME)

    # logger起動
    logger, handler = ul.setup_logger(config)
    logger.info(f"configファイル: {CONFIG_FNAME}")

    # donwload対象の動画の開始日時を指定
    date_s = ut.input_date()
    logger.info(f"動画開始日時: {date_s}")
    print(f"動画開始日時: {date_s}")

    # 複数の動画をdownload
    donwload_videos_multi_day(date_s, config, logger)
    print("処理終了")

    # logger終了
    ul.close_logger(logger, handler)
