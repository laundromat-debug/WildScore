#Wildscore Calculator
#Base score is 850
#Clamped between 300 and 850
#Includes: Habitat, Chemicals, Transport, Consumption, Energy use, and Positive Wildlife actions

#The code below defines the function calculate_wildscore
#This makes a dictionary, and the docstring explains this dictionary
def calculate_wildscore(data):
    """
    data: dict with keys:
        habitat: str
        region: str
        chemicals: str
        transport: str
        consumption:str ('high', 'moderate', 'plant based')
        energy_use: str ('low', 'medium', 'high')
        actions: list of strings
    Returns a tuple: (score, breakdown_dict)
    """
    #sets the starting score before - and +
    base_score = 850

#Habitat Footprint (Max 300 points, 30%)
#Habitat_penalties is a dictionary that maps the habitat types to a penalty score
#It take the user choice and stores the penalty. If the user provides an unexpected value, it defaults to 0
#Stored in habitat_penalty
    habitat_penalties = {
        "apartment" :60,
        "suburban" :180,
        "rural" :300,
        "urban" :40
    }
    habitat_penalty = habitat_penalties.get(data.get("habitat"),0)

#Reigon (environmental sensitivity)
#Different Reigions have different eclogical fragility and biodiversity
#It takes the user choice and storest the penalty. If the user provides and unexpected value, it defaults to 0
#Stored in region_penalty
    region_penalties = {
        "Pacific Northwest": 20,
        "Southwest": 50,
        "Midwest": 30,
        "Southeast": 40,
        "Northeast": 25
    }
    region_penalty = region_penalties.get(data.get("region"),0)

#Chemical use (Max 200 pts, 20%)
#More frequent = bigger penalty
#It take the user choice and stores the penalty. If the user provides an unexpected value, it defaults to 0
#Stored in chemical_penalty
    chemical_penalties = {
        "frequent": 200,
        "occasional": 100,
        "none": 0
    }
    chemical_penalty = chemical_penalties.get(data.get("chemicals"),0)

#Transportation (Max 150 points, 15%)
#Solo daily driving = biggest penalty
#It take the user choice and stores the penalty. If the user provides an unexpected value, it defaults to 0
#Stored in transport_penalty
    transport_penalties = {
        "drive_solo": 150,
        "mixed_transport": 75,
        "bike/walk": 25,
        "other":10,
    }
    transport_penalty = transport_penalties.get(data.get("transport"),0)

#Consumption (Max 150 pts, 15%)
#Penalizes higher meat diets more than plant based diets
#It take the user choice and stores the penalty. If the user provides an unexpected value, it defaults to 0
#Stored in consumption_penalty
    consumption_penalties = {
        "high": 150,
        "moderate": 75,
        "plant_based": 15
    }
    consumption_penalty = consumption_penalties.get(data.get("consumption"),0)

#Energy use (Max 150 points, 15%)
#Higher energy use = more penalties
#It takes the user choice and stores the penalty. If the user provides and unexpected value, it defaults to 0
#Stored in energy_penalty
    energy_penalties = {
        "low" : 20,
        "medium": 75,
        "high": 150
    }
    energy_penalty = energy_penalties.get(data.get("energy_use"),0)

    #Positive WIldlife Actions (Can add up to Max +200 pts, 20%)
    #This attributes data.get("actions", []) retrives the lsit of action selected by the user (empty list if none)
    #min(positive_bonus, 200) caps the bonus at 200 points
    positive_actions_points = {
        "native_plants": 60,
        "pollinator_garden": 50,
        "bird_windows": 30,
        "lights": 20,
        "volunteering": 40,
        "none" :0
    }
    positive_bonus = sum(positive_actions_points[action] for action in data.get("actions",[]) if action in positive_actions_points)
    positive_bonus = min(positive_bonus, 200) #This is the cap bonus

    #Finally, Calculate the Wildscore
    #Subrtacts all negative impact penalties from the base_score
    #Adds any positive bonus actions
    score = (base_score - habitat_penalty - chemical_penalty - transport_penalty - consumption_penalty - energy_penalty - region_penalty + positive_bonus)

    #Clamp (limit) score
    #Ensures final score is above 300 and below 850
    #min(score, 850) ensures it is less than 850
    #max(....., 300) ensures it is above 300
    score = max(300, min(score, 850))

    return score

#This determines your tier based on your numeric score
#Higher score/number = better tier
def get_tier(score):
    """
    Return classification tier based on score
    """
    if score >= 750:
        return "Wildlife Guardian"
    elif score >= 650: 
        return "Habitat Supporter"
    elif score >= 550:
        return "Moderate Impact"
    elif score >450:
        return "High Habitat Risk"
    else:
        return "Critical Biodiversity Debt"
    
#Example Usage Demo
if __name__ == "__main__":
    sample_data = {
        "habitat": "suburban_lawn",
        "region" : "Northwest",
        "chemicals":"occational",
        "transport": "mixed",
        "consumption": "moderate",
        "energy_use": "medium",
        "actions": ["native_plants", "pollinator", "lights_off"]
    }

score = calculate_wildscore(sample_data)
tier = get_tier(score)

print(f"Wildscore: {score}")
print(f"Status Tier: {tier}")
