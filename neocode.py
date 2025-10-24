import sys
import os
import curses

COLOR_MAP = {
    "black": curses.COLOR_BLACK,
    "white": curses.COLOR_WHITE,
    "red": curses.COLOR_RED,
    "green": curses.COLOR_GREEN,
    "blue": curses.COLOR_BLUE,
    "yellow": curses.COLOR_YELLOW,
    "cyan": curses.COLOR_CYAN,
    "magenta": curses.COLOR_MAGENTA
}

def load_theme(name):
    path = os.path.join("themes", f"{name}.theme")
    try:
        with open(path, "r") as f:
            lines = f.readlines()
        colors = {}
        for line in lines:
            if "=" in line:
                key, value = line.strip().split("=")
                colors[key] = COLOR_MAP.get(value, curses.COLOR_WHITE)
        curses.init_pair(3, colors.get("foreground", curses.COLOR_WHITE), colors.get("background", curses.COLOR_BLACK))
        return curses.color_pair(3)
    except:
        return curses.color_pair(1)

def splash(stdscr, filename, theme_color):
    stdscr.clear()
    h, w = stdscr.getmaxyx()
    for i in range(h):
        stdscr.addstr(i, 0, "~", theme_color)
    center = w // 2 - len("NEOCODE") // 2
    stdscr.addstr(h // 2, center, "NEOCODE", theme_color)
    stdscr.addstr(h - 2, 0, f"Editing: {filename} | Press 'i' to insert, ':q' to quit", theme_color)
    stdscr.refresh()
    stdscr.getch()

def load_file(filename):
    try:
        with open(filename, "r") as f:
            return [line.rstrip("\n") for line in f.readlines()]
    except FileNotFoundError:
        return [""]

def save_file(filename, lines):
    with open(filename, "w") as f:
        f.writelines(line + "\n" for line in lines)

def main(stdscr, filename):
    curses.start_color()
    curses.use_default_colors()
    curses.init_pair(1, curses.COLOR_WHITE, curses.COLOR_BLACK)  # default light
    curses.init_pair(2, curses.COLOR_BLACK, curses.COLOR_WHITE)  # default dark

    theme_color = curses.color_pair(1)
    number_mode = False
    theme = "light"

    curses.curs_set(1)
    lines = load_file(filename)
    splash(stdscr, filename, theme_color)

    mode = "NORMAL"
    cursor_y, cursor_x = 0, 0
    command = ""

    while True:
        theme_color = load_theme(theme)
        stdscr.clear()
        h, w = stdscr.getmaxyx()
        stdscr.addstr(0, 0, f"-- {mode} --  {filename}", theme_color)
        for idx in range(h - 2):
            if idx < len(lines):
                if number_mode:
                    stdscr.addstr(idx + 1, 0, f"{idx+1:>4} {lines[idx]}", theme_color)
                else:
                    stdscr.addstr(idx + 1, 0, lines[idx], theme_color)
            else:
                stdscr.addstr(idx + 1, 0, "~", theme_color)
        if mode == "COMMAND":
            stdscr.addstr(h - 1, 0, ":" + command, theme_color)
        try:
            stdscr.move(cursor_y + 1, cursor_x + (5 if number_mode else 0))
        except:
            pass
        stdscr.refresh()
        key = stdscr.get_wch()

        if mode == "NORMAL":
            if key == "i":
                mode = "INSERT"
            elif key == ":":
                mode = "COMMAND"
                command = ""
            elif key == "KEY_DOWN":
                cursor_y = min(cursor_y + 1, len(lines) - 1)
                cursor_x = min(cursor_x, len(lines[cursor_y]))
            elif key == "KEY_UP":
                cursor_y = max(cursor_y - 1, 0)
                cursor_x = min(cursor_x, len(lines[cursor_y]))
            elif key == "KEY_LEFT":
                cursor_x = max(cursor_x - 1, 0)
            elif key == "KEY_RIGHT":
                cursor_x = min(cursor_x + 1, len(lines[cursor_y]))
        elif mode == "INSERT":
            if key == "\x1b":
                mode = "NORMAL"
            elif key == "\n":
                lines.insert(cursor_y + 1, "")
                cursor_y += 1
                cursor_x = 0
            elif key == "\x08" or key == "\x7f":
                if cursor_x > 0:
                    lines[cursor_y] = lines[cursor_y][:cursor_x - 1] + lines[cursor_y][cursor_x:]
                    cursor_x -= 1
            elif isinstance(key, str):
                lines[cursor_y] = lines[cursor_y][:cursor_x] + key + lines[cursor_y][cursor_x:]
                cursor_x += 1
        elif mode == "COMMAND":
            if key == "\n":
                if command == "w":
                    save_file(filename, lines)
                elif command == "q":
                    break
                elif command.startswith("e "):
                    new_file = command[2:].strip()
                    filename = new_file
                    lines = load_file(filename)
                    cursor_y, cursor_x = 0, 0
                elif command == "set number":
                    number_mode = True
                elif command == "set nonumber":
                    number_mode = False
                elif command.startswith("theme "):
                    theme = command.split()[1]
                mode = "NORMAL"
            elif key == "\x1b":
                mode = "NORMAL"
            elif isinstance(key, str):
                command += key

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Kullanım: python neocode.py <dosya>")
    else:
        curses.wrapper(lambda stdscr: main(stdscr, sys.argv[1]))


