import pyautogui
import os
import sys

# 최신 pyautogui는 그림을 찾지 못하면 None을 돌려주지 않고 예외(ImageNotFoundException)를 일으켜 프로그램이 바로 멈춥니다.
# 아래처럼 pic1 → pic2 → pic3 순서로 찾을 수 있도록, 예전처럼 None을 돌려주게 설정합니다.
if hasattr(pyautogui, "useImageNotFoundException"):
    try:
        pyautogui.useImageNotFoundException(False)
    except pyautogui.PyAutoGUIException:  # 화면 캡처에 쓰는 Pillow가 없으면 여기서 알려 줍니다.
        sys.exit("Pillow가 설치되어 있지 않습니다. pip install -r requirements.txt 로 설치해 주세요.")

#경로를 .py파일을 실행하는 경로로 이동합니다. pyautogui에서 한글을 인식하지 못하기 때문에 현재 경로로 이동하였습니다.
os.chdir(os.path.dirname(os.path.abspath(__file__)))

picPosition = pyautogui.locateOnScreen('pic1.png')  # pic1.png 파일과 동일한 그림을 찾아 좌표를 출력합니다. 
print(picPosition)

if  picPosition is None:    # pic1.png 파일과 동일한 그림을 찾지 못했다면 pic2.png 파일과 동일한 그림을 찾아 좌표를 출력합니다.
    picPosition = pyautogui.locateOnScreen('pic2.png')
    print(picPosition)

if  picPosition is None:    # pic1, pic2.png 파일과 동일한 그림을 찾지 못했다면 pic3.png 파일과 동일한 그림을 찾아 좌표를 출력합니다.
    picPosition = pyautogui.locateOnScreen('pic3.png')
    print(picPosition)

if  picPosition is None:    # 세 그림을 모두 찾지 못했다면 안내 문구를 출력하고 끝냅니다.
    print("pic1~3.png 그림을 화면에서 찾지 못했습니다. 카카오톡을 열어 두고, 내 화면에서 pic1~3.png를 다시 캡처해 주세요.")
    print("(화면 배율(확대/축소)이나 테마(다크 모드 등)가 캡처할 때와 다르면 찾지 못할 수 있습니다.)")
    sys.exit(1)
