# Programmer: Kelsey Shanks
# Date: 07-18-2026
# This file contains the constant collections of data

# Automating Clicks via Selenium browser session
from selenium import webdriver
from selenium.webdriver.common.by import By

# Constants
UMALATOR_URL = "https://alpha123.github.io/uma-tools/umalator-global/compare"
#SKILL_NAMES_URL = "https://github.com/alpha123/uma-tools/blob/master/umalator-global/skillnames.json"


def add_skill_click(driver):
    """
    Clicks button with text content "Add Skill" to start adding process.
    :parameter: driver -> Selenium-opened browser
    """

    add_skill_button = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, "//button[contains(., 'Add Skill')]"))
    )
    add_skill_button.click()
    return


def select_skill(driver, selected_skill):
    """
    Clicks button with text content matching selected skill to add skill.
    :parameter: driver -> Selenium-opened browser
    :paramter: selected_skill (STR) -> text skill detected from user
    """

    selection_btn = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.XPATH, f"//button[contains(., {selected_skill})]"))
    )
    return


def main(skills):
    # if "Umamusume Details" text appears on screencapture:

    # Load browser for this
    driver = webdriver.Chrome()
    driver.get(UMALATOR_URL)
    
    # For skills provided, do this:
    for skill in skills:                # list indexing
        add_skill_click(driver)
        select_skill(driver, skill)     # skill is STR

    return


if __name__ == "__main__":
    main()
