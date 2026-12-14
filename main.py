import os 

source_folder = input("Enter folder path: ").strip()
jpeg_folder = r"D:\Photos\Photos"
jpg_folder = r"D:\Photos\Photos"
png_folder = r"D:\Photos\Photos"
mp4_folder = r"D:\Photos\Videos"
mov_folder = r"D:\Photos\Videos"
heic_folder = r"D:\Photos\HEIC Photos"

for filename in os.listdir(source_folder):

    source_path = os.path.join(source_folder, filename)

    if not os.path.isfile(source_path):
        continue

    extension = filename.lower().split(".")[-1]

    if extension in ["jpg", "jpeg", "png"]:
        destination_folder = jpeg_folder

    elif extension == "heic":
        destination_folder = heic_folder
        
    elif extension in ["mp4", "mov"]:
        destination_folder = mp4_folder

    else:
        continue

    destination_path = os.path.join(destination_folder, filename)

    with open(source_path, "rb") as source_file:
        data = source_file.read()

    with open(destination_path, "wb") as destination_file:
        destination_file.write(data)

    os.remove(source_path)

    print(f"Moved: {filename}")


print("All files sorted successfully!")


