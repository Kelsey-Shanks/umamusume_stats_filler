# Programmer: Kelsey Shanks
# Date: 07-18-2026
# This file contains the constant collections of data

import requests
from bs4 import BeautifulSoup

# Constants
SKILL_NAMES_URL = "https://github.com/alpha123/uma-tools/blob/master/umalator-global/skillnames.json"
SKILL_COST_URL = "https://github.com/alpha123/uma-tools/blob/master/umalator-global/skill_meta.json"


# MAY NOT NEED???
class Skill:
    """
    Holds skill data as a Skill object
    """

    def __init__(self):
        self._skill_id = None       # STR number
        self._skill_name_jpn = None     # STR text
        self._skill_name_eng = None     # STR text
        self._skill_cost = None         # INT number

    # Set methods:
    def set_id(self, s_id):
        self._skill_id = s_id
        return
    
    def set_name_jpn(self, j_name):
        self._skill_name_jpn = j_name
        return
    
    def set_name_eng(self, e_name):
        self._skill_name_eng = e_name
        return

    def set_cost(self._s_cost):
        self._skill_cost = s_cost
        return

    # Get methods:
    def get_id(self):
        return self._skill_id

    def get_name_e(self):
        return self._skill_name_eng
    
    def get_name_j(self):
        return self._skill_name_jpn
    
    def get_cost(self):
        return self._skill_cost



def select_skill():
    # click button class="skill.addSkillButton" ?
    # click class="skillName"   
        # added div data-skillid="#"

def main():
    html_content = get_html()
    #skills_found = parse_skill_table(html_content)
    print("Process concluded.")
    return

if __name__ == "__main__":
    main()
