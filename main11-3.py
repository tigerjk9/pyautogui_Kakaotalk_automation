import pyautogui
import pyperclip
import time
import threading  #threding 라이브러리를 사용합니다.
import os
import sys

# 최신 pyautogui는 그림을 찾지 못하면 None을 돌려주지 않고 예외(ImageNotFoundException)를 일으켜 프로그램이 바로 멈춥니다.
# 아래처럼 pic1 → pic2 → pic3 순서로 찾을 수 있도록, 예전처럼 None을 돌려주게 설정합니다.
if hasattr(pyautogui, "useImageNotFoundException"):
    try:
        pyautogui.useImageNotFoundException(False)
    except pyautogui.PyAutoGUIException:  # 화면 캡처에 쓰는 Pillow가 없으면 여기서 알려 줍니다.
        sys.exit("Pillow가 설치되어 있지 않습니다. pip install -r requirements.txt 로 설치해 주세요.")

# 메시지를 보낼 횟수입니다. 0으로 바꾸면 멈출 때까지 계속 보냅니다(원래 예제의 동작).
# 중간에 멈추려면 Ctrl+C를 누르거나, 마우스를 화면 구석(모서리)으로 옮기세요.
MAX_SEND = 5

# 붙여넣기 단축키: 맥(macOS)은 command+v, 윈도우·리눅스는 ctrl+v 입니다.
PASTE_KEY = 'command' if sys.platform == 'darwin' else 'ctrl'

#경로를 .py파일의 실행경로로 이동, 현재 경로로 이동
os.chdir(os.path.dirname(os.path.abspath(__file__)))

send_count = 0                # 지금까지 보낸 횟수
exit_code = 0                 # 프로그램이 끝날 때 돌려줄 값 (그림을 못 찾으면 1)
stop_event = threading.Event()  # 멈춤 신호. set() 되면 더 이상 보내지 않고 프로그램이 끝납니다.

def send_mesaage():  # 카카오톡에서 메시지를 보내는 코드를 send_message 함수로 만들었습니다. (함수 이름의 mesaage 오타는 원래 예제 그대로 둡니다.)
    global send_count, exit_code
    if stop_event.is_set():
        return

    try:
        picPosition = pyautogui.locateOnScreen('pic1.png')
        print(picPosition)

        if  picPosition is None:
            picPosition = pyautogui.locateOnScreen('pic2.png')
            print(picPosition)

        if  picPosition is None:
            picPosition = pyautogui.locateOnScreen('pic3.png')
            print(picPosition)

        if  picPosition is None:  # 세 그림을 모두 찾지 못했다면 엉뚱한 곳에 입력하지 않도록 보내기를 멈춥니다.
            print("pic1~3.png 그림을 화면에서 찾지 못해서 보내기를 멈춥니다. 카카오톡을 열어 두고, 내 화면에서 pic1~3.png를 다시 캡처해 주세요.")
            print("(화면 배율(확대/축소)이나 테마(다크 모드 등)가 캡처할 때와 다르면 찾지 못할 수 있습니다.)")
            exit_code = 1
            stop_event.set()
            return

        clickPosition = pyautogui.center(picPosition)
        pyautogui.doubleClick(clickPosition)
        time.sleep(2.0)  # 채팅방 창이 열릴 때까지 2초 기다립니다. (창이 늦게 열리면 글자가 목록 창에 입력될 수 있습니다.)

        pyperclip.copy("이 메세지는 자동으로 보내는 메세지 입니다~~") 
        pyautogui.hotkey(PASTE_KEY, "v")
        time.sleep(1.0)

        pyautogui.write(["enter"])
        time.sleep(1.0)

        pyautogui.write(["escape"])
        time.sleep(1.0)
    except pyautogui.FailSafeException:  # 마우스를 화면 구석으로 옮기면 pyautogui가 이 예외를 일으킵니다.
        print("마우스가 화면 구석으로 옮겨져서(FAILSAFE) 프로그램을 멈춥니다.")
        stop_event.set()
        return
    except Exception:  # 그 밖의 오류가 나면 오류 내용을 보여 주고 프로그램을 끝냅니다. (멈춘 채로 계속 기다리지 않도록)
        exit_code = 1
        stop_event.set()
        raise

    send_count += 1
    print(f"보냄 ({send_count}/{MAX_SEND})" if MAX_SEND else f"보냄 ({send_count})")
    if MAX_SEND and send_count >= MAX_SEND:
        print(f"정해진 횟수({MAX_SEND}번)를 모두 보내서 끝냅니다.")
        stop_event.set()
        return

    # 보내기를 마친 뒤에 다음 타이머를 겁니다. daemon=True 이면 프로그램이 끝날 때 타이머도 함께 끝납니다.
    timer = threading.Timer(10, send_mesaage)
    timer.daemon = True
    timer.start()

try:
    send_mesaage()  # send_message 함수를 처음 한번 실행합니다. 이후에는 threading.Timer에 의해 10초마다 불러지게 됩니다.
    while not stop_event.is_set():  # 멈춤 신호가 올 때까지 기다립니다. (여기서 기다려야 Ctrl+C로 멈출 수 있습니다.)
        time.sleep(0.5)
except KeyboardInterrupt:
    stop_event.set()
    print("Ctrl+C를 눌러서 보내기를 멈췄습니다.")

sys.exit(exit_code)
