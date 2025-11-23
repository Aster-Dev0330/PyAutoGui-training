
import pyautogui
import pyperclip
import pandas as pd


def main():

    df = pd.read_csv("./勤怠管理システム/追加名簿.csv")
    
    for i, row in df.iterrows():
        if row["雇用形態"] == "正社員":
            pyautogui.click(100,100)

        elif row["雇用形態"] == "契約社員":
            pyautogui.click(180,100)

        pyautogui.click(100, 130)
        pyperclip.copy(row["社員番号"])
        pyautogui.hotkey("ctrl","v")

        pyautogui.click(100, 160)
        pyperclip.copy(row["氏名"])
        pyautogui.hotkey("ctrl","v")

        pyautogui.click(100, 200)
        pyautogui.click(960, 600)
    




if __name__ == "__main__":
    main()
