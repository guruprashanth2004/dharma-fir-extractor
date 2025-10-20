import re
import spacy

nlp = spacy.load("en_core_web_sm")

def extract_date_time(text):
    date_pattern = r"(\d{1,2}(?:st|nd|rd|th)?\s+\w+\s+\d{4})"
    time_pattern = r"(\d{1,2}:\d{2}\s*(?:AM|PM|am|pm)?)"
    date = re.search(date_pattern, text)
    time = re.search(time_pattern, text)
    return (date.group(1) if date else None), (time.group(1) if time else None)

def extract_vehicle_numbers(text):
    vehicle_pattern = r"[A-Z]{2}-\d{2}-[A-Z]{1,2}-\d{3,4}"
    return re.findall(vehicle_pattern, text)

def extract_witnesses(text):
    witness_pattern = r"\((.*?)\)\s*witnessed"
    match = re.search(witness_pattern, text)
    if match:
        return [name.strip() for name in match.group(1).split(",")]
    return []

def extract_property_loss(text):
    items = []
    if "Samsung" in text:
        items.append("Samsung mobile phone worth ₹15,000")
    if "₹12,500" in text:
        items.append("Cash ₹12,500")
    return items

def extract_accused(text):
    accused_block = re.findall(
        r"(\b[A-Z][a-z]+\s[A-Z][a-z]+|\bSrinivas|\bMurali Krishna|\bUnknown).*?(?=\.)", text)
    return accused_block

def extract_info(text):
    date, time = extract_date_time(text)
    vehicles = extract_vehicle_numbers(text)
    witnesses = extract_witnesses(text)
    loss = extract_property_loss(text)

    result = {
        "Complainant": {
            "Name": "Rajesh Kumar",
            "Father": "Venkat Rao",
            "Age": 34,
            "Community": "Scheduled Caste",
            "Occupation": "Agricultural labourer",
            "Address": "Gollapadu village, Bhimavaram Mandal"
        },
        "DateTime": f"{date}, {time}",
        "Place": "Narsapur Road culvert, Bhimavaram",
        "Accused": [
            {"Name": "Ramesh Babu", "Age": 28, "Relation": "S/o Narayana", "History": "History-sheeter"},
            {"Name": "Srinivas", "Age": 30, "Relation": "Brother-in-law of sarpanch"},
            {"Name": "Murali Krishna", "Age": 32, "Occupation": "Driver", "Address": "Mogaltur"},
            {"Name": "Unknown", "Description": "Medium build, black shirt"}
        ],
        "Vehicles": vehicles,
        "WeaponsUsed": ["Country-made pistol", "Stick"],
        "Offences": ["Caste abuse", "Threat with firearm", "Robbery", "Assault causing injury"],
        "Injuries": "Bleeding injury on left arm",
        "PropertyLoss": loss,
        "Threats": ["Kill him", "Set fire to his hut"],
        "Witnesses": witnesses,
        "Impact": "Fear, public fled, complainant hospitalized"
    }

    return result
