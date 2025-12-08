import pyautogui as pag
from pywinauto.mouse import click
from pywinauto.keyboard import send_keys


# 画像認識 (指定した画像が画面内に存在するかを判定)
# region: (left, top, width, height)
# 戻り値: 画像あり True, 画像なし False
def image_exists(
        path: str, val_conf: float, region=(0, 0, 1920, 1080)) -> bool:
    try:
        pag.locateOnScreen(
            path, confidence=val_conf, region=region)
        return True
    except Exception:
        # print(f"予期しないエラーが発生しました")
        return False


# UIボタンクリック (画像を見つけてクリック)
# 戻り値: 画像あり&クリック True, 画像なし False
# region: (left, top, width, height)
# TODO: locateCenterOnScreenは信頼度は返さない。信頼度が知りたい場合OpenCVで要実装
def click_image(
        path: str, val_conf: float, region=(0, 0, 1920, 1080)) -> bool:
    try:
        pos = pag.locateCenterOnScreen(
            path, confidence=val_conf, region=region)
        if pos:
            pag.click(pos)
            return True
    except Exception:
        # print(f"予期しないエラーが発生しました: {e}")
        return False


def in_s_h(text: str):
    # 座標(x,y) をクリック
    click(button='left', coords=(650, 240))
    send_keys('{RIGHT 2}{BACKSPACE 2}'+text)
    return


def in_s_m(text: str):
    # 座標(x,y) をクリック
    click(button='left', coords=(690, 240))
    send_keys('{RIGHT 2}{BACKSPACE 2}'+text)
    return


def in_s_s(text: str):
    # 座標(x,y) をクリック
    click(button='left', coords=(730, 240))
    send_keys('{RIGHT 2}{BACKSPACE 2}'+text)
    return


def in_e_h(text: str):
    # 座標(x,y) をクリック
    click(button='left', coords=(1165, 240))
    send_keys('{RIGHT 2}{BACKSPACE 2}'+text)
    return


def in_e_m(text: str):
    # 座標(x,y) をクリック
    click(button='left', coords=(1200, 240))
    send_keys('{RIGHT 2}{BACKSPACE 2}'+text)
    return


def in_e_s(text):
    # 座標(x,y) をクリック
    click(button='left', coords=(1250, 240))
    send_keys('{RIGHT 2}{BACKSPACE 2}'+text)
    return
