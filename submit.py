import json

from alibis import AlibiFramework # to use the crucial components list - to validate
from states import ClueStates, AlibiComponentStates
from detective_attributes import DetectiveAttributes
from detective import Detective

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

    

    # the below three functions takes in each of the values that the user siubmitted for the accusation and validates it by checking with the generated and saved data of the case
    # this function checks only the name
    # it takes in a string name
    def check_name(name):
        name_points = 0

        # opens the culprit save file - for the culprits file to match the users submissions against
        with open(SAVE_DIRECTORY / 'culprit data.json', 'r') as file:
            culprit_data = json.load(file)

        culprit_name = culprit_data['suspect names'] # gets the name of the culprit

        if name == culprit_name:
            name_points += 10
            return True, name_points
        
        return False, name_points


    # this function checks if the evidence submitted is valid
    # it takes in all the evidences the user selected in a dictionary format, with the save key as the key, and the actual evidence as the value
    def check_evidences(evidences):
        evidence_points = 0

        # opens the culprit save file - for the culprits file to match the users submissions against
        with open(SAVE_DIRECTORY / 'culprit data.json', 'r') as file:
            culprit_data = json.load(file)

        all_evidence_valid = [] # holds a true or false for each of the evidence that the user selected - only if all entries in this list are true will evidences be true

        # loops through the different keys that are in the evidence list the user selected, and checks their values against the values in the save file
        for key in evidences:
            if key in culprit_data:
                # checks and coverts to int if required
                if evidences[key].isdigit():
                    evidence_to_check = (int)(evidences[key])
                else:
                    evidence_to_check = evidences[key]

                if evidence_to_check == culprit_data[key]:
                    all_evidence_valid.append(True) # evidence being iterated over is correct
                else:
                    all_evidence_valid.append(False) # evidence being iterated over is incorrect

        # checks the final list for any incorrect evidence, and if none are found, evidence returns a final value of true, else false
        if False not in all_evidence_valid:
            evidence_points += 10
            return True, evidence_points
        
        return False, evidence_points


    # this function checks if the lie (if any spotted) are valid
    # it takes in all the lies the user claims to have spotted, along with their truth complements, in a dictionary format, mapped into a key-value pair
    def calculate_lies(name, lies):
        # will be used to calculate lie points and final report on lie metric
        lies_submitted = len(lies) # lies that were submitted by the user - not all have to necessarily be lies
        total_lies_spotted = 0 # how many of the submissions are actually lies
        incriminating_lies_spotted = 0 # how many can actually incriminate the suspect
        lie_points = 0 # this will hold the points for the lies

        # opens the suspects save file - for all the truth values of the alibis - alibis directly has lies and truths built into it, and the truths are not coded into alibis - just the final alibi components, whether truths or lies - truth values to be retrieved from the suspects data file
        with open(SAVE_DIRECTORY / 'suspects info.json', 'r') as file:
            suspect_data = json.load(file)

        # opens the alibi save file - to get all the components of an alibi of any given suspect, to be used for the lies that the user spots
        with open(SAVE_DIRECTORY / 'alibi data.json', 'r') as file:
            all_alibi_data = json.load(file)

        # sets the requried suspect data pulled from the save files, required to make the check
        suspect_alibi_components = all_alibi_data['alibi framework data assigned'][name]['alibi structure']
        suspect_honesty_values = all_alibi_data['alibi framework data assigned'][name]['honesty']

        for component in lies:
            if component in suspect_alibi_components:
                suspect_specific_component_index = suspect_alibi_components.index(component) # gets the index of the component to look up in honesty list to get its truth value

                # this finds all the lies from the submission
                if suspect_honesty_values[suspect_specific_component_index] == False:
                    total_lies_spotted += 1 # increments total lies counter

                    # this finds all the incriminating lies from the submission
                    for component_state in AlibiFramework.crucial_case_components:
                        component_value = component_state.value # gets the value of current item in crucial components list

                        if component_value == component:
                            incriminating_lies_spotted += 1 # increments the incriminating lies counter

        # message that shows lie accuracy to user
        print(f'out of the {lies_submitted} lie accusations you submitted, {total_lies_spotted} accusations were valid and {incriminating_lies_spotted} of them can actually be used to incriminate your suspect.')

        lie_points += (5 * incriminating_lies_spotted) # adds 5 points for each incrimnating lie spotted

        return lie_points
        

    
    # it returns a boolean flag based on three other flags - whether the name, evidences, and lies (if any spotted) all lead to the one valid solution to the case
    def check_answer(name, evidences, lies):
        # these are the main flags that determine the final return value of this function
        name_match = False
        evidences_match = False

        name_match, name_points = Submit.check_name(name.capitalize())
        evidences_match, evidence_points = Submit.check_evidences(evidences)
        lie_points = Submit.calculate_lies(name.capitalize(), lies)

        if name_match and evidences_match:
            DetectiveAttributes.cases_solved += 1
            DetectiveAttributes.expeience_points += (DetectiveAttributes.expeience_points * 0.2) + name_points + evidence_points + lie_points # adds 20% of the current points plus the points of the name, evidence and lies
            DetectiveAttributes.success_rate = (DetectiveAttributes.cases_solved / (DetectiveAttributes.cases_fumbled + DetectiveAttributes.cases_solved)) * 100

            # saves the updated values
            Detective.get_detective_info_as_dict(
                DetectiveAttributes.detective_name, 
                DetectiveAttributes.expeience_points, 
                DetectiveAttributes.cases_solved, 
                DetectiveAttributes.cases_fumbled, 
                DetectiveAttributes.success_rate
            )

            print('CASE SOLVED !!!')
        else:
            DetectiveAttributes.cases_fumbled += 1 # updated cases fumbled
            DetectiveAttributes.expeience_points -= DetectiveAttributes.expeience_points * 0.3 # takes 30% of their current career score out
            DetectiveAttributes.success_rate = (DetectiveAttributes.cases_solved / (DetectiveAttributes.cases_fumbled + DetectiveAttributes.cases_solved)) * 100

            # saves the updated values
            Detective.get_detective_info_as_dict(
                DetectiveAttributes.detective_name, 
                DetectiveAttributes.expeience_points, 
                DetectiveAttributes.cases_solved, 
                DetectiveAttributes.cases_fumbled, 
                DetectiveAttributes.success_rate
            )

            print('CASE FUMBLED !!!')