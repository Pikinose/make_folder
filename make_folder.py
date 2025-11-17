import os

def patta(folder_name):
    folder_name = folder_name
    if not os.path.exists(folder_name):
        os.mkdir(folder_name)

patta(input("Enter a folder name: "))
