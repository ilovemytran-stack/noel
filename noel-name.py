import os
import random
import sys
import time

os.system("")  # bật hỗ trợ màu ANSI trên Windows
sys.stdout.reconfigure(encoding="utf-8")

RESET = "\033[0m"
GREEN = "\033[92m"
YELLOW = "\033[93m"
BROWN = "\033[33m"
LIGHTS = ["\033[91m", "\033[93m", "\033[96m", "\033[95m", "\033[97m"]  # đỏ, vàng, xanh lơ, tím, trắng


def paint(text, color):
    return color + text + RESET


def make_lines(name):
    """Tạo cây thông: mỗi dòng là một list các 'mảnh' để in lần lượt."""
    n = len(name)
    pad = lambda w: " " * ((n + 2 - w) // 2)  # căn giữa theo độ rộng w

    # Ngôi sao trên đỉnh
    lines = [[pad(2), paint("⭐", YELLOW)]]

    # Tán cây: hàng i gồm i chữ cái đầu của tên, kẹp giữa hai dấu *
    for i in range(1, n + 1):
        row = [pad(i + 2), paint("*", YELLOW)]
        for ch in name[:i]:
            # Thỉnh thoảng một chữ cái biến thành bóng đèn màu ngẫu nhiên
            is_light = ch != " " and random.random() < 0.15
            row.append(paint(ch, random.choice(LIGHTS) if is_light else GREEN))
        row.append(paint("*", YELLOW))
        lines.append(row)

    # Thân cây
    for _ in range(3):
        lines.append([pad(5), paint("[@@@]", BROWN)])

    # Lời chúc
    msg = f"Giáng sinh vui vẻ, {name}!"
    lines.append([])
    lines.append([" " * max(0, (n + 2 - len(msg)) // 2), paint(msg, YELLOW)])
    return lines


def draw(lines, delay=0.0):
    for line in lines:
        for piece in line:
            print(piece, end="", flush=True)
            if delay:
                time.sleep(delay)
        print()


def main():
    name = input("Nhập tên của bạn: ").strip() or "Noel"

    # Vẽ cây từ từ lần đầu
    first = make_lines(name)
    draw(first, delay=0.02)

    # Sau đó cho đèn nhấp nháy (Ctrl+C để dừng)
    try:
        for _ in range(30):
            time.sleep(0.4)
            lines = make_lines(name)
            print(f"\033[{len(lines)}A", end="")  # đưa con trỏ lên đầu cây
            draw(lines)
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
