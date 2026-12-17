import pyautogui
import pyperclip
import time
import os
import sys

# 최신 pyautogui는 그림을 찾지 못하면 None을 돌려주지 않고 예외(ImageNotFoundException)를 일으켜 프로그램이 바로 멈춥니다.
# 아래처럼 pic1 → pic2 → pic3 순서로 찾을 수 있도록, 예전처럼 None을 돌려주게 설정합니다.
if hasattr(pyautogui, "useImageNotFoundException"):
    try:
        pyautogui.useImageNotFoundException(False)
    except pyautogui.PyAutoGUIException:  # 화면 캡처에 쓰는 Pillow가 없으면 여기서 알려 줍니다.
        sys.exit("Pillow가 설치되어 있지 않습니다. pip install -r requirements.txt 로 설치해 주세요.")

# 붙여넣기 단축키: 맥(macOS)은 command+v, 윈도우·리눅스는 ctrl+v 입니다.
PASTE_KEY = 'command' if sys.platform == 'darwin' else 'ctrl'

#경로를 .py파일의 실행경로로 이동, 현재 경로로 이동
os.chdir(os.path.dirname(os.path.abspath(__file__)))

#이미지에서 좌표를 찾습니다.
picPosition = pyautogui.locateOnScreen('pic1.png')
print(picPosition)

if  picPosition is None:
    picPosition = pyautogui.locateOnScreen('pic2.png')
    print(picPosition)

if  picPosition is None:
    picPosition = pyautogui.locateOnScreen('pic3.png')
    print(picPosition)

if  picPosition is None:    # 세 그림을 모두 찾지 못했다면 엉뚱한 곳에 입력하지 않도록 안내 문구를 출력하고 끝냅니다.
    print("pic1~3.png 그림을 화면에서 찾지 못했습니다. 카카오톡을 열어 두고, 내 화면에서 pic1~3.png를 다시 캡처해 주세요.")
    print("(화면 배율(확대/축소)이나 테마(다크 모드 등)가 캡처할 때와 다르면 찾지 못할 수 있습니다.)")
    sys.exit(1)

clickPosition = pyautogui.center(picPosition)  #이미지에서 찾은 좌표의 중간 값을 찾습니다.
pyautogui.doubleClick(clickPosition)  #더블 클릭합니다.
time.sleep(2.0)  #채팅방 창이 열릴 때까지 2초 기다립니다. (기다리지 않으면 글자가 목록 창에 입력될 수 있습니다.)

pyperclip.copy("이 메세지는 자동으로 보내는 메세지 입니다~~하하하") # 이메시지는 자동으로 보내는 메시지입니다'를 붙여 넣은 후, 1초 기다립니다.
pyautogui.hotkey(PASTE_KEY, "v")
time.sleep(1.0)

pyautogui.write(["enter"])  #엔터 입력 후 1초 기다립니다. (write에 키 이름 목록을 주면 그 키를 누릅니다.)
time.sleep(1.0)

pyautogui.write(["escape"])  #ESC를 눌러 창을 닫고 1초 기다립니다.
time.sleep(1.0)
