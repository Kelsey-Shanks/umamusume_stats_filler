# Programmer: Kelsey Shanks
# Date: 07-18-2026
# This file contains the constant collections of data

from flask import Flask, jsonify
from flask_cors import flask_cors

from capture import main as capture_stats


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


def add_skills(driver, skills):
    """
    Creates web browser session and adds details in
    """
    
    # For skills provided, do this:
    for skill in skills:                # list indexing
        add_skill_click(driver)
        select_skill(driver, skill)     # skill is STR
    return


app = Flask(__name__)
CORS(app)

@app.route('/run-stats', methods=['GET'])
def run_stats():
    stats_found = capture_stats()
    # parse stats 
    #   -> char_found var (character)
    #   -> apps_found var (apptitudes)
    #   -> main_stats_found var
    #   -> skills_found var

    driver = webdriver.Chrome()
    driver.get(UMALATOR_URL)

    # add char
    # add apps
    # add main stats
    add_skills(driver, skills_found)
    
    # wait for user interaction?
    input("Press Enter to continue...")
    return jsonify({"status": "success", "message": "Stats loaded in successfully."})

if __name__=='__main__':
    app.run(debug=True, port=5000)