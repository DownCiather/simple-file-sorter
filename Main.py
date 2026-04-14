import os
import shutil

categories = {
    ".png": "Images",
    ".jpg": "Images",
    ".jpeg": "Images",
    ".gif": "Images",
    ".txt": "Texts",
    ".doc": "Texts",
    ".docx": "Texts",
    ".py": "Scripts",
    ".pdf": "Documents"
}


def get_unique_path(path):
    base, extension = os.path.splitext(path)
    counter = 1
    unique_path = path
    while os.path.exists(unique_path):
        unique_path = f"{base}({counter}){extension}"
        counter += 1
    return unique_path


def clean_my_folder():
    current_dir = os.getcwd()
    files = os.listdir(current_dir)

    for file in files:
        # Пропускаем скрипт/экзешник и папки чтобы он сам себя куда-нибудь не засосал.(ну или какие-нибудь программы.)
        if file.endswith(".exe") or file.endswith(".py") or os.path.isdir(file):
            continue


        ext = os.path.splitext(file)[1].lower()

        # Чекаем список
        if ext in categories:
            folder_name = categories[ext]

            # Создаем папку
            if not os.path.exists(folder_name):
                os.mkdir(folder_name)

            #(чтобы нахуй не удалить всю домашку ну или там эссе какое-то или документы важные :З)
            old_path = os.path.join(current_dir, file)
            new_path_base = os.path.join(current_dir, folder_name, file)
            final_path = get_unique_path(new_path_base)

            shutil.move(old_path, final_path)
            print(f"Переместил: {file} -> {folder_name}")


if __name__ == "__main__":
    print("Сортировщик Бесплатный(Хотя с кого я тут собираюсь дань брать? Я же бомж!)")
    clean_my_folder()
    print("Я все сделать как ты просил, чекай папки где находится очиститель ;P")
    input("Чтобы ливнуть нажми Enter....")