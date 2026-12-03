from PIL import Image
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import os
import cv2

def crop():
    for n in range(58, 62):
        file_path = Path(
            r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\30%\movie 3")
        version = f"50cst. 30%_19-34_1{n}.jpg"

        image = file_path/version
        img = Image.open(image)
        w, h = img.size
        res = img.crop((w // 2.45, 1*h//5.8, 1.52 * w // 2.5, h//2.7))
        save_path = Path(
        r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\30%\movie 3 (cropped)")
        res.save(save_path/f"{n}.jpg")

def video_cropped():
    image_folder = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\30%\movie 3 (cropped)")
    video_name = image_folder / "movie 3 (cropped).avi"
    
    images = []
    for n in range(1, 62):
        image = Path(f"C:/Users/martt/Documents/Natuurkunde/Year 4/Scriptie/Data/8 5 26 laser/30%/movie 3 (cropped)/{n}.jpg")
        images.append(image)

    # images = sorted(image_folder.glob("*.jpg"))


    frame = cv2.imread(os.path.join(image_folder, images[0]))
    height, width, _ = frame.shape

    video = cv2.VideoWriter(video_name, cv2.VideoWriter_fourcc(*'DIVX'), 10, (width, height))

    for image in images:
        frame = cv2.imread(str(image))
        video.write(frame)

    video.release()
    cv2.destroyAllWindows()


def video():
    image_folder = Path(r"C:\Users\martt\Documents\Natuurkunde\Year 4\Scriptie\Data\8 5 26 laser\30% 50cst\movie full 4 h")
    video_name = image_folder / "movie full 4 h.avi"
    
    images = []
    for n in range(1, 50):
        image = image_folder / f"{n}.jpg"
        images.append(image)

    first_frame = cv2.imread(str(images[0]))
    height, width, _ = first_frame.shape

    video = cv2.VideoWriter(video_name, cv2.VideoWriter_fourcc(*'DIVX'), 10, (width, height))

    for image in images:
        frame = cv2.imread(str(image))
        video.write(frame)

    video.release()
    cv2.destroyAllWindows()

video()