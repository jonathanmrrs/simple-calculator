import customtkinter as ctk
from pathlib import Path
from PIL import Image
from customtkinter import CTkImage

BASE_DIR = Path(__file__).parent
FONT = "SF Display"
FONT_TEXTL = (FONT, 24, "bold")
FONT_STD = (FONT, 19, "normal")
BUTTON_SIZE_STD = (72, 56)
arrangement = {"1": (0, 0), "2": (0, 1), "3": (0, 2), "4": (1, 0), "5": (1, 1), "6": (1, 2), "7": (2, 0), "8": (2, 1), "9": (2, 2)}
operatoren = {"+":"+", "-":"-", "·":"*","÷":"/"}
additional_buttons = {"(": "(", ")": ")", "AC": "%rm%"}

ctk.set_default_color_theme(str(BASE_DIR / "orange.json"))
root = ctk.CTk()
root.title("Simple Calculator")
root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
ctk.set_appearance_mode("Dark")
root.minsize(400,400)

textvar = ctk.StringVar(root, "")

btn1to0frame = ctk.CTkFrame(root)
opcol = ctk.CTkFrame(root, width= 60, height= 240)
textlineframe = ctk.CTkFrame(root, width= 240, height= 60)
textlineframe.columnconfigure(0, weight=1)
textlineframe.rowconfigure(0, weight=1)
additional_row = ctk.CTkFrame(root, width= 60, height= 60)

textlineframe.pack(side="top", fill="x", padx=5, pady=5)

opcol.pack(side="right", fill="x", padx=5, pady=5, anchor="nw")
additional_row.pack(side="top", padx=5, pady=5, anchor="nw")
btn1to0frame.pack(side= "top", padx=5, pady=5, anchor="sw")

def update_textline(content: str=""):
    global textvar
    textvar.set(textvar.get() + content)

def textline_backspace():
    global textvar
    textvar.set(textvar.get()[:-1])

def exec_statement():
    global textvar
    raw = str(textvar.get())
    raw = raw.replace(" ", "")
    raw = raw.replace(",", ".")
    try:
        evaled = str(eval(raw))
    except:
        evaled = "Error"
    evaled = evaled.replace(".", ",")
    textvar.set(evaled)

eqbtn = ctk.CTkButton(textlineframe, text="=", command=exec_statement, width=int(BUTTON_SIZE_STD[0]*1.5), height=BUTTON_SIZE_STD[1], font=FONT_STD)
eqbtn.pack(side="right", padx=5, pady=5)

textline = ctk.CTkEntry(textlineframe, textvariable=textvar, font=FONT_TEXTL, justify="right")
textline.pack(side="top", padx=5, pady=5, expand=True, fill="both")

btns1to9 = []
for i in arrangement.keys():
    btn = ctk.CTkButton(btn1to0frame, text=str(i), width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda x=i: update_textline(content=x), font=FONT_STD)
    btn.grid(row=arrangement[str(i)][0], column=arrangement[str(i)][1], padx=5, pady=5)
    btns1to9.append(btn)

btn_comma = ctk.CTkButton(btn1to0frame, text=",", width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda: update_textline(content=","), font=FONT_STD)
btn_comma.grid(row=3, column=0, padx=5, pady=5)

btn_zero = ctk.CTkButton(btn1to0frame, text="0", width=BUTTON_SIZE_STD[0]*2+15, height=BUTTON_SIZE_STD[1], command=lambda: update_textline(content="0"), font=FONT_STD)
btn_zero.grid(row=3, column=1, columnspan=2, padx=5, pady=5)

delete_icon = Image.open(BASE_DIR / "assets" /"backspace.png")
delete_icon_darkmode = Image.open(BASE_DIR / "assets" /"backspace_darkmode.png")
ctk_delete_icon = CTkImage(delete_icon, delete_icon_darkmode, (19, 19))
btn_delete = ctk.CTkButton(opcol, text="", image=ctk_delete_icon, width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda: textline_backspace(), font=FONT_STD)
btn_delete.pack(padx=5, pady=5)

for i in additional_buttons.keys():
    btn = ctk.CTkButton(additional_row, text=i, width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda x=additional_buttons[i]: update_textline(content=x), font=FONT_STD)
    btn.pack(side="right", padx=5, pady=5)

opcolbtns = []
for i in operatoren.keys():
    btn = ctk.CTkButton(opcol, text=i, width=BUTTON_SIZE_STD[0], height=BUTTON_SIZE_STD[1], command=lambda x=operatoren[i]: update_textline(content=x), font=FONT_STD)
    btn.pack(padx=5, pady=5)
    opcolbtns.append(btn)

root.mainloop()

"""in1 = input("Input 1: ")
op: str = input("Operator: ")
in2 = input("Input 2: ")
print("Ergebnis:", eval(in1 + op + in2))"""
