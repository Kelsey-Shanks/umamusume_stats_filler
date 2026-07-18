# Programmer: Kelsey Shanks
# Date: 07-18-2026
# This file contains the constant collections of data

import requests
from bs4 import BeautifulSoup


# Constants
TARGET_URL = "https://alpha123.github.io/uma-tools/umalator-global/skills"
SKILL_TABLE_CLASS = "basinnChart"


class Skill:
    """
    Holds skill data as a Skill object
    """

    def __init__(self):
        self._skill_id = None       # STR number
        self._skill_name = None     # STR text
        self._skill_cost = None     # INT number

    # Set methods:
    def set_id(self, s_id):
        self._skill_id = s_id
        return
    
    def set_name(self, s_name):
        self._skill_name = s_name
        return
    
    def set_cost(self, s_cost):
        self._skill_cost = s_cost
        return

    # Get methods:
    def get_id(self):
        return self._skill_id

    def get_name(self):
        return self._skill_name
    
    def get_cost(self):
        return self._skill_cost


def get_html():
    """
    Gets HTML content from URL website
    """

    response = requests.get(TARGET_URL)        # get request URL
    if response.status_code == 200:
        raw_html = response.text
        return raw_html
    else:
        print(f"Error reaching URL. Response code: {response.status_code}")
        return


def parse_skill_table(html_content):
    """
    Parses HTML for skill table content & saves to collection
    """

    soup = BeautifulSoup(html_content, 'html.parser')
    parent_element = soup.find(class_=SKILL_TABLE_CLASS)

    skills_collection = {}                  # empty dict for skills collection

    if parent_element:
        tr_tags = parent_element.find_all('tr')

        for tr in tr_tags:                  # check each row
            new_skill = Skill()                 # skill object

            skill_id = tr.get('data-skillid')   # get id
            new_skill.set_id(skill_id)
            print(f"\nNew Skill Found: \n\t ID: {skill_id}")

            cells = tr.find_all('td')           # get all cells

            for td in cells:                    # search each cell
                target_div1 = cell.find('div', class_='chartSkillName')
                target_div2 = cell.find('div', class_='skillCost')

                if target_div1 is not None:     # if skill name, get name
                    name = (target_div1.find('span')).text
                    new_skill.set_name(name)
                    print(f"\t Name: {name}")
                elif target_div2 is not None:   # if skill cost, get cost
                    cost = int((target_div2.find('span')).text)
                    new_skill.set_cost(cost)
                    print(f"\t Cost: {cost}")
            
            skills_collection[new_skill.get_name()] = new_skill         # save skill obj. to collection
            print(f"Skill Saved")

        print(f"\nSearch complete. {len(skills_collection)} skills found and recorded.")
        return skills_collection

def main():
    html_content = get_html()
    skills_found = parse_skill_table(html_content)
    print("Process concluded.")
    return

if __name__ == "__main__":
    main()
