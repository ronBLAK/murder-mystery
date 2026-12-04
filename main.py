import time
import os
import json

from paths import SAVE_DIRECTORY
from user_interaction import MainUI
from loop import Main
from case import Case
from clue import Clues
from suspects import Suspects, SuspectIllusion
from culprit import Culprit
from witnesses import Witnesses
from detective import Detective
from detective_attributes import DetectiveAttributes
from victim import Victim
from alibis import Alibis
#import notebook





# stores the names of different save files into variables
case_data_file_path = SAVE_DIRECTORY / 'case data.json'
case_file_file_path = SAVE_DIRECTORY / 'case file.json'
detective_data_file_path = SAVE_DIRECTORY / 'detective data.json'
suspects_info_file_path = SAVE_DIRECTORY / 'suspects info.json'
suspect_report_file_path = SAVE_DIRECTORY / 'suspects file.json'
witness_data_file_path = SAVE_DIRECTORY / 'witness data.json'
witness_report_file_path = SAVE_DIRECTORY / 'witness file.json'
culprit_data_file_path = SAVE_DIRECTORY / 'culprit data.json'
victim_data_file_path = SAVE_DIRECTORY / 'victim data.json'
clue_data_file_path = SAVE_DIRECTORY / 'clue data.json'
alibi_data_file_path = SAVE_DIRECTORY / 'alibi data.json'

print("you have been transferred to the detective wing of the police department.")
print("")
print("--- enter any name other than the name of the previous detective's name to start a new account ---")
print('--- ONCE A NEW ACCOUNT HAS STARTED, THERE IS NO GOING BACK ---')

# asks the user for their detective name
detective_name = Detective.detective_name()
DetectiveAttributes.detective_name = detective_name
print('')

# The main flow of the game based on whether the save files exist
if os.path.exists(case_file_file_path) and os.path.exists(case_data_file_path) and os.path.exists(detective_data_file_path) and os.path.exists(suspects_info_file_path) and os.path.exists(suspect_report_file_path) and os.path.exists(witness_data_file_path) and os.path.exists(witness_report_file_path) and os.path.exists(culprit_data_file_path) and os.path.exists(victim_data_file_path) and os.path.exists(clue_data_file_path) and os.path.exists(alibi_data_file_path):
    if detective_name == Detective.read_detective_info():
        # retrieves all the saved detective data to show, if the user wants to see the detetcive metrics of the existing account
        with open(detective_data_file_path, 'r') as json_file:
            detective_data = json.load(json_file)

        detective_experience = detective_data['experience points']
        detective_cases_solved = detective_data['cases solved']
        detective_cases_fumbled = detective_data['cases fumbled']
        detective_success_rate = detective_data['success rate']

        # load the saved data into the respective variables
        DetectiveAttributes.expeience_points = detective_experience
        DetectiveAttributes.cases_solved = detective_cases_solved
        DetectiveAttributes.cases_fumbled = detective_cases_fumbled
        DetectiveAttributes.success_rate = detective_success_rate

        print(f'Hello {DetectiveAttributes.detective_name}. Let\'s pick up your case right where you left it off.')
        print('')
        print(Case.read_case_file())
        print('')
        print('Opening investigator menu...')
        print('')
        time.sleep(2)
        print('The case is all yours, detective...')
        time.sleep(2)
        MainUI.commands()
        print('')

        Main.main_loop()
    else:
        DetectiveAttributes.detective_name = detective_name
        DetectiveAttributes.experience_points = 0
        DetectiveAttributes.cases_solved = 0
        DetectiveAttributes.cases_fumbled = 0
        DetectiveAttributes.success_rate = 0

        Detective.get_detective_info_as_dict(DetectiveAttributes.detective_name, DetectiveAttributes.experience_points, DetectiveAttributes.cases_solved, DetectiveAttributes.cases_fumbled, DetectiveAttributes.success_rate)
        print('')

        print(f'Hello {DetectiveAttributes.detective_name}. I am Trevor, your in-charge. You seem new to this\nfield. Let\'s see what you\nve got. You have a new case waiting for you\nthat has been transferred from\nthe police dept.')
        print('')

        Main.generate_new_universe()

        # Checks and validates the input
        while MainUI.question_start_solve() != '1':
            print('New Case:')
            Main.generate_new_universe()

        # This is what happens if the user selects the given case instead of generating a new case
        print('Case selected')
        print('Opening investigator menu...')
        print('')
        time.sleep(2)

        print('The case is all yours, detective...')
        time.sleep(2)
        MainUI.commands()
        print('')

        Main.main_loop()
else:
    DetectiveAttributes.detective_name = detective_name
    DetectiveAttributes.experience_points = 0
    DetectiveAttributes.cases_solved = 0
    DetectiveAttributes.cases_fumbled = 0
    DetectiveAttributes.success_rate = 0

    Detective.get_detective_info_as_dict(DetectiveAttributes.detective_name, DetectiveAttributes.experience_points, DetectiveAttributes.cases_solved, DetectiveAttributes.cases_fumbled, DetectiveAttributes.success_rate)
    print('')

    print(f'Hello {DetectiveAttributes.detective_name}. I am Trevor, your in-charge. You seem new to this\nfield. Let\'s see what you\'ve got. You have a new case waiting for you.')
    print('')

    Main.generate_new_universe()

    # Checks and validates the input
    while MainUI.question_start_solve() != '1':
        print('New Case:')
        Main.generate_new_universe()

    # This is what happens if the user selects the given case instead of generating a new case
    print('Case selected')
    print('Opening investigator menu...')
    print('')
    time.sleep(2)

    print('The case is all yours, detective...')
    time.sleep(2)
    MainUI.commands()
    print('')

    Main.main_loop()