import logging
import os
from datetime import datetime


def setup_logger(config: dict) -> tuple[logging.Logger, logging.Handler]:
    # logフォルダを作成（存在しない場合のみ）
    os.makedirs("log", exist_ok=True)

    # 起動時刻をファイル名にする
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_filename = os.path.join("log", f"log_{timestamp}.txt")

    # logger作成
    logger = logging.getLogger("my_logger")

    # set log level
    log_level = config['log']['level']
    if log_level == "DEBUG":
        logger.setLevel(logging.DEBUG)
    elif log_level == "INFO":
        logger.setLevel(logging.INFO)
    elif log_level == "WARNING":
        logger.setLevel(logging.WARNING)
    else:
        logger.setLevel(logging.ERROR)

    # Handler（ファイル出力）
    file_handler = logging.FileHandler(log_filename, encoding='utf-8')
    file_handler.setLevel(logging.DEBUG)

    # 出力フォーマット
    formatter = logging.Formatter(
        fmt="%(asctime)s [%(levelname)s] %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(formatter)

    logger.addHandler(file_handler)

    # loggerとhandlerを返す
    return logger, file_handler


def close_logger(logger: logging.Logger, handler: logging.Handler):
    # handlerをcloseしてloggerから削除
    handler.close()
    logger.removeHandler(handler)
    return


if __name__ == "__main__":
    # logger 初期化
    logger, handler = setup_logger()

    # log
    logger.debug("log debug")
    logger.info("log info")
    logger.warning("log warning")
    logger.error("log error")

    # logger close
    close_logger(logger, handler)
