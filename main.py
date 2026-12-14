import customtkinter as ctk
from pathlib import Path
from PIL import Image
from tkinter import INSERT as CURSORPOSITION

BASE_DIR = Path(__file__).parent
FONT_DIR = BASE_DIR / "assets" / "fonts"
THEME_FILE = BASE_DIR / "assets" / "theme" / "orange.json"
FONT_NORMAL = "JetBrains Mono Medium"
FONT_BOLD = "JetBrains Mono ExtraBold"
FONT_TEXTL = (FONT_BOLD, 28, "bold")
FONT_STD = (FONT_NORMAL, 24, "normal")
BUTTON_SIZE_STD = (72, 56)
CORNER_RADIUS = 12

CLR_PRIMARY = "#E58A12"
CLR_PRIMARY_hover = "#663D0A"
CLR_SECONDARY = "transparent"
CLR_blue = "#8D8AF8"
CLR_blue_hover = "#3D3D66"
CLR_pink = "#E9118E"
CLR_pink_hover = "#660A3D"

CLR_TXT_STD = "#000"

show_evaled = False
idxcnt = 0
idxrn = "00000"
history = {}

arrangement = {"1": (0, 0), "2": (0, 1), "3": (0, 2), "4": (1, 0), "5": (1, 1), "6": (1, 2), "7": (2, 0), "8": (2, 1), "9": (2, 2)}
operatoren = {"+":"+", "-":"-", "·":"*","÷":"/"}
additional_buttons = {"(": "(", ")": ")", "AC": "%rm%"}

ctk.set_default_color_theme(str(THEME_FILE))
root = ctk.CTk()
root.title("Simple Calculator")
root.iconbitmap(str(BASE_DIR / "assets" / "favicon.ico"))
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
ctk.set_appearance_mode("Dark")
root.minsize(350,420)
root.withdraw()
root.after(20, root.deiconify)

fm = ctk.FontManager()
fm.load_font(str(FONT_DIR / "JetBrainsMono-ExtraBold.ttf"))
fm.load_font(str(FONT_DIR / "JetBrainsMono-Medium.ttf"))

textvar = ctk.StringVar(root, "")

btn1to0frame = ctk.CTkFrame(root, corner_radius=CORNER_RADIUS, fg_color=CLR_SECONDARY)
opcol = ctk.CTkFrame(root, width= 60, height= 240, corner_radius=CORNER_RADIUS, fg_color=CLR_SECONDARY)
opcol.rowconfigure(0, weight=1)
textlineframe = ctk.CTkFrame(root, width= 240, height= 60, corner_radius=CORNER_RADIUS, fg_color=CLR_SECONDARY)
textlineframe.columnconfigure([0, 1], weight=1)
textlineframe.rowconfigure(0, weight=1)
additional_row = ctk.CTkFrame(root, width= 60, height= 60, corner_radius=CORNER_RADIUS, fg_color=CLR_SECONDARY)
delframe = ctk.CTkFrame(root, height= BUTTON_SIZE_STD[1]+10, corner_radius=CORNER_RADIUS, fg_color=CLR_SECONDARY)

textlineframe.grid(row=0, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
additional_row.grid(row=1, column=0, padx=5, pady=5, sticky="ew")
delframe.grid(row=1, column=1, padx=5, pady=5)
opcol.grid(row=2, column=1, padx=5, pady=5, sticky="ew")
btn1to0frame.grid(row=2, column=0, padx=5, pady=5, sticky="ew")

def update_textline(content: str=""):
    global textvar
    textline.focus_set()
    if textvar.get() != "Error":
        match content.lower():
            case "%rm%":
                textvar.set("")
            case _:
                textline.insert(textline.index(CURSORPOSITION), content)
                #textvar.set(textvar.get() + content)
    else:
        textvar.set(content)
    check_for_error()
    #textline.icursor("end")

def check_for_error():
    global show_evaled
    content = str(textvar.get())
    if "Error" in content and content != "Error":
        textvar.set(content[5:])
    elif show_evaled:
        textvar.set(content[-1])
    show_evaled = False

def history_add(content: str | bool = False):
    global idxrn, idxcnt
    if not content:
        return
    idxcnt += 1
    idxrn = f"{idxcnt:05d}"
    history[idxrn] = content

def history_get(action: str):
    global idxrn
    sorted(history)
    index = list(history).index(idxrn)
    content = ""
    match action:
        case "up":
            content = list(history.values())[index-1]
            idxrn = list(history.keys())[index-1]
        case "down":
            content = list(history.values())[index+1]
            idxrn = list(history.keys())[index+1]
    if content != "":
        textvar.set(content)
        textline.icursor("end")


def textline_backspace():
    global textvar
    textvar.set(textvar.get()[:-1])

def exec_statement():
    global textvar, show_evaled
    raw = str(textvar.get())
    raw = raw.replace(",", ".").rstrip("+").rstrip("-").strip("*").strip("/").lstrip("0")
    try:
        match raw:
            case "":
                evaled = ""
            case " ":
                evaled = ""
            case "%light":
                ctk.set_appearance_mode("Light")
                evaled = ""
            case "%dark":
                ctk.set_appearance_mode("Dark")
                evaled = ""
            case _:
                evaled = str(eval(raw))
    except Exception as e:
        evaled = "Error"
    evaled = evaled.replace(".", ",")
    history_add(evaled)
    textvar.set(evaled)
    show_evaled = True
    textline.icursor("end")

eqbtn = ctk.CTkButton(textlineframe, text="=", command=exec_statement, width=int(BUTTON_SIZE_STD[0]), height=BUTTON_SIZE_STD[1], font=FONT_STD, corner_radius=CORNER_RADIUS, fg_color=CLR_pink, hover_color=CLR_pink_hover)
eqbtn.grid(row=0, column=2, padx=5, pady=5)

textline = ctk.CTkEntry(textlineframe, textvariable=textvar, font=FONT_TEXTL, justify="right", corner_radius=CORNER_RADIUS, width=BUTTON_SIZE_STD[0]*3+15)
textline.grid(row=0, column=0, padx=5, pady=5, sticky="nsew")
textline.after(80, lambda: textline.focus_set())
textline.bind("<Return>", lambda e: exec_statement())
textline.bind("<FocusOut>", lambda e: textline.focus_set())
textline.bind("<KeyRelease>", lambda e: check_for_error())
textline.bind("<Up>", lambda e: history_get("up"))
textline.bind("<Down>", lambda e: history_get("down"))

btns1to9 = []
for i in arrangement.keys():
    btn = ctk.CTkButton(btn1to0frame, text=str(i), width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda x=i: update_textline(content=x), font=FONT_STD, corner_radius=CORNER_RADIUS, fg_color=CLR_PRIMARY, hover_color=CLR_PRIMARY_hover)
    btn.grid(row=arrangement[str(i)][0], column=arrangement[str(i)][1], padx=5, pady=5)
    btns1to9.append(btn)

btn_comma = ctk.CTkButton(btn1to0frame, text=",", width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda: update_textline(content=","), font=FONT_STD, corner_radius=CORNER_RADIUS, fg_color=CLR_PRIMARY, hover_color=CLR_PRIMARY_hover)
btn_comma.grid(row=3, column=0, padx=5, pady=5)

btn_zero = ctk.CTkButton(btn1to0frame, text="0", width=BUTTON_SIZE_STD[0]*2+15, height=BUTTON_SIZE_STD[1], command=lambda: update_textline(content="0"), font=FONT_STD, corner_radius=CORNER_RADIUS, fg_color=CLR_PRIMARY, hover_color=CLR_PRIMARY_hover)
btn_zero.grid(row=3, column=1, columnspan=2, padx=5, pady=5)

delete_icon = Image.open(BASE_DIR / "assets" /"backspace.png")
ctk_delete_icon = ctk.CTkImage(delete_icon, size = (28, 28))
btn_delete = ctk.CTkButton(delframe, text="", image=ctk_delete_icon, width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda: textline_backspace(), font=FONT_STD, corner_radius=CORNER_RADIUS, fg_color=CLR_pink, hover_color=CLR_pink_hover)
btn_delete.pack(padx=5, pady=5)

for count, i in enumerate(additional_buttons.keys()):
    btn = ctk.CTkButton(additional_row, text=i, width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda x=additional_buttons[i]: update_textline(content=x), font=FONT_STD, corner_radius=CORNER_RADIUS, fg_color=CLR_blue, hover_color=CLR_blue_hover)
    btn.grid(row=0, column=count, padx=5, pady=5)

opcolbtns = []
for i in operatoren.keys():
    btn = ctk.CTkButton(opcol, text=i, width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda x=operatoren[i]: update_textline(content=x), font=FONT_STD, corner_radius=CORNER_RADIUS, fg_color=CLR_blue, hover_color=CLR_blue_hover)
    btn.pack(padx=5, pady=5)
    opcolbtns.append(btn)
root.mainloop()