import copy

#-------------------------------------------------------------------------
# SHARED CONTENT FOR EVERY PROTOCOL
#-------------------------------------------------------------------------

PROVINCIAL_EMERGENCY_MANAGEMENT_OFFICES = [
    {"province": "AB", "name": "Alberta Emergency Management Agency", "phone": "1-866-618-2362", "type": "Government"},
    {"province": "BC", "name": "Emergency Management BC", "phone": "1-800-663-3456", "type": "Government"},
    {"province": "MB", "name": "Manitoba Emergency Measures Organization", "phone": "1-888-267-8298", "type": "Government"},
    {"province": "NB", "name": "New Brunswick Emergency Management Organization", "phone": "1-800-561-4034", "type": "Government"},
    {"province": "NL", "name": "Newfoundland and Labrador Office of Emergency Management", "phone": "1-709-729-3703", "type": "Government"},
    {"province": "NS", "name": "Nova Scotia Emergency Management Office", "phone": "1-866-424-5620", "type": "Government"},
    {"province": "ON", "name": "Emergency Management Ontario", "phone": "1-416-326-8525", "type": "Government"},
    {"province": "PE", "name": "PEI Emergency Management Organization", "phone": "1-902-894-0385", "type": "Government"},
    {"province": "QC", "name": "Sécurité publique Québec (civil protection)", "phone": "1-866-644-6826", "type": "Government"},
    {"province": "SK", "name": "Saskatchewan Public Safety Agency", "phone": "1-800-667-9660", "type": "Government"},
    {"province": "NT", "name": "NWT Emergency Management Organization", "phone": "1-867-920-2303", "type": "Government"},
    {"province": "NU", "name": "Nunavut Emergency Management", "phone": "1-800-693-1666", "type": "Government"},
    {"province": "YT", "name": "Yukon Emergency Management", "phone": "1-800-661-0408", "type": "Government"},
]

PROVINCIAL_VETERINARY_MEDICAL_ASSOCIATION = [
    {"province": "AB", "name": "Alberta Veterinary Medical Association (ABVMA)", "phone": "1-780-489-5007", "type": "Professional"},
    {"province": "BC", "name": "College Of Veterinarians Of British Columbia (CVBC)", "phone": "1-604-929-7090", "type": "Professional"},
    {"province": "MB", "name": "Manitoba Veterinary Medical Association (MVMA)", "phone": "1-204-832-1276", "type": "Professional"},
    {"province": "NB", "name": "New Brunswick Veterinary Medical Association (NBVMA)", "phone": "1-506-693-9994", "type": "Professional"},
    {"province": "NL", "name": "Newfoundland And Labrador College Of Veterinarians (NLVetCollege)", "phone": "1-709-895-7123", "type": "Professional"},
    {"province": "NS", "name": "Nova Scotia Veterinary Medical Association (NSVMA)", "phone": "1-902-865-1876", "type": "Professional"},
    {"province": "ON", "name": "College Of Veterinarians Of Ontario (CVO)", "phone": "1-519-824-5600", "type": "Professional"},
    {"province": "PE", "name": "Prince Edward Island Veterinary Medical Association (PEIVMA)", "phone": "1-902-367-3757", "type": "Professional"},
    {"province": "QC", "name": "Ordre Des Médecins Vétérinaires Du Québec (OMVQ)", "phone": "1-450-774-1427", "type": "Professional"},
    {"province": "SK", "name": "Saskatchewan Veterinary Medical Association (SVMA)", "phone": "1-306-955-7862", "type": "Professional"},
    {"province": "NT", "name": "Northwest Territories Health and Social Services", "phone": "1-867-767-9067", "type": "Professional"},
    {"province": "NU", "name": "Nunavut Department of Health", "phone": "1-867-982-7668", "type": "Professional"},
    {"province": "YT", "name": "Yukon", "phone": "1-800-661-0408", "type": "Professional"},
]

PROVINCE_CODES = ["AB", "BC", "MB", "NB", "NL", "NS", "ON", "PE", "QC", "SK", "NT", "NU", "YT"]

COMMON_CONTACTS = [
    {"name": "Emergency services (police, fire, ambulance)", "phone": "911", "type": "Emergency"},
    {"name": "Environment and Climate Change Canada weather alerts", "phone": "See weather.gc.ca", "type": "Weather alerts"},
    {"name": "Canadian Veterinary Medical Association", "phone": "1-800-567-2862", "type": "Professional"},
]

def province_contacts(province_code):
    """Return emergency and veterinary contacts for one province"""
    code = (province_code or "").upper()
    rows = [
        r for r in PROVINCIAL_EMERGENCY_MANAGEMENT_OFFICES + PROVINCIAL_VETERINARY_MEDICAL_ASSOCIATION
        if r["province"] == code
    ]

    return [{"name": r["name"], "phone": r["phone"], "type": r["type"]} for r in rows]

def get_protocol(key, province_code):
    """Return the protocol for a given disaster type with provincial contacts"""
    protocol = copy.deepcopy(DISASTER_PROTOCOLS.get(key))
    if protocol is None:
        raise KeyError(f"No protocol for category '{key}'")

    # Add provincial contacts
    province_contacts_list = province_contacts(province_code)
    protocol["emergency_contacts"].extend(province_contacts_list)

    return protocol

COMMON_SUPPLIES = [
    {"item": "Potable water", "quantity": 3, "unit": "day supply for all animals and staff"},
    {"item": "Non-perishable food for animals", "quantity": 3, "unit": "day supply"},
    {"item": "Battery or hand-crank flashlights with spare batteries", "quantity": 4, "unit": "units"},
    {"item": "Battery or hand-crank radio", "quantity": 1, "unit": "unit"},
    {"item": "Veterinary emergency first aid kit", "quantity": 2, "unit": "kits"},
    {"item": "Patient records, vaccination history, and microchip numbers (paper and digital copies)", "quantity": 1, "unit": "set"},
    {"item": "Carriers, leashes, and muzzles", "quantity": 1, "unit": "per animal"},
    {"item": "Waste bags and veterinary disinfectant", "quantity": 1, "unit": "supply"},
]

COMMON_TRAINING = [
    "Emergency roles and chain of command (incident lead, animal handling, records, communications)",
    "Small and large animal first aid and CPR for all clinical staff",
    "Safe animal handling and restraint in stressful conditions",
    "Annual tabletop drill of this plan, with documented results",
]

DISASTER_PROTOCOLS = {
    "FLOOD": {
        "id": 1,
        "name": "Flood Protocol",
        "description": "Steps to take in the event of a flood, including evacuation procedures, securing the clinic, and protecting animals.",
        "disaster_type": "FLOOD",
        "created_at": "",
        "common_regions": ['River Flood-General: River valleys, Coastal areas, Low-lying areas', 'River Flood-Canada: Quebec (St. Lawrence River valley), British Columbia (Fraser Valley, Okanagan), Manitoba (Red River Valley), Atlantic Canada (New Brunswick\'s Saint John River)', 'Flash Flood-General: Urban areas, Mountainous regions, Dry riverbeds', 'Flash Flood-Canada: Alberta (Calgary), British Columbia (Vancouver), Ontario (Toronto), Quebec (Montreal)'],
        "preparation_steps": [
            "Check the clinic's flood risk based on location and historical data.",
            "Store medical records, controlled drugs, and electronics on upper floors or in a secure off-site location",
            "Install backflow valves on floor drains and a sump pump with battery or generator backup",
            "Identify a higher-ground partner clinic or boarding facility, with written agreements in place",
            "Keep sandbags, waterproof bins, transport crates, and a trailer or vehicle ready",
        ],
        "response_steps": [
            "Monitor local flood warnings and weather alerts flood warnings, and evacuate before roads flood or close",
            "Shut off power at the main panels if water reaches outlets, equipment or the panel itself",
            "Move animals, supplies, and equipment to higher ground or upper floors.",
            "Keep animals calm and isolate any with possible exposure to comtaminated water.",
            "Evacuate animals to the designated partner clinic or boarding facility if necessary.",
            "Log every animal moved, including owner name and microchip number before leaving"
            "Document any damage and report to insurance and authorities as required.",
            "Do not re-enter the clinic until authorities declare it safe, and check for structural damage, gas leaks, and electrical hazards.",
        ],
        "recovery_steps": [
            "Assess the clinic for structural damage, water contamination, and electrical hazards before re-entry.",
            "Document all damage for insurance claims and report to authorities as required.",
            "Clean and disinfect the clinic thoroughly, including floors, walls, equipment, kennels, tables and supplies; Discard porous items that contacted floodwater.",
            "Check all medical records, medications, refrigerated products and vaccines for water damage or contamination, and/or temperature excursions before use.",
            "Examine all animals for signs of illness or injury especially those that may have been exposed to contaminated water, and provide necessary medical care.",
            "Restock supplies and medications as needed.",
            "Provide support and counseling to staff and clients affected by the flood.",
        ],
        "emergency_contacts": [
            {"name": "Local river or flood forecasting authority", "phone": "[Insert number]", "type": "Flood forecasting"},
            *COMMON_CONTACTS,
        ],
        "supplies_needed": [
            {"item": "Sandbags", "quantity": 20, "unit": "bags"},
            {"item": "Waterproof bins or containers", "quantity": 10, "unit": "bins"},
            {"item": "Personal protective equipment (PPE) for staff", "quantity": 5, "unit": "sets"},
            {"item": "Waterproof boots and gloves", "quantity": 5, "unit": "pairs"},
            {"item": "Transport crates or carriers", "quantity": 10, "unit": "units"},
            {"item": "Trailer or vehicle for evacuation", "quantity": 1, "unit": "vehicle"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Flood response and evacuation procedures for staff",
            "Safe handling of animals during floods and water rescues",
            "Use of sandbags, waterproofing techniques, and flood mitigation measures",
            "First aid and CPR for animals in flood situations",
            "Zoonotic disease prevention and hygiene practices during floods",
            *COMMON_TRAINING,
        ],
    },
    "WILDFIRE": {
        "id": 2,
        "name": "Wildfire Protocol",
        "description": "Guidelines for preparing for and responding to wildfires, including creating defensible space, evacuation plans, and protecting animals from smoke inhalation.",
        "disaster_type": "WILDFIRE",
        "created_at": "",
        "common_regions": ['General: Dry forests, Grasslands, Mountain regions', 'Canada: British Columbia, Alberta (foothills/north), Saskatchewan, Manitoba, Ontario, Quebec, and the Northwest Territories'],
        "preparation_steps": [
            "Create a defensible space around the clinic by clearing flammable vegetation and materials within at least 10 meters of building.",
            "Develop an evacuation plan for animals, staff, and clients that includes a trigger for action (e.g., an evacuation alert) and a destination that is outside the fire/smoke zone, including designated routes and shelters.",
            "Assemble a 'go-kit' as for floods, with the addition of N95 respirators for staff and a supply of saline and oxygen for animals with respiratory compromise.",
            "Keep emergency supplies, including water, food, and first aid kits, readily available.",
            "Train staff on wildfire response procedures and animal handling during emergencies.",
            "Train staff to recognize signs of smoke inhalation in animals (coughing, wheezing, rapid breathing, lethargy) and to provide initial stabilization.",
            "Install air filtration systems to reduce smoke infiltration into the clinic.",
            "Ensure the clinic has a backup power plan, as wildfires can cause prolonged outages.",
        ],
        "response_steps": [
            "Monitor local wildfire alerts and air quality reports, and follow evacuation orders promptly. Do not wait for smoke to reach the clinic",
            "Move animals to a safe location, away from the fire and smoke, using carriers or trailers as needed.",
            "Keep animals indoors in a well-ventilated area with air filtration if evacuation is not possible/ordered. Use HEPA or high-efficiency filters in the HVAC system if possible.",
            "Watch for signs of smoke inhalation: coughing, wheezing, rapid breathing, lethargy, blue gums, eye irritation,or nasal discharge.",
            "Provide oxygen therapy for animals showing signs of smoke inhalation, if available.",
            "Document all animal movements and maintain communication with staff and clients.",
            "Do not return to the clinic until authorities declare it safe, and check for structural damage and hazards.",
        ],
        "recovery_steps": [
            "Assess the extent of damage to the clinic and surrounding areas. Document any damage for insurance claims and report to authorities as required.",
            "Coordinate with local authorities and emergency services to ensure a safe return. Do not re-enter until local authorities allow it and smoke and ash have cleared.",
            "Inspect the facility for fire damage, smoke residue, and ash infiltration.",
            "Implement a phased reopening plan, prioritizing safety and animal welfare.",
            "Clean all surfaces and HVAC systems to remove ash and particulate matter.",
            "Monitor animals, especially those with pre-existing respiratory conditions, for delayed effects of smoke inhalation for 24 to 48 hours after exposure (effects could be delayed).",
            "Review and update emergency protocols based on lessons learned.",
        ],
        "emergency_contacts": [
            {"name": "Provincial wildfire reporting line", "phone": "[Insert number]", "type": "Wildfire"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "N95 respirators for staff", "quantity": 5, "unit": "units"},
            {"item": "Saline solution, eye wash and nebulizers for animals", "quantity": 2, "unit": "liters"},
            {"item": "Portable HEPA air purifiers", "quantity": 2, "unit": "units"},
            {"item": "Oxygen supply and delivery system for animals", "quantity": 1, "unit": "set"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Wildfire response and evacuation procedures for staff",
            "Safe handling of animals during wildfires and smoke exposure",
            "Use of N95 respirators and air filtration systems",
            "First aid and CPR for animals affected by smoke inhalation",
            "Zoonotic disease prevention and hygiene practices during wildfires",
            *COMMON_TRAINING,
        ],
    },
    "HEATWAVE": {
        "id": 3,
        "name": "Heatwave Protocol",
        "description": "Measures to take during heatwaves, such as ensuring adequate hydration for animals, providing cooling areas, and monitoring for signs of heat stress.",
        "disaster_type": "HEATWAVE",
        "created_at": "",
        "common_regions": ['General: Desert areas, Urban centers, Southern regions', 'Canada: British Columbia (interior and coastal), Prairies (Alberta, Saskatchewan), Southern Ontario, Quebec, and increasingly, the Arctic'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "POWER_OUTAGE": {
        "id": 4,
        "name": "Power Outage Protocol",
        "description": "Steps to maintain clinic operations during power outages, including backup power solutions, securing perishable supplies, and ensuring animal safety.",
        "disaster_type": "POWER_OUTAGE",
        "created_at": "",
        "common_regions": ['General: All regions, Areas prone to storms, Remote areas', 'Canada: Ontario and Quebec (ice storms/storms), Atlantic Canada (hurricanes/winter storms), and British Columbia (wind/ice)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "AIR_POLLUTION": {
        "id": 5,
        "name": "Air Pollution Protocol",
        "description": "Guidelines for protecting animals from poor air quality, including monitoring air quality levels, providing indoor shelter, and minimizing outdoor activities.",
        "disaster_type": "AIR_POLLUTION",
        "created_at": "",
        "common_regions": ['General: Industrial areas, Major cities, Valley regions', 'Canada: B.C., Alberta, Saskatchewan, Manitoba, Northwest Territories, and Northern Ontario/Quebec (wildfire smoke), Ontario and Quebec (urban smog)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "EROSION": {
        "id": 6,
        "name": "Erosion Protocol",
        "description": "Measures to prevent and mitigate erosion around the clinic, including proper drainage, soil stabilization techniques, and protecting vulnerable areas.",
        "disaster_type": "EROSION",
        "created_at": "",
        "common_regions": ['General: Coastal areas, Beachfront properties, Islands', 'Canada: Atlantic Canada (Prince Edward Island, Nova Scotia, Newfoundland and Labrador), and the Arctic coast (e.g., Tuktoyaktuk, N.W.T.)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "HURRICANE": {
        "id": 7,
        "name": "Hurricane Protocol",
        "description": "Steps to take in the event of a hurricane, including securing the clinic, evacuating animals if necessary, and preparing for power outages.",
        "disaster_type": "HURRICANE",
        "created_at": "",
        "common_regions": ['General: Coastal regions, Islands, Tropical areas', 'Canada: Atlantic Canada (Nova Scotia, New Brunswick, Newfoundland and Labrador), and occasionally Quebec and Ontario (remnants of hurricanes)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "TORNADO": {
        "id": 8,
        "name": "Tornado Protocol",
        "description": "Guidelines for preparing for and responding to tornadoes, including identifying safe areas within the clinic and protecting animals from flying debris.",
        "disaster_type": "TORNADO",
        "created_at": "",
        "common_regions": ['General: Plains, Midwest, Southern states', 'Canada: Southern Ontario, Quebec, and the Prairies (Alberta, Saskatchewan, Manitoba)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "COLD_WAVE": {
        "id": 9,
        "name": "Cold Wave Protocol",
        "description": "Measures to take during cold waves, such as ensuring adequate heating for animals, providing warm shelter, and monitoring for signs of hypothermia.",
        "disaster_type": "COLD_WAVE",
        "created_at": "",
        "common_regions": ['General: Northern regions, Mountainous areas, Continental interiors', 'Canada: Northern Ontario, Quebec, the Prairies (Alberta, Saskatchewan, Manitoba), and the Arctic (N.W.T., Nunavut)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "BLIZZARD": {
        "id": 10,
        "name": "Blizzard Protocol",
        "description": "Guidelines for preparing for and responding to blizzards, including securing the clinic, providing warm shelter for animals, and monitoring for signs of hypothermia.",
        "disaster_type": "BLIZZARD",
        "created_at": "",
        "common_regions": ['General: Northern states, Mountain regions, Great Lakes area', 'Canada: Ontario, Quebec, the Prairies (Alberta, Saskatchewan, Manitoba), and the Arctic (N.W.T., Nunavut)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "EARTHQUAKE": {
        "id": 11,
        "name": "Earthquake Protocol",
        "description": "Steps to take in the event of an earthquake, including securing the clinic, evacuating animals if necessary, and ensuring structural safety.",
        "disaster_type": "EARTHQUAKE",
        "created_at": "",
        "common_regions": ['General: Fault lines, Pacific Ring of Fire, Tectonic plate boundaries', 'Canada: British Columbia (west coast), Yukon, the Arctic (N.W.T.), the Saint Lawrence and Ottawa River valleys (Quebec/Ontario)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    },
    "AVALANCHE": {
        "id": 12,
        "name": "Avalanche Protocol",
        "description": "Guidelines for preparing for and responding to avalanches, including securing the clinic, evacuating animals if necessary, and ensuring safety in avalanche-prone areas.",
        "disaster_type": "AVALANCHE",
        "created_at": "",
        "common_regions": ['General: Mountain ranges, Ski areas, Steep slopes', 'Canada: British Columbia (Rocky Mountains, Coast Mountains), Alberta (Rocky Mountains), and the Arctic (N.W.T., Yukon)'],
        "preparation_steps": [],
        "response_steps": [],
        "recovery_steps": [],
        "emergency_contacts": [],
        "supplies_needed": [],
        "training_requirements": [],
    }
}