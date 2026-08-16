import os
import shutil

#Folder path you want to organize
FOLDER_PATH = os.getcwd()#current working directory

#file type maping
FILE_TYPE = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
    "Videos": [".mp4", ".mkv", ".avi", ".mov"],
    "Music": [".mp3", ".wav", ".aac", ".flac"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".odt"],
    "Programs": [".py", ".c", ".cpp", ".java", ".js", ".html", ".css"],
}

#create folders if they don't exits
for folder in FILE_TYPE.keys():#create folder for each file type 
    folder_path = os.path.join(FOLDER_PATH,folder)
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

#organize files
for file in os.listdir(FOLDER_PATH):
    file_path = os.path.join(FOLDER_PATH,folder)

    #skip folders
    if os.path.isdir(file_path):
        continue

# get file extension
file_ext = os.path.splitext(file)[1].lower()

for folder,extensions in FILE_TYPE.items():
    if file_ext in extensions:
        shutil.move(file_path,os.path.join(FOLDER_PATH,folder,file))

        print("files organized successfully")




