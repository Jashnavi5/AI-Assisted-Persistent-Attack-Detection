import os

def create_folder(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print("Folder created:", folder_path)
    else:
        print("Folder already exists:", folder_path)


def get_image_files(folder_path):

    image_extensions = (".jpg", ".jpeg", ".png", ".bmp")

    if not os.path.exists(folder_path):
        print("Folder not found")
        return []

    image_files = []

    for file in os.listdir(folder_path):
        if file.lower().endswith(image_extensions):
            image_files.append(
                os.path.join(folder_path, file)
            )

    return image_files


def check_file_exists(file_path):
    return os.path.isfile(file_path)
