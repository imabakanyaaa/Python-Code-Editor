from tkinter import *
from tkinter import messagebox
from tkinter import filedialog
import ctypes
import re
import os


currentFileName = "untitled"
productName = "CodeEditor"
version = "1.0.0"
savedFlagTextUnsaved = "*"
savedFlagTextSaved = ""
savedFlagText = ""
savedFlag = False
titleText = "%s %s - %s %s" % (productName, version, currentFileName, savedFlagText)

def updateTitle():
    global savedFlagText, savedFlag
    savedFlagText = savedFlagTextSaved if savedFlag else savedFlagTextUnsaved
    newtitleText = "%s %s - %s %s" % (productName, version, currentFileName, savedFlagText)
    root.title(newtitleText)

if savedFlag:
    savedFlagText = savedFlagTextSaved
else:
    savedFlagText = savedFlagTextUnsaved



def saveFile(FileName):
    with open(FileName, 'w', encoding='utf-8') as f:
        f.write(editArea.get('1.0', END))

def openFile():
    global currentFileName
    filepath=filedialog.askopenfilename(title="Select the file.", initialdir=os.getcwd(), filetypes=(("All files", "*.*"),))
    if filepath:
        filename = os.path.basename(filepath)
        currentFileName = filename
        return filepath

def openLoadMenu():
    global savedFlag, currentFileName
    file = openFile()
    answer = messagebox.askyesno("File opening", "Are you sure you want to open that file?")
    if answer:
        with open(file, 'r', encoding='utf-8') as f:
            currentFileName = os.path.basename(file)
            savedFlag = False
            updateTitle()
            editArea.delete('1.0', END)
            editArea.insert('1.0', f.read())


def changes(event=None):
    global prevText, savedFlag
    if editArea.get('1.0', END) == prevText:
        return
    for tag in editArea.tag_names():
        editArea.tag_remove(tag, '1.0', 'end')
    i=0
    for pattern, color in expressionsPython:
        for start, end in search_re(pattern, editArea.get('1.0', END)):
            editArea.tag_add(f'{i}', start, end)
            editArea.tag_config(f'{i}', foreground=color)
            i += 1
    prevText = editArea.get('1.0', END)
    savedFlag = False
    updateTitle()

def search_re(pattern, text):
    matches = []
    text = text.splitlines()
    for i, line in enumerate(text):
        for match in re.finditer(pattern, line):
            matches.append((f"{i+1}.{match.start()}", f"{i+1}.{match.end()}"))
    return matches

def rgb(rgb):
    return "#%02x%02x%02x" % rgb

def openSaveMenu():
    global currentFileName, savedFlag
    savename = filedialog.asksaveasfilename(initialfile=currentFileName, filetypes=[("All Files", "*.*"),])
    if savename != "" and editArea.get('1.0', END) != "":
        try:
            saveFile(savename)
            currentFileName = savename
            messagebox.showinfo("Success", "The file is successfuly writen.")
            savedFlag = True
            updateTitle()
        except Exception as e:
            messagebox.showerror(f"CRITICAL ERROR: {e}", f"ERROR! {e}")         

# Basic
root = Tk()
root.geometry('800x500')
root.title(titleText)
prevText = ''

# Look
normal = rgb((0, 0, 0))
keywords = rgb((255, 0, 0))
comments = rgb((100, 100, 100))
string = rgb((234, 162, 95))
funcrion = rgb((95, 211, 234))
background = rgb((240, 240, 240))
font = 'Consolas 15'

expressionsPython = [
    ['and|as|assert|async|await|break|case|class|continue|def|del|elif|else|except|exec|finally|for|from|global|if|import|in|is|lambda|match|nonlocal|not|or|pass|print|raise|return|try|while|with|yield|False|None|True|abs|all|any|apply|ascii|basestring|bin|bool|buffer|bytearray|bytes|callable|chr|classmethod|cmp|coerce|compile|complex|delattr|dict|dir|divmod|enumerate|eval|execfile|file|filter|float|format|frozenset|getattr|globals|hasattr|hash|help|hex|id|input|int|intern|isinstance|issubclass|iter|len|list|locals|long|map|max|memoryview|min|next|object|oct|open|ord|pow|property|range|raw_input|reduce|reload|repr|reversed|round|set|setattr|slice|sorted|staticmethod|str|sum|super|tuple|type|unichr|unicode|vars|xrange|zip', keywords],
    ['".*?', string],
    ['\".*?\"', string],
    ['#.*?', comments],
]

editArea = Text(
    root, background=background, foreground=normal, insertbackground=normal, relief=FLAT, borderwidth=30, font=font
)

editArea.pack(fill=BOTH, expand=1)
editArea.bind('<KeyRelease>', changes)
changes()

mainMenu = Menu(root)
root.config(menu=mainMenu)
filemenu = Menu(mainMenu)
mainMenu.add_cascade(label="File", menu=filemenu)
filemenu.add_command(label="Save", command=openSaveMenu)
filemenu.add_command(label="Load", command=openLoadMenu)

optionsmenu = Menu(mainMenu)
mainMenu.add_cascade(label="Configure", menu=optionsmenu)



root.mainloop()
