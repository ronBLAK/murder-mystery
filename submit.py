import json

from alibis import AlibiFramework # to use the crucial components list - to validate
from states import ClueStates, AlibiComponentStates
from paths import SAVE_DIRECTORY

class Submit:
    # list of evidence that can be used to prove that the suspect had the oppurtunity to commit the crime
    oppurtunity_evidences = [
        AlibiComponentStates.LOCATION_DURING_CRIME,
        ClueStates.FINGERPRINTS,
        ClueStates.BLOOD,
        ClueStates.HAIR,
        ClueStates.FOOTPRINTS
    ]
    motive_evidences = [AlibiComponentStates.MURDER_MOTIVE] # list of evidence that can be used to prove that the suspect had a motive to commit the crime

    # OPEN RELEVANT FILES WHERE DATA IS SAVED
    

    # opens the suspects save file - for all the truth values of the alibis - alibis directly has lies and truths built into it, and the truths are not coded into alibis - just the final alibi components, whether truths or lies - truth values to be retrieved from the suspects data file
    with open(SAVE_DIRECTORY / 'suspects info.json', 'r') as file:
        suspect_data = json.load(file)

    # opens the alibi save file - to get all the components of an alibi of any given suspect, to be used for the lies that the user spots
    with open(SAVE_DIRECTORY / 'alibi data.json', 'r') as file:
        all_alibi_data = json.load(file)

    # the below three functions takes in each of the values that the user siubmitted for the accusation and validates it by checking with the generated and saved data of the case
    # this function checks only the name
    # it takes in a string name
    def check_name(name):
        # opens the culprit save file - for the culprits file to match the users submissions against
        with open(SAVE_DIRECTORY / 'culprit data.json', 'r') as file:
            culprit_data = json.load(file)

        culprit_name = culprit_data['name'] # gets the name of the culprit

        if name == culprit_name:
            return True
        else:
            return False

    # this function checks if the evidence submitted is valid
    # it takes in all the evidences the user selected in a list format
    def check_evidences(evidences):
        pass

    # this function checks if the lie (if any spotted) are valid
    # it takes in all the lies the user claims to have spotted, along with their truth complements, in a dictionary format, mapped into a key-value pair
    def check_lies(lies):
        # this block passes the lie check
        if len(lies) == 0:
            return True
        

    
    # it returns a boolean flag based on three other flags - whether the name, evidences, and lies (if any spotted) all lead to the one valid solution to the case
    def check_answer(name, evidences, lies):
        # these are the main flags that determine the final return value of this function
        # name_match = False
        # evidences_match = False
        # lies_match = False

        # # RETRIEVES ALL REQUIRED DATA FROM SAVE FILES OPENED
        # # sets all the requried culprit data pulled from the save files
        # culprit_name = culprit_data['name']
        # culprit_hair_color = culprit_data['hair color']
        # culprit_blood_type = culprit_data['blood type']
        # culprit_fingerprint_id = culprit_data['fingerprint ID']
        # culprit_footprint_dimensions = culprit_data['footprint dimensions']
        # culprit_location_during_crime = culprit_data['location during crime']
        # culprit_honesty = all_alibi_data['alibi framework data assigned'][culprit_name]['honesty']

        # # sets the requried suspect data pulled from the save files, required to make the check
        # suspect_honesty_values = {} # creates an emoty dictionary to mimic save format in save file
        # # this loop copies all the saved honesty flag lists of each suspect under a key with the name of the suspect in question
        # for i in all_alibi_data:
        #     suspect_honesty_values.update({i: all_alibi_data['alibi framework data assigned'][i]['honesty']})
        pass