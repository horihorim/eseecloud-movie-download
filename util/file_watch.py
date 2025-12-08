import os
import time
import logging
import keyboard
from pywinauto.mouse import click
import util.common as uc


# ファイル一覧の取得
def get_current_files(config: dict) -> set[str]:
    # ファイル監視用のディレクトリパスを取得
    watch_dir = config['path']['watch_dir']
    # ファイル一覧を取得
    current_files = set(os.listdir(watch_dir))
    return current_files


# ファイル監視
# 戻り値: 該当動画なし 1, 正常終了 0
def watch_files(
        initial_files: set[str], config: dict, logger: logging.Logger) -> bool:

    # Timeout
    timeout = 5 * 60  # 5分

    # 1つ目の動画ファイルが出来るまで待つ
    time.sleep(2)

    # ファイル監視
    # 5分経ったら終了。もしくはファイルが2つ以上増えたら終了
    start_time = time.time()
    f_add_cnt = 0
    while True:

        # download完了マークが表示された場合
        if uc.image_exists("img/Complete.png", 0.88):
            logger.debug("Movie Downloaded")
            time.sleep(1)
            return 0

        # ESCキーが検出された場合
        if keyboard.is_pressed("esc"):
            logger.debug("ESCキーが検出されました")
            return 0

        # Timeout
        if time.time() - start_time > timeout:
            logger.debug("Timeout reached while waiting for new files.")
            return 0

        # ThereIsNoResourcesの場合
        if uc.image_exists("img/ThereIsNoResources.png", 0.88):
            logger.debug("ThereIsNoResources")
            click(button='left', coords=(1895, 905))  # Notificationを閉じる
            time.sleep(1)
            return 1

        # ファイル数チェック
        current_files = get_current_files(config)
        new_files_len = len(current_files) - len(initial_files)
        new_files = current_files - initial_files
        if new_files_len:
            f_add_cnt += 1
            logger.debug("New files detected: %s", new_files)
        if f_add_cnt >= 2:
            logger.debug("Two or more files have been added")
            return 0

        initial_files = current_files
        time.sleep(1)
