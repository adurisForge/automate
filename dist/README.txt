Name picture as picture.png


python -m PyInstaller --onefile --add-data "picture.png;." pressimage.py

pyinstaller --onefile filename.py
#--onefile makes it a single executable file.
# add --windowed if your script is a GUI (to hide the terminal window):

pyinstaller --onefile --windowed --icon=myicon.ico inventory_gui.py
icon can only be .ico