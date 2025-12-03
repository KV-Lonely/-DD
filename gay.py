import sys
import os
import time
import threading
import subprocess
import winsound


# -------------------------------------------------------
# PHÁT NHẠC BẰNG WINSOUND 
# -------------------------------------------------------
def play_music(filename="music.wav"):
    script_dir = os.getcwd()
    file_path = os.path.join(script_dir, filename)

    if not os.path.exists(file_path):
        print(f"[LỖI] Không tìm thấy file nhạc: {file_path}")
        return

    def loop_music():
        while True:
            winsound.PlaySound(file_path, winsound.SND_FILENAME)

    threading.Thread(target=loop_music, daemon=True).start()
    print("[INFO] Đang phát nhạc bằng winsound (loop)")


# -------------------------------------------------------
# HỖ TRỢ MÀU ANSI CHO WINDOWS
# -------------------------------------------------------
try:
    import colorama
    colorama.init()
except:
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "colorama"])
        import colorama
        colorama.init()
    except:
        pass


# -------------------------------------------------------
# HIỆU ỨNG CHỮ
# -------------------------------------------------------
class Mau:
    RESET = '\033[0m'
    TRANG = (255, 255, 255)
    DEN = (50, 50, 50)


def xoa_man_hinh():
    os.system("cls")


def hieu_ung_tung_tu_ro_dan(line, char_speed=0.07, word_delay=0.25, fade_steps=6):
    words = line.split()
    displayed = ""

    for w in words:
        for step in range(1, fade_steps + 1):
            intensity = int(255 * (fade_steps - step + 1) / fade_steps)
            temp = displayed + f"\033[38;2;{intensity};{intensity};{intensity}m{w}{Mau.RESET} "
            sys.stdout.write("\r" + temp)
            sys.stdout.flush()
            time.sleep(char_speed)

        displayed += f"\033[38;2;255;255;255m{w}{Mau.RESET} "
        sys.stdout.write("\r" + displayed)
        sys.stdout.flush()
        time.sleep(word_delay)

    print()


def hieu_ung_go_chu(line, char_speed=0.05):
    current = ""
    for c in line:
        current += f"\033[38;2;255;255;255m{c}{Mau.RESET}"
        sys.stdout.write("\r" + current)
        sys.stdout.flush()
        time.sleep(char_speed)
    print()


def hieu_ung_laser(line, step_delay=1, laser_width=3):
    length = len(line)

    for pos in range(length + laser_width):
        # Xóa vừa đủ — KHÔNG xóa toàn màn hình (giảm flicker)
        clear_len = length + 3
        sys.stdout.write("\r" + " " * clear_len + "\r")

        temp = ""
        for i, c in enumerate(line):
            # Vùng laser sáng
            if pos - laser_width <= i <= pos:
                temp += f"\033[38;2;255;255;255m{c}{Mau.RESET}"
            # Vùng mờ
            else:
                temp += f"\033[38;2;80;80;80m{c}{Mau.RESET}"

        # In frame
        sys.stdout.write(temp)
        sys.stdout.flush()
        time.sleep(step_delay)

    # In dòng cuối (đẹp – rõ)
    sys.stdout.write("\r" + f"\033[38;2;200;200;200m{line}{Mau.RESET}\n")
    sys.stdout.flush()

# -------------------------------------------------------
# ĐỒNG BỘ LỜI THEO BEAT 
# -------------------------------------------------------
def show_lyrics():

    beat_times = [
        13.6, 17.01, 20.25, 23.55, 26.9,
        45, 46.1, 60.1, 61.15, 62.9, 66.4
    ]

    lyrics_list = [
        "Con tốt mang tên em mà anh lựa chọn bước đi.",
        "Hẹn hò nhưng không yêu, chắc em là kẻ mất trí",
        "Hẹn hò nhưng không yêu, thế yêu định nghĩa là gì?",
        "Chạy về người ngàn bước cớ sao người lại từ khước",
        "Một bước quay lại về phía em.",
        "Em cố trăm lần ",
        "chẳng bằng ai đó 1 phần",
        "Em cố trăm lần ",
        "chẳng bằng ai đó 1 phần",
        "Những khi anh nói anh cần.. ở đâu em cũng chạy đến bên anh.",
        "Mưa gió không ngại, chỉ ngại anh ở bên ai, rồi em phải cố nén lại từng cơn nhói đau trong lòng"
    ]

    effect_order = [2, 1, 1, 2, 2, 0, 0, 0, 0, 2, 2]
    char_speed_list = [0.08, 0.07, 0.07, 0.07, 0.06, 0.04, 0.04, 0.04, 0.04, 0.056, 0.067]

    xoa_man_hinh()
    print("Đang chờ beat để hiển thị lời...\n")

    start = time.time()

    for idx, line in enumerate(lyrics_list):

        target = beat_times[idx]
        while time.time() - start < target:
            time.sleep(0.005)

        effect = effect_order[idx]
        speed  = char_speed_list[idx]

        # CHỈ GỌI HIỆU ỨNG MỘT LẦN
        if effect == 0:
            hieu_ung_tung_tu_ro_dan(line, char_speed=speed)
        elif effect == 1:
            hieu_ung_go_chu(line, char_speed=speed)
        else:
            hieu_ung_laser(line, step_delay=speed)

        # Chỉ xuống dòng, KHÔNG in lại câu
        sys.stdout.write("\n")

    print("\n[END] HIỂN THỊ HOÀN TẤT.\n")

# -------------------------------------------------------
# MAIN
# -------------------------------------------------------
if __name__ == "__main__":
    os.system("color")

    threading.Thread(target=play_music, daemon=True).start()
    time.sleep(0.5)

    show_lyrics()
