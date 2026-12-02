import json

from alibis import AlibiFramework # to use the crucial components list - to validate
from states import OppurtunityEvidenceStates, MotiveEvidenceStates
from paths import SAVE_DIRECTORY

class Submit:
    # list of evidence that can be used to prove that the suspect had the oppurtunity to commit the crime
    oppurtunity_evidences = [
        OppurtunityEvidenceStates.LOCATION_DURING_CRIME,
        OppurtunityEvidenceStates.FINGERPRINTS,
        OppurtunityEvidenceStates.BLOOD,
        OppurtunityEvidenceStates.HAIR,
        OppurtunityEvidenceStates.FOOTPRINTS
    ]
    motive_evidences = [MotiveEvidenceStates.MURDER_MOTIVE] # list of evidence that can be used to prove that the suspect had a motive to commit the crime

    # the below three functions takes in each of the values that the user siubmitted for the accusation and validates it by checking with the generated and saved data of the case
    # this function checks only the name
    # it takes in a string name
    def check_name(name):
        pass

    # this function checks if the evidence submitted is valid
    # it takes in all the evidences the user selected in a list format
    def check_evidences(evidences):
        pass

    # this function checks if the lie (if any spotted) are valid
    # it takes in all the lies the user claims to have spotted, along with their truth complements, in a dictionary format, mapped into a key-value pair
    def check_lies(lies):
        pass

    
    # , , and 
    # it returns a boolean flag based on three other flags - whether the name, evidences, and lies (if any spotted) all lead to the one valid solution to the case
    def check_answer(name, evidences, lies):
        # these are the main flags that determine the final return value of this function
        name_match = False
        evidences_match = False
        lies_match = False

        serial_num_lie = 0 # this is the serial counter for keys of lie/truth pairs - needs to be incremented to obtain correct key for each lie/truth pair

        # OPEN RELEVANT FILES WHERE DATA IS SAVED
        # opens the culprit save file - for the culprits file to match the users submissions against
        with open(SAVE_DIRECTORY / 'culprit data.json', 'r') as file:
            culprit_data = json.load(file)

        # opens the suspects save file - for all the truth values of the alibis - alibis directly has lies and truths built into it, and the truths are not coded into alibis - just the final alibi components, whether truths or lies - truth values to be retrieved from the suspects data file
        with open(SAVE_DIRECTORY / 'suspects info.json', 'r') as file:
            suspect_data = json.load(file)

        # opens the alibi save file - to get all the components of an alibi of any given suspect, to be used for the lies that the user spots
        with open(SAVE_DIRECTORY / 'alibi data.json', 'r') as file:
            all_alibi_data = json.load(file)

        # RETRIEVES ALL REQUIRED DATA FROM SAVE FILES OPENED
        # sets all the requried culprit data pulled from the save files
        culprit_name = culprit_data['name']
        culprit_hair_color = culprit_data['hair color']
        culprit_blood_type = culprit_data['blood type']
        culprit_fingerprint_id = culprit_data['fingerprint ID']
        culprit_footprint_dimensions = culprit_data['footprint dimensions']
        culprit_location_during_crime = culprit_data['location during crime']
        culprit_honesty = all_alibi_data['alibi framework data assigned'][culprit_name]['honesty']

        # sets all the truth values of all the existent alibi components - as truths are not consistently stored in the alibi save file - just the alibi itself, no matter is the component is being lied about or not
        suspect_names = suspect_data['suspect names']
        suspect_statuses = suspect_data['suspect status']
        suspect_motives = suspect_data['suspect motives']
        suspect_hair_colors = suspect_data['hair colors']
        suspect_height_types = suspect_data['height types']
        suspect_blood_types = suspect_data['blood types']
        suspect_eye_colors = suspect_data['eye colors']
        suspect_ethnicities = suspect_data['ethnicity']
        suspect_skin_colors = suspect_data['skin colors']
        suspect_fingerprint_ids = suspect_data['fingerprint IDs']
        suspect_footprint_dimensions = suspect_data['footprint dimensions']
        suspect_locations_before_crime = suspect_data['location before crime']
        suspect_locations_during_crime = suspect_data['location during crime']
        suspect_locations_after_crime = suspect_data['location after crime']
        suspect_top_clothing = suspect_data['top clothing']

        # sets the requried suspect data pulled from the save files, required to make the check
        suspect_honesty_values = {} # creates an emoty dictionary to mimic save format in save file
        # this loop copies all the saved honesty flag lists of each suspect under a key with the name of the suspect in question
        for i in all_alibi_data:
            suspect_honesty_values.update({i: all_alibi_data['alibi framework data assigned'][i]['honesty']})