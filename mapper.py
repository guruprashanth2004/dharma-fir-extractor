def map_legal_sections(data):
    offences = data.get("Offences", [])
    legal_sections = []

    for offence in offences:
        if "Robbery" in offence:
            legal_sections.append({"Law": "BNS 2023", "Section": "309", "Description": "Robbery"})
        if "injury" in offence or "assault" in offence.lower():
            legal_sections.append({"Law": "BNS 2023", "Section": "115", "Description": "Hurt"})
        if "threat" in offence.lower():
            legal_sections.append({"Law": "BNS 2023", "Section": "351", "Description": "Criminal intimidation"})
        if "caste" in offence.lower():
            legal_sections.append({"Law": "SC/ST Act 1989", "Section": "3(1)(r)", "Description": "Abuse by caste name"})
            legal_sections.append({"Law": "SC/ST Act 1989", "Section": "3(2)(v)", "Description": "Offence on ground of caste"})

    weapons = data.get("WeaponsUsed", [])
    if "pistol" in str(weapons).lower():
        legal_sections.append({"Law": "Arms Act 1959", "Section": "25", "Description": "Possession/use of illegal arms"})
        legal_sections.append({"Law": "Arms Act 1959", "Section": "27", "Description": "Use of firearm in offence"})

    if len(data.get("Vehicles", [])) > 0:
        legal_sections.append({"Law": "Motor Vehicles Act 1988", "Section": "66", "Description": "Unauthorized use of vehicle"})

    return legal_sections
