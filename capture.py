# Programmer: Kelsey Shanks
# Date: 10/06/2025
# Description: This program takes a screenshot of the screen and uses OCR
#               to use the information on that screenshot to autofill the
#               5 main stats and any skills into the GitHub program:
#               https://alpha123.github.io/uma-tools/umalator-global/

# --------------  THIS WORK IS NOT FINISHED; IT IS IN PROGRESS!!! -----------------------------

import cv2              # for image processing
import pytesseract      # for text recognition
from PIL import Image, ImageGrab

Image.MAX_IMAGE_PIXELS = None

def take_screenshot(image):
    """
    Takes a screenshot, saves image, and determines OCR data.
    :return: ocr_data is the OCR data containing coordinates and bounding boxes of screenshot
    """

    # -----SCREENSHOT CODE ------------------------
    """
    region_to_capture = (871, 80, 1580, 1283)  # region details are in
    full_screen = ImageGrab.grab()
    cropped_screen = full_screen.crop(region_to_capture)
    cropped_screen.save("horse_info.png")
    og_shot = "horse_info.png"
    """

    # --------- Test Code -----------------

    #region_to_capture = (340, 50, 1127, 1383)
    region_to_capture = (800, 50, 1550, 1383)
    img = Image.open(image)
    cropped_img = img.crop(region_to_capture)
    cropped_img.save("horse_info.png")

    # -------------------------------------------

    return

def find_coordinates(region_type: str):

    # --------- OG CROP CREATE CODE FROM MY SCREENSHOT ---------------
    """
    coordinates = None
    if region_type == "title":
        coordinates = (0, 0, 710, 260)
    elif region_type == "stats":
        coordinates = (0, 260, 710, 340)
    elif region_type == "skills":
        coordinates = (0, 488, 710, 1227)
    return coordinates
    """

    # ------------- CROP CREATE CODE FROM TEST IMAGE --------------------
    coordinates = None
    if region_type == "title":
        coordinates = (400, 90, 700, 190)
    elif region_type == "stats":
        coordinates = (0, 290, 800, 390)
    elif region_type == "skills":
        coordinates = (0, 545, 800, 1427)
    return coordinates


def create_crop(region_type: str):
    """
    Crops the screenshot to capture relevant information
    :parameter: target_text (LIST) is the list of target words to capture in screenshot
    :parameter: region_type (STR) is the type of crop of screenshot (title, stats, skills)
    :parameter: ocr_data is the OCR data containing coordinates and bounding boxes of screenshot
    :return: None
    """

    coordinates = find_coordinates(region_type)             # my function to get coordinates
    image = Image.open("horse_info.png")
    cropped_image = image.crop(coordinates)
    cropped_image.save("horse_info_" + region_type + ".png")

    return

def increase_readability(region_type: str) -> None:
    """
    Alters the image to make more readable for OCR
    :parameter: region_type (STR) is the type of crop of screenshot (title, stats, skills)
    :return: None
    """

    image = Image.open("horse_info_" + region_type + ".png")                               # increase resolution
    new_w = image.width * 4
    new_h = image.height * 4
    new_dimensions = (new_w, new_h)
    high_res_image = image.resize(new_dimensions)
    high_res_image.save("horse_info_" + region_type + ".png")

    image = cv2.imread("horse_info_" + region_type + ".png")
    gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)                                    # make gray/binarization
    if region_type == "title":
        adjusted_image = cv2.convertScaleAbs(gray_image, alpha=3, beta=-250)
    else:
        adjusted_image = cv2.convertScaleAbs(gray_image, alpha=2.20, beta=-225)                    # increase contrast
    ret, binary_image = cv2.threshold(adjusted_image, 127, 255, cv2.THRESH_BINARY)
    cv2.imwrite("horse_info_" + region_type + ".png", binary_image)                         # save

    return

def get_skills_images():
    """
    Makes mini screenshots of each skill (up to 12 skills) for a character
    :return: None
    """

    width = 1275
    b_height = 190
    top_height = 335
    current_x = 200
    current_y = 390

    for skill in range(0, 12):
        coordinate = (current_x, current_y, (current_x + width), (current_y + b_height))
        image = Image.open("horse_info_skills.png")
        cropped_image = image.crop(coordinate)
        cropped_image.save("horse_info_skills" + str(skill) + ".png")

        if skill != 6:
            current_y += top_height         # move box down
        elif skill == 6:
            current_x += width + 250        # move box horizontally
            current_y = 390                 # reset y

    return

def image_to_text(region_type: str) -> str:
    """
    Parses the image with OCR to extract text information
    :parameter: region_type (STR) is the type of crop of screenshot (title, stats, skills)
    :return: None
    """

    extracted_text = pytesseract.image_to_string(Image.open("horse_info_" + region_type + ".png"))

    return extracted_text

def stats_string_to_dictionary(text: str):
    """
    Uses text information to organize relevant data for stats of character
    :parameter: text (STR) - this is the string extracted from the image
    :return: stats_info (DICTIONARY) - this is the dictionary of relevant data of character
    """

    stats = ["Speed", "Stamina", "Power", "Guts", "Wit"]
    stats_info = {}

    num = "0"
    i = 0

    for char in text:
        if 48 <= ord(char) <= 57:
            num += char                             # add number character to string
        else:
            if len(num) >= 4:
                stats_info[stats[i]] = int(num)     # when complete, add to dictionary
                i += 1                              # change key
                num = "0"                           # reset string
            else:
                num = "0"                           # reset string

    return stats_info

def main(image):
    # attach tesseract
    pytesseract.pytesseract.tesseract_cmd = r'Z:\Program Files\Tesseract-OCR\tesseract.exe'

    # get cropped images and increase readability
    take_screenshot(image)
    create_crop("title")
    increase_readability("title")
    create_crop("stats")
    increase_readability("stats")
    create_crop("skills")
    increase_readability("skills")
    get_skills_images()

    # pull data from image
    title = image_to_text("title")
    name = title.replace('\n', ' ')                 # remove newlines
    name = name[0:(len(name)-1)]                                # remove space at end

    # pull data from mini images -> text -> list
    skills_data = []
    for skill in range(0, 12):
        raw_skill = image_to_text("skills" + str(skill))
        raw_skill = raw_skill.replace('\n', ' ')     # remove newlines
        raw_skill = raw_skill[0:(len(raw_skill)-1)]                 # remove trailing space
        skills_data.append(raw_skill)

    # pull data images -> strings -> dict.
    stats = image_to_text("stats")
    stats_data = stats_string_to_dictionary(stats)

    # save character data in one place
    horse_data = {
        "Name": name,
        "Stats": stats_data,
        "Skills": skills_data
    }

    print (horse_data)

    return

horse_tests = ["test-horses/uma_1.png","test-horses/uma_2.png","test-horses/uma_3.png","test-horses/uma_4.png"]
main(horse_tests[1])

#for horse in horse_tests:
#    main(horse)

