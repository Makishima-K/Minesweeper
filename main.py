import random

import tkinter as tk

def randomMapFill(height,width,countMine):
    StartGameMap = []
    for i in range(countMine):
        StartGameMap.append('M')
    for i in range(width*height-countMine):
        StartGameMap.append('?')

    random.shuffle(StartGameMap)
    return StartGameMap

def noMarkMapFill(StartGameMap):
    GameMap = []
    RowMap = []
    a = 0
    for i in StartGameMap:

        a+=1
        RowMap.append(i)
        if a == width:
            a=0
            GameMap.append(RowMap)
            RowMap = []
    return GameMap



def checkmine(y,x,GameMap):

    a = 0
    if GameMap[y][x] == 'M':
        return

    for i in range(3):
        for j in range(3):
            if (i == 1 and j == 1):
                continue
            if (y + i-1 >= height) or (x + j-1 >= width) or (y + i-1 < 0) or (x + j-1 < 0):
                continue
            if GameMap[y + i-1][x + j-1] == 'M':
                a+=1        
    GameMap[y][x] = a

def fillMap(height,width, GameMap):
    for i in range(height):
        for j in  range(width):
            checkmine(i,j,GameMap)
        
    return GameMap






def print_game_map(GameMap):
    height = len(GameMap)
    width = len(GameMap[0]) if height > 0 else 0
    b = 0  # счётчик для 'M'
    
    for m, i in enumerate(range(height), 1):
        print(m, end=' ')
        for j in range(width):
            print(GameMap[i][j], end='')
            if GameMap[i][j] == 'M':
                b += 1
        print()
    
    return b  # возвращаем количество 'M'



def creat_map(height,width,countMine):
    StartGameMap = randomMapFill(height,width,countMine)
    GameMap = noMarkMapFill(StartGameMap)
    GameMap = fillMap(height,width,GameMap)
    print('-----------------------')
    print_game_map(GameMap)
    return GameMap
# tk.Button(window, command=lambda: checkCell(i,j), text='D', bg=color_functions, relief=button_relief, bd=border_size, font=font_size, fg=text_color, activebackground=btn_active_color)

countMine = 10
width = 9
height = 9


# === КОНСТАНТЫ СТИЛЯ ===
BG_COLOR = "#bdbdbd"
BTN_COLOR = "#d3d3d3"
BTN_ACTIVE_COLOR = "#aeefff"
TEXT_COLOR = "#000000"
FONT_SIZE = ("Arial", 14, "bold")
BORDER_SIZE = 2
BUTTON_RELIEF = "raised"
ENTRY_BG = "#f5f5f5"

# === ФУНКЦИИ ===
def set_difficulty(level):
    global countMine,width,height
    """Обработка выбора сложности."""
    if level == "easy":
        countMine = 10
        width = 9
        height = 9
    elif level == "medium":
        countMine = 40
        width = 16
        height = 16

    elif level == "hard":
        countMine = 99
        width = 30
        height = 16


    # тут можно вызвать твою игру: start_game(config["width"], config["height"], config["mines"])
    window.destroy()

def set_custom():
    global countMine,width,height
    """Обработка пользовательского ввода."""
    try:
        w = int(entry_width.get())
        h = int(entry_height.get())
        m = int(entry_mines.get())

        countMine = int(entry_mines.get())
        width = int(entry_width.get())
        height = int(entry_height.get())
        if w <= 0 or h <= 0 or m <= 0 or m >= w*h:
            raise ValueError
        print(f"Кастом: width={w}, height={h}, mines={m}")
        # тут можно вызвать твою игру: start_game(w, h, m)
        window.destroy()
    except ValueError:
        print("Некорректные значения!")

# === СОЗДАНИЕ ОКНА ===
window = tk.Tk()
window.title("Choose Difficult")
window.configure(bg=BG_COLOR)
window.geometry("400x200")
window.resizable(False, False)

# === ПЕРВЫЙ РЯД — стандартные сложности ===
btn_easy = tk.Button(window, text="Easy", bg=BTN_COLOR, font=FONT_SIZE,
                     relief=BUTTON_RELIEF, bd=BORDER_SIZE, activebackground=BTN_ACTIVE_COLOR,
                     fg=TEXT_COLOR, command=lambda: set_difficulty("easy"))
btn_easy.place(x=30, y=30, width=100, height=40)

btn_medium = tk.Button(window, text="Medium", bg=BTN_COLOR, font=FONT_SIZE,
                       relief=BUTTON_RELIEF, bd=BORDER_SIZE, activebackground=BTN_ACTIVE_COLOR,
                       fg=TEXT_COLOR, command=lambda: set_difficulty("medium"))
btn_medium.place(x=150, y=30, width=100, height=40)

btn_hard = tk.Button(window, text="Hard", bg=BTN_COLOR, font=FONT_SIZE,
                     relief=BUTTON_RELIEF, bd=BORDER_SIZE, activebackground=BTN_ACTIVE_COLOR,
                     fg=TEXT_COLOR, command=lambda: set_difficulty("hard"))
btn_hard.place(x=270, y=30, width=100, height=40)

# === ВТОРОЙ РЯД — кастомный ввод ===
entry_width = tk.Entry(window, bg=ENTRY_BG, font=FONT_SIZE, justify='center')
entry_height = tk.Entry(window, bg=ENTRY_BG, font=FONT_SIZE, justify='center')
entry_mines = tk.Entry(window, bg=ENTRY_BG, font=FONT_SIZE, justify='center')

entry_width.place(x=30, y=100, width=80, height=35)
entry_height.place(x=130, y=100, width=80, height=35)
entry_mines.place(x=230, y=100, width=80, height=35)

btn_custom = tk.Button(window, text="Custom", bg=BTN_COLOR, font=FONT_SIZE,
                       relief=BUTTON_RELIEF, bd=BORDER_SIZE, activebackground=BTN_ACTIVE_COLOR,
                       fg=TEXT_COLOR, command=set_custom)
btn_custom.place(x=320, y=100, width=70, height=35)

# === ПОДПИСИ ДЛЯ ПОЛЕЙ ===
tk.Label(window, text="W", bg=BG_COLOR, font=("Arial", 10, "bold")).place(x=60, y=140)
tk.Label(window, text="H", bg=BG_COLOR, font=("Arial", 10, "bold")).place(x=160, y=140)
tk.Label(window, text="M", bg=BG_COLOR, font=("Arial", 10, "bold")).place(x=260, y=140)

# === ЗАПУСК ===
window.mainloop()

# === ДАННЫЕ ===
flags = []

firstClick = True


# === КОНСТАНТЫ ===

cellSize = 50
topPanelHeight = 60  # высота верхней панели

# Цвета и стили
BG_COLOR = "#bdbdbd"
BTN_COLOR = "#d3d3d3"
BTN_ACTIVE_COLOR = "#aeefff"
TEXT_COLOR = "#000000"
EXPLOSIONS_COLOR = "#ff4444"
MINE_COLOR = "#ffd344"

BUTTON_RELIEF = "raised"
BORDER_SIZE = 2
FONT_SIZE = ("Arial", 14, "bold")

# === СОЗДАНИЕ ОКНА ===
window = tk.Tk()
window.title("Сапёр")
window.configure(bg=BG_COLOR)
window.resizable(False, False)

# Размер окна (учитываем верхнюю панель)
window.geometry(f"{width * cellSize}x{height * cellSize + topPanelHeight}")

# === ФУНКЦИИ ===

def clearCell2(event, i, j):
    if buttons[i][j]['state'] == 'disabled':
        clearCell(i,j)
    checkWin()
    


def updateMineCounter():
    """Обновляет текст счётчика мин."""
    remaining = countMine - len(flags)
    mine_counter.config(text=f"💣 {remaining}")

def restartGame():
    global GameMap,firstClick,window,buttons
    """Перезапуск игры (пока просто очистка поля)."""
    
    for i in range(height):
        for j in range(width):
            buttons[i][j].config(text='', state='normal', bg=BTN_COLOR)
            restart_button.config(text= '😊')
    firstClick = True
    flags.clear()
    buttons.clear()
    buttons = create_buttons(window)
    updateMineCounter()

def clearCell(i,j):
    global GameMap,flags

    g = 0
    pp = []
    y =i
    x = j
    for a in range(3):
        for b in range(3):
            if (a == 1 and b == 1):
                continue
            if (y + a - 1 >= height) or (x + b - 1 >= width) or (y + a - 1 < 0) or (x + b - 1 < 0):
                continue
            if [y + a - 1,x + b - 1] in flags:
                g+=1
                continue
            pp.append([y + a - 1,x + b - 1])



    if GameMap[i][j] == g:
        
        for f in pp:

            checkCell(f[0], f[1])


        
 


def fail(i,j):
    global GameMap
    
    restart_button.config(text= '😖')
    for a in range(height):
        for b in  range(width):
            if GameMap[a][b] == 'M':
                buttons[a][b].config(text='💣', state='disabled', bg=MINE_COLOR)
            else:
                buttons[a][b].config(text=str(GameMap[a][b]), state='disabled', bg=BTN_ACTIVE_COLOR)


    buttons[i][j].config(bg=EXPLOSIONS_COLOR, state='disabled',text='💥')
    

#💣
def checkCell(i, j):
    global firstClick,GameMap
    checkWin()

    if firstClick:
        firstClick = False
        while True:
            GameMap = creat_map(height,width,countMine)
            if GameMap[i][j] == 'M':
                continue
            break
            
    if GameMap[i][j] == 'M':
        fail(i,j)
        
    elif GameMap[i][j] == 0:
        buttons[i][j].config(text=str(GameMap[i][j]), state='disabled', bg=BTN_ACTIVE_COLOR)
        loop = [[i, j]]
        while loop:
            y, x = loop.pop(0)
            for a in range(3):
                for b in range(3):
                    if (a == 1 and b == 1):
                        continue
                    if (y + a - 1 >= height) or (x + b - 1 >= width) or (y + a - 1 < 0) or (x + b - 1 < 0):
                        continue
                    buttons[y + a - 1][x + b - 1].config(
                        text=str(GameMap[y + a - 1][x + b - 1]),
                        bg=BTN_ACTIVE_COLOR,command=lambda i=y + a - 1, j=x + b - 1: clearCell(i, j), state='disabled'
                    )
                    if GameMap[y + a - 1][x + b - 1] == 0:
                        GameMap[y + a - 1][x + b - 1] = '0'
                        loop.append([y + a - 1, x + b - 1])
    else:
        buttons[i][j].config(text=str(GameMap[i][j]), bg=BTN_ACTIVE_COLOR,command=lambda i=i, j=j: clearCell(i, j), state='disabled')
# 😖
def flagCell(event, i, j,GameMap):
    """ПКМ — установка/снятие флага."""
    if buttons[i][j]['state'] == 'normal':
        if [i, j] in flags:
            flags.remove([i, j])
            buttons[i][j].config(text='',
                    command=lambda i=i, j=j: checkCell(i, j))
        else:
            flags.append([i, j])
            buttons[i][j].config(text='🚩', 
                    command=lambda i=i, j=j: printPass(i, j))
        checkWin()
        updateMineCounter()

def printPass(i, j):
    pass
   



# === СОЗДАНИЕ ВЕРХНЕЙ ПАНЕЛИ ===
mine_counter = tk.Label(
    window,
    text=f"💣 {countMine}",
    font=("Arial", 18, "bold"),
    bg=BG_COLOR,
    fg="black"
)
mine_counter.place(x=10, y=10)

restart_button = tk.Button(
    window,
    text="😊",
    font=("Arial", 18, "bold"),
    bg=BTN_COLOR,
    activebackground=BTN_ACTIVE_COLOR,
    relief="raised",
    bd=BORDER_SIZE,
    command=restartGame
)
restart_button.place(
    x=(width * cellSize) // 2 - 25,
    y=5,
    width=50,
    height=50
)


def checkWin():
    opened = sum(1 for row in buttons for btn in row if str(btn['state']) == 'disabled')
    #print(opened)
    if opened == width * height - countMine:
        restart_button.config(text='😎')
        for row in buttons:
            for btn in row:
                btn.config(state='disabled')



def create_buttons(window):
    """Создаёт сетку кнопок для игрового поля и возвращает список buttons."""
    buttons = []
    for i in range(height):
        row = []
        for j in range(width):
            btn = tk.Button(
                window,
                text='',
                bg=BTN_COLOR,
                relief=BUTTON_RELIEF,
                bd=BORDER_SIZE,
                font=FONT_SIZE,
                fg=TEXT_COLOR,
                activebackground=BTN_ACTIVE_COLOR,
                command=lambda i=i, j=j: checkCell(i, j)
            )
            btn.place(
                x=j * cellSize,
                y=i * cellSize + topPanelHeight,
                width=cellSize,
                height=cellSize
            )
            btn.bind("<Button-3>", lambda event, i=i, j=j: flagCell(event, i, j,GameMap))
            btn.bind("<Button-1>", lambda event, i=i, j=j: clearCell2(event, i, j))
            row.append(btn)
        buttons.append(row)
    return buttons


buttons = create_buttons(window)

updateMineCounter()

# === ЗАПУСК ===
window.mainloop()
