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
    {"item": "Non-perishable food for animals and humans", "quantity": 3, "unit": "day supply"},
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
        "common_regions": [
                            'River Flood-General: River valleys, Coastal areas, Low-lying areas', 
                            'River Flood-Canada: Quebec (St. Lawrence River valley), British Columbia (Fraser Valley, Okanagan), Manitoba (Red River Valley), Atlantic Canada (New Brunswick\'s Saint John River)', 
                            'Flash Flood-General: Urban areas, Mountainous regions, Dry riverbeds', 
                            'Flash Flood-Canada: Alberta (Calgary), British Columbia (Vancouver), Ontario (Toronto), Quebec (Montreal)'
                            ],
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
        "common_regions": ['General: Dry forests, Grasslands, Mountain regions', 
                           'Canada: British Columbia, Alberta (foothills/north), Saskatchewan, Manitoba, Ontario, Quebec, and the Northwest Territories'
                           ],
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
        "common_regions": ['General: Desert areas, Urban centers, Southern regions', 
                           'Canada: British Columbia (interior and coastal), Prairies (Alberta, Saskatchewan), Southern Ontario, Quebec, and increasingly, the Arctic'
                           ],
        "preparation_steps": [
            "Ensure the clinic has adequate backup cooling systems (air conditioning, fans, shade structures) and backup power for these systems. Test and maintain systems before the heatwave season.",
            "Set up a heat stress monitoring protocol for animals, including regular checks for signs of heat stress.",
            "Train staff to recognize signs of heat stress in animals (excessive panting, drooling, lethargy, vomiting, collapse).",
            "Flag brachycephalic breeds (e.g., Bulldogs, Pugs) and animals with pre-existing conditions (e.g., heart disease, obesity) as high-risk for heat stress.",
            "Stock up on water and electrolyte solutions for animals.",
            "Create ventilated shaded areas and cooling stations for animals both indoors and outdoors.",
            "Develop a communication plan to inform clients about heatwave precautions for their pets.",
            "Schedule regular breaks for staff to prevent heat-related illnesses.",
        ],
        "response_steps": [
            "Monitor local heat advisories and follow any public health recommendations.",
            "Schedule walks, procedures, and transport for early mornings and evenings",
            "Ensure all animals have access to fresh water and shaded areas.",
            "Limit outdoor activities for animals during peak heat hours (typically 10 a.m. to 4 p.m.).",
            "Keep indoors temperature at a safe level for all animals, ideally below 26°C (78°F), and monitor hourly.",
            "Use cooling mats, fans, or air conditioning to help regulate animal body temperature.",
            "Cool animals gradually with cool water, damp towels or fans, but avoid ice-cold water which can cause shock.",
            "Watch for signs of heat stress in animals and provide immediate care if symptoms are observed.",
            "Treat heatstroke as an emergency: panting, drooloing, vomiting, lethargy, collapse, seizures, or red/purple gums. Move the animal to a cool area and provide immediate veterinary care.",
            "Keep detailed records of any animals showing signs of heat stress and the interventions provided.",
        ],
        "recovery_steps": [
            "Assess any animals that experienced heat stress for ongoing or delayed health issues.",
            "Check equipment and cooling systems for any damage or malfunctions during the heatwave.",
            "Document the incident and review the response to identify areas for improvement.",
            "Restock supplies and ensure cooling systems are ready for future heatwaves.",
            "Provide support and counseling to staff and clients affected by the heatwave.",
        ],
        "emergency_contacts": [
            {"name": "Provincial Health or Public Health Office", "phone": "[Insert number]", "type": "Health"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Portable fans and cooling mats", "quantity": 5, "unit": "units"},
            {"item": "Electrolyte solutions for animals", "quantity": 2, "unit": "liters"},
            {"item": "Water bowls and hydration stations", "quantity": 10, "unit": "units"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Heatwave response and animal care procedures for staff",
            "Safe handling of animals during heatwaves and heat stress situations",
            "Use of cooling equipment and hydration techniques",
            "First aid and CPR for animals affected by heat stress",
            "Zoonotic disease prevention and hygiene practices during heatwaves",
            *COMMON_TRAINING,
        ],
    },
    "POWER_OUTAGE": {
        "id": 4,
        "name": "Power Outage Protocol",
        "description": "Steps to maintain clinic operations during power outages, including backup power solutions, securing perishable supplies, and ensuring animal safety.",
        "disaster_type": "POWER_OUTAGE",
        "created_at": "",
        "common_regions": [
                            'General: All regions, Areas prone to storms, Remote areas', 
                            'Canada: Ontario and Quebec (ice storms/storms), Atlantic Canada (hurricanes/winter storms), and British Columbia (wind/ice)'
                            ],
        "preparation_steps": [
            "Identify and test backup power sources",
            "Size and maintain a generator or battery backup system for critical equipment (e.g., incubators, ventilators, refrigeration units).",
            "Test and maintain uninterruptible power supplies (UPS) for essential electronics.",
            "Identify which animals and equipment require continuous power and prioritize them for backup power.",
            "Secure perishable supplies and medications",
            "Keep a backup cold storage plan for vaccines and medications that require refrigeration eg. ice packs.",
            "Ensure animal enclosures are properly ventilated and shaded",
            "Establish communication protocols with staff and emergency services"
        ],
        "response_steps": [
            "Activate backup power systems. Switch to generator or battery backup for critical equipment and ensure proper operation.",
            "Monitor temperature-sensitive medications and vaccines, and move them to backup refrigeration if necessary.",
            "Prioritize power for critical patients, then for essential clinic operations and equipment, and then for non-critical areas eg lighting.",
            "Keep refrigerators and freezers closed as much as possible to maintain temperature and record temperatures every hour.",
            "Do not run gasoline or propane generators indoors or in enclosed spaces to avoid carbon monoxide poisoning.",
            "Move critically ill or injured animals to areas with backup power or to partner clinics if necessary or if outage is expected to be prolonged.",
            "Communicate with staff and clients about the situation",
            "Document any incidents or issues that arise during the outage"
        ],
        "recovery_steps": [
            "Restart equipment and systems one piece at a time and confirm they work properly before moving on to the next or resuming care.",
            "Assess the impact of the outage on clinic operations and animal welfare",
            "Check refrigerated drugs and vaccines for temperature excursions against temperature logs before use, and document any issues.",
            "Inspect generators, UPS systems, and other backup power equipment for damage or maintenance needs and refuel as needed.",
            "Restock supplies and medications as needed",
            "Review and update emergency protocols based on lessons learned"
        ],
        "emergency_contacts": [
            {"name": "Local utility company", "phone": "[Insert number]", "type": "Utility"},
            {"name": "Generator service provider", "phone": "[Insert number]", "type": "Service"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Backup generator or battery backup system", "quantity": 1, "unit": "unit"},
            {"item": "Fuel for generator (gasoline, propane, diesel)", "quantity": 20, "unit": "liters"},
            {"item": "Uninterruptible power supply (UPS) for critical electronics", "quantity": 2, "unit": "units"},
            {"item": "Temperature monitoring devices for refrigerators and freezers", "quantity": 2, "unit": "units"},
            {"item": "Ice packs or cold storage solutions for medications and vaccines", "quantity": 10, "unit": "units"},
            {"item": "Extension cords and power strips", "quantity": 5, "unit": "units"},
            {"item": "Portable lighting (flashlights, lanterns, headlamps)", "quantity": 5, "unit": "units"},
            {"item": "portable oxygen supply and delivery system for animals", "quantity": 1, "unit": "set"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Power outage response and backup power procedures for staff",
            "Generator startup, shutdown, and maintenance, and transfer switch procedures",
            "Use of backup generators, UPS systems, and temperature monitoring devices",
            "First aid and CPR for animals during power outages",
            "Carbon monoxide safety and generator operation training for staff",
            "Zoonotic disease prevention and hygiene practices during power outages",
            *COMMON_TRAINING,
        ],
    },
    "AIR_POLLUTION": {
        "id": 5,
        "name": "Air Pollution Protocol",
        "description": "Guidelines for protecting animals from poor air quality, including monitoring air quality levels, providing indoor shelter, and minimizing outdoor activities.",
        "disaster_type": "AIR_POLLUTION",
        "created_at": "",
        "common_regions": [
                            'General: Industrial areas, Major cities, Valley regions', 
                            'Canada: B.C., Alberta, Saskatchewan, Manitoba, Northwest Territories, and Northern Ontario/Quebec (wildfire smoke), Ontario and Quebec (urban smog)'
                            ],
        "preparation_steps": [
            "Subscribe to and monitor local air quality alerts and monitoring services",
            "For Canada, use the Air Quality Health Index (AQHI) provided by Environment and Climate Change Canada",
            "Upgrade HVAC systems with high-efficiency particulate air (HEPA) filters (at least MERV 13) and ensure proper maintenance and filter replacement",
            "Fit test N95 respirators for staff and ensure proper training on their use",
            "Plan for indoor only care especially for animals with respiratory conditions or those sensitive to air pollution eg brachycephalic breeds",
            "Seal and reinforce air intake points where possible to reduce infiltration of outdoor air pollutants",
        ],
        "response_steps": [
            "Implement air quality monitoring systems",
            "Set indoor only care when AQHI is 7 or higher, and provide indoor shelter for animals during high pollution events",
            "Close windows and doors and switch to HVAC recirculation mode.",
            "Minimize outdoor activities for animals during poor air quality periods",
            "Watch sensitive animals for signs of respiratory distress (coughing, wheezing, rapid breathing, lethargy, eye/nasal discharge) and provide supportive care as needed",
            "Require staff to wear respirators when working outside or in areas with poor air quality.",
        ],
        "recovery_steps": [
            "Assess the impact of the air pollution on animal welfare",
            "Replace HVAC filters and clean air ducts after heavy exposure.",
            "Monitor animals for delayed respiratory issues and provide follow-up care as needed",
            "Test indoor air quality if odors or particulate matter persist after the event",
            "Record exposure duration and any health issues for future reference and planning",
            "Review and update emergency protocols based on lessons learned"
        ],
        "emergency_contacts": [
            {"name": "Local Public Health Unit", "phone": "[Insert number]", "type": "Health"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "N95 respirators", "quantity": 5, "unit": "units"},
            {"item": "HVAC filters (HEPA or MERV 13)", "quantity": 2, "unit": "units"},
            {"item": "Portable HEPA air purifiers", "quantity": 2, "unit": "units"},
            {"item": "Saline solution and nebulizers", "quantity": 2, "unit": "liters"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Air pollution response and indoor care procedures for staff",
            "Use of N95 respirators and air filtration systems",
            "Recognition of respiratory distress in animals and appropriate interventions",
            "First aid and CPR for animals affected by respiratory distress",
            "Zoonotic disease prevention and hygiene practices during air pollution events",
            *COMMON_TRAINING,
        ],
    },
    "EROSION": {
        "id": 6,
        "name": "Erosion Protocol",
        "description": "Measures to prevent and mitigate erosion around the clinic, including proper drainage, soil stabilization techniques, and protecting vulnerable areas.",
        "disaster_type": "EROSION",
        "created_at": "",
        "common_regions": [
                            'General: Coastal areas, Beachfront properties, Islands', 
                            'Canada: Atlantic Canada (Prince Edward Island, Nova Scotia, Newfoundland and Labrador), and the Arctic coast (e.g., Tuktoyaktuk, N.W.T.)'
                            ],
        "preparation_steps": [
            "Assess the clinic's location and identify areas prone to erosion, such as slopes, riverbanks, or coastal areas.",
            "Have a professional engineer or geotechnical expert evaluate the site and recommend erosion control measures.",
            "Implement proper surface drainage systems and direct runoff to redirect water away from vulnerable areas.",
            "Use soil stabilization techniques, such as planting vegetation, installing retaining walls, or using erosion control blankets.",
            "Regularly inspect and maintain drainage systems and erosion control measures.",
            "Avoid construction or landscaping activities that may exacerbate erosion, especially during rainy seasons.",
            "Mark and secure any areas that are at risk of collapse or landslides, and restrict access to these areas.",
            "Develop a contingency plan for relocating animals and equipment in case of severe erosion or landslides.",
            "Train staff on erosion prevention measures and emergency response procedures.",
        ],
        "response_steps": [
            "Monitor weather forecasts and erosion warnings, and be prepared to implement contingency plans if necessary.",
            "Keep animals out of paddocks and runs that show cracks, subsidence, or other signs of instability.",
            "Shut off utilities and fuel lines near eroded areas.",
            "Move animals and equipment to safer grounds before erosionreaches them.",
            "Check fencing, retaining walls, and other structures for damage, instability or shifts that could let animals escape.",
            "Stay out of areas with active movement until a professional assesses the situation, and follow any evacuation orders issued by local authorities.",
            "Communicate with staff, clients, and local authorities about the situation and any necessary precautions.",
        ],
        "recovery_steps": [
            "Coordinate with local authorities and have a professional engineer or geotechnical expert evaluate the site and recommend repairs or reinforcements.",
            "Repair or reinforce drainage systems, retaining walls, and other erosion control measures as recommended by experts.",
            "Remove hazards from pastures and runs, such as exposed wires, holes, and sharp debris",
            "Replant vegetation or implement additional soil stabilization techniques to prevent further erosion.",
            "Check animals for injuries or stress related to the erosion event and provide necessary medical care.",
            "Review and update emergency protocols based on lessons learned from the erosion event.",
        ],
        "emergency_contacts": [
            {"name": "Local Municipal Office or Public Works Department", "phone": "[Insert number]", "type": "Municipal"},
            {"name": "Geotechnical or Civil Engineering Consultant", "phone": "[Insert number]", "type": "Engineering"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Sandbags or erosion control bags and blankets", "quantity": 20, "unit": "bags"},
            {"item": "Soil stabilization materials (e.g., geotextiles, mulch)", "quantity": 5, "unit": "units"},
            {"item": "Temporary fencing or barriers", "quantity": 10, "unit": "units"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Erosion prevention and mitigation procedures for staff",
            "Safe handling of animals during erosion events",
            "Recognition of signs of soil instability and appropriate interventions",
            "Site hazards recognition for slopes, banks and unstable ground",
            "Zoonotic disease prevention and hygiene practices during erosion events",
            *COMMON_TRAINING,
        ],
    },
    "HURRICANE": {
        "id": 7,
        "name": "Hurricane Protocol",
        "description": "Steps to take in the event of a hurricane, including securing the clinic, evacuating animals if necessary, and preparing for power outages.",
        "disaster_type": "HURRICANE",
        "created_at": "",
        "common_regions": [
                            'General: Coastal regions, Islands, Tropical areas', 
                            'Canada: Atlantic Canada (Nova Scotia, New Brunswick, Newfoundland and Labrador), and occasionally Quebec and Ontario (remnants of hurricanes)'
                            ],
        "preparation_steps": [
            "Monitor weather forecasts and hurricane warnings, and have an evacuation plan in place for animals, staff, and clients.",
            "Install Storm shutters or rated impact protectors on windows and doors, and secure outdoor equipment and structures.",
            "Stock up on emergency supplies, including food, water, medications, and first aid kits for at least 72 hours.",
            "Ensure backup power sources are available and functional, such as generators, fuel or battery backups for at least 72 hours.",
            "Designate an interior windowless room or area as a safe shelter for animals and staff.",
            "Develop a communication plan to keep staff and clients informed during the hurricane.",
            "Train staff on hurricane response procedures and animal handling during emergencies.",
            "Establish agreements with partner clinics or boarding facilities for temporary relocation of animals if evacuation is necessary.",
            "Create a checklist for securing the clinic and animals before the hurricane arrives, including shutting off utilities and securing outdoor equipment.",
        ],
        "response_steps": [
            "Follow evacuation orders and move animals to designated safe locations or partner clinics. Do not stay in a surge zone.",
            "If sheltering in place, move staff and animals to the designated interior windowless room or area, and ensure they have access to food, water, and necessary medications.",
            "Treat all downed power lines as live and avoid contact. Report them to the local utility company.",
            "Keep an animal and staff inventory (head count) and log any movements or changes in condition hourly.",
            "Monitor local weather updates and follow instructions from authorities.",
            "Communicate with staff and clients about the situation and any necessary precautions.",
        ],
        "recovery_steps": [
            "Assess the extent of damage to the clinic and surrounding areas, and document any damage for insurance claims.",
            "Coordinate with local authorities and emergency services to ensure a safe return to the clinic.",
            "Inspect the facility for structural damage, water intrusion, and electrical hazards before resuming operations.",
            "Clean and disinfect the clinic thoroughly, including floors, walls, equipment, kennels, tables and supplies; Discard porous items that contacted floodwater.",
            "Follow boil-water advisories till water is confirmed safe for use",
            "Check all medical records, medications, refrigerated products and vaccines for water damage or contamination, and/or temperature excursions before use.",
            "Examine all animals for signs of illness or injury especially those that may have been exposed to contaminated water or debris, and provide necessary medical care.",
            "Restock supplies and medications as needed.",
            "Provide support and counseling to staff and clients affected by the hurricane.",
        ],
        "emergency_contacts": [
            {"name": "Local utility company", "phone": "[Insert number]", "type": "Utility"},
            {"name": "Partner clinic or boarding facility", "phone": "[Insert number]", "type": "Clinic/Boarding"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Storm shutters or rated impact protectors eg plywood", "quantity": 10, "unit": "units"},
            {"item": "Sandbags or flood barriers", "quantity": 20, "unit": "bags"},
            {"item": "Tarps or waterproof covers", "quantity": 5, "unit": "units"},
            {"item": "Bottled water", "quantity": 70, "unit": "liters"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Hurricane response and evacuation procedures for staff",
            "Use of storm shutters, sandbags, and flood barriers",
            "Shelter in place procedures and headcount tracking",
            "Zoonotic disease prevention and hygiene practices during hurricanes",
            *COMMON_TRAINING,
        ],
    },
    "TORNADO": {
        "id": 8,
        "name": "Tornado Protocol",
        "description": "Guidelines for preparing for and responding to tornadoes, including identifying safe areas within the clinic and protecting animals from flying debris.",
        "disaster_type": "TORNADO",
        "created_at": "",
        "common_regions": [
                            'General: Plains, Midwest, Southern states', 
                            'Canada: Southern Ontario, Quebec, and the Prairies (Alberta, Saskatchewan, Manitoba)'
                            ],
        "preparation_steps": [
            "Identify and designate a safe area within the clinic, usually the lowest windowless interior room such as a basement or interior room without windows.",
            "Keep carriers, leashes, and first aid kits readily available in or near the designated safe area for quick access during a tornado warning.",
            "Develop a tornado response plan that includes procedures for moving animals to the designated safe area, and ensure all staff are trained on the plan.",
            "Confirm that every animal has a secure identification method (microchip, collar with ID tag) in case of separation during a tornado.",
            "Secure outdoor equipment, kennels, and structures to prevent them from becoming flying debris during a tornado.",
            "Keep emergency supplies, including food, water, medications, and first aid kits, readily available in the designated safe area.",
            "Run emergency tornado drills with staff at least twice a year."
        ],
        "response_steps": [
            "Monitor local tornado warnings and alerts, and move animals and staff to the designated safe area immediately when a warning is issued.",
            "Keep animals calm and secure in carriers or enclosures and cover carriers with blankets or towels.",
            "Avoid windows and exterior walls, stay low to the ground, and protect your head and neck.",
            "Maintain communication with staff and clients, providing updates on the situation as needed.",
            "Do not leave the shelter area until the warning is ended and the building is considered safe be authorities."
        ],
        "recovery_steps": [
            "Assess the extent of damage to the clinic and surrounding areas, and document any damage for insurance claims.",
            "Coordinate with local authorities and emergency services to ensure a safe return to the clinic.",
            "Inspect the facility for structural damage, water intrusion, and electrical hazards before resuming operations.",
            "Treat cuts, abrasions, and injuries sustained during the tornado.",
            "Check for lost animals and check microchips and collars for owner information.",
            "Restock supplies and medications as needed.",
            "Provide support and counseling to staff and clients affected by the tornado."
        ],
        "emergency_contacts": [
            {"name": "Local Animal Control or Shelter", "phone": "[Insert number]", "type": "Animal Services"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Emergency supplies (food, water, medications, first aid kits)", "quantity": 1, "unit": "set"},
            {"item": "Extra Carriers and leashes", "quantity": 10, "unit": "units"},
            {"item": "Blankets or towels", "quantity": 10, "unit": "units"},
            {"item": "Weather radio or alert system", "quantity": 1, "unit": "unit"},
            *COMMON_SUPPLIES,
        ],
        "training_requirements": [
            "Tornado response and shelter procedures for staff",
            "Search and reunification procedures for lost animals",
            *COMMON_TRAINING
        ],
    },
    "COLD_WAVE": {
        "id": 9,
        "name": "Cold Wave Protocol",
        "description": "Measures to take during cold waves, such as ensuring adequate heating for animals, providing warm shelter, and monitoring for signs of hypothermia.",
        "disaster_type": "COLD_WAVE",
        "created_at": "",
        "common_regions": [
                            'General: Northern regions, Mountainous areas, Continental interiors', 
                            'Canada: Northern Ontario, Quebec, the Prairies (Alberta, Saskatchewan, Manitoba), and the Arctic (N.W.T., Nunavut)'
                            ],
        "preparation_steps": [
            "Ensure the clinic has adequate backup heating systems (space heaters, radiant heaters, heat lamps) and backup power for these systems. Test and maintain systems before the cold wave season.",
            "Set up a hypothermia monitoring protocol for animals, including regular checks for signs of hypothermia and minimum indoor temperature thresholds.",
            "Train staff to recognize signs of hypothermia in animals (shivering, lethargy, weakness, pale or blue gums).",
            "Insulate pipes and protect water lines in exposed areas.",
            "Stock up on warm bedding, blankets, and heating pads for animals.",
            "Create insulated and heated areas for animals both indoors and outdoors.",
            "Develop a communication plan to inform clients about cold wave precautions for their pets.",
            "Schedule regular breaks for staff to prevent cold-related illnesses.",
            "Plan for staff overnight stays if roads may be closed."
        ],
        "response_steps": [
            "Monitor local cold wave advisories and follow any public health recommendations.",
            "Ensure all animals have access to warm shelter and bedding.",
            "Check that water sources are not frozen.",
            "Never leave animals unattended in vehicles.",
            "Limit outdoor activities for animals during extreme cold periods.",
            "Bring outdoor animals inside, including barn and working animals during this period.",
            "Keep indoor temperature at a safe level for all animals, ideally above 18°C (65°F), and monitor hourly.",
            "Use heating pads or heat lamps to help regulate animal body temperature, but ensure they are used safely to prevent burns.",
            "Watch for signs of hypothermia in animals and provide immediate care if symptoms are observed.",
            "Treat hypothermia as an emergency: shivering, lethargy, weakness, pale or blue gums. Move the animal to a warm area and provide immediate veterinary care.",
            "Keep detailed records of any animals showing signs of hypothermia and the interventions provided.",
        ],
        "recovery_steps": [
            "Assess any animals that experienced hypothermia for ongoing or delayed health issues.",
            "Check ears, tails, paws and skin for frostbite, and treat with gradual rewarming",
            "Check heating equipment and ventilation systems for any damage or malfunctions during the cold wave.",
            "Check for frozen or burst pipes",
            "Document the incident and review the response to identify areas for improvement.",
            "Restock supplies and ensure heating systems are ready for future cold waves.",
            "Warn Clients about anti-freeze and de-icing salts which are toxic to pets.",
            "Provide support and counseling to staff and clients affected by the cold wave.",
        ],
        "emergency_contacts": [
            {"name": "Heating system service provider", "phone": "[Insert number]", "type": "Service"},
            {"name": "Poison control centre", "phone": "[Insert number]", "type": "Toxicology"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Heated pads or heated bedding", "quantity": 6, "unit": "units"},
            {"item": "Warm blankets and insulated bedding", "quantity": 20, "unit": "units"},
            {"item": "Pipe insulation and heat tape", "quantity": 1, "unit": "set"},
            {"item": "Warm water bottles and towels", "quantity": 10, "unit": "units"},
            *COMMON_SUPPLIES
        ],
        "training_requirements": [
            "Recognition and rewarming of hypothermia and frostbite",
            "Safe and gradual warming techniques"
            *COMMON_TRAINING
        ],
    },
    "BLIZZARD": {
        "id": 10,
        "name": "Blizzard Protocol",
        "description": "Guidelines for preparing for and responding to blizzards, including securing the clinic, providing warm shelter for animals, and monitoring for signs of hypothermia.",
        "disaster_type": "BLIZZARD",
        "created_at": "",
        "common_regions": [
                            'General: Northern states, Mountain regions, Great Lakes area', 
                            'Canada: Ontario, Quebec, the Prairies (Alberta, Saskatchewan, Manitoba), and the Arctic (N.W.T., Nunavut)'
                            ],
        "preparation_steps": [
            "Arrange a snow removal contract and confirm access routes to the clinic",
            "Keep a reliable backup generator and an adequate fuel supply on site for heat and critical care",
            "Pre-stock supplies for at least 72 hours (preferably one week), including food, bedding, and medications.",
            "Arrange overnight accommodation for staff who live far away",
            "Have a plan for staff to shelter in place at the clinic if necessary, including food, water, and bedding for staff.",
            "Set a closure policy and a staff communication tree for storms",
            "Monitor weather forecasts and issue early warnings to staff and clients."
        ],
        "response_steps": [
            "Close early when the forecast shows whiteout conditions or road closures",
            "Activate the ICS and Emergency Coordinator, if available.",
            "If a blizzard warning is issued, close the clinic to non-essential services and reschedule appointments where possible.",
            "Provide emergency care only for animals that cannot wait",
            "Ensure all animals are indoors and warm; provide extra bedding and monitor temperatures.",
            "Keep exhaust vents and furnace flues clear of snow to prevent carbon monoxide buildup",
            "If staff are unable to leave, activate the shelter-in-place plan.",
            "Monitor the generator and fuel levels; conserve power if necessary.",
            "Notify clients and partner clinics of clinic's status/closure and emergency contact arrangements via phone and social media.",
        ],
        "recovery_steps": [
            "Once the storm has passed, assess the building for damage (e.g., roof snow load, frozen pipes).",
            "Clear snow from exhaust vents, flues, access routes and vents before restarting heating",
            "Check on the health of all animals, especially those that may have been stressed by the cold.",
            "Check animals for frostbite and cold stress, and treat with gradual rewarming",
            "Restock supplies and review staff safety performance",
            "Contact clients about rescheduled appointments and outstanding care",
            "Debrief with staff and update the blizzard plan."
        ],
        "emergency_contacts": [
            {"name": "Snow removal or road maintenance contractor", "phone": "[Insert number]", "type": "Service"},
            {"name": "Local utility company", "phone": "[Insert number]", "type": "Utility"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Snow shovels and ice melt (pet-safe)", "quantity": 2, "unit": "units"},
            {"item": "Carbon monoxide detectors", "quantity": 2, "unit": "units"},
            {"item": "Fuel for heating and generator", "quantity": 100, "unit": "litres"},
            {"item": "Heated pads or heated bedding", "quantity": 6, "unit": "units"},
            {"item": "Warm blankets and insulated bedding", "quantity": 20, "unit": "units"},
        ],
        "training_requirements": [
            "Carbon monoxide safety and generator operation",
            "Winter driving and staff safety procedures",
            "Blizzard shelter-in-place training for staff",
            "Backup generator and snow removal equipment training",
            "Recognition and Management of Hypothermia and Frostbite in animals.",
            "Annual drill to test the clinic's blizzard response."
            *COMMON_TRAINING
        ],
    },
    "EARTHQUAKE": {
        "id": 11,
        "name": "Earthquake Protocol",
        "description": "Steps to take in the event of an earthquake, including securing the clinic, evacuating animals if necessary, and ensuring structural safety.",
        "disaster_type": "EARTHQUAKE",
        "created_at": "",
        "common_regions": [
                            'General: Fault lines, Pacific Ring of Fire, Tectonic plate boundaries', 
                            'Canada: British Columbia (west coast), Yukon, the Arctic (N.W.T.), the Saint Lawrence and Ottawa River valleys (Quebec/Ontario)'
                            ],
        "preparation_steps": [
            "Have a structural engineer assess the building against seismic codes and the building's seismic resilience if in a high-risk zone..",
            "Secure cages, heavy shelving, cabinets, and heavy equipment such as anesthesia machines and X-ray unitsto walls/ground.",
            "Identify safe spots in each room (under sturdy furniture, against interior walls) and dangerous spots (near windows, tall furniture).",
            "Fit latches or locks on cabinets holding drugs and anesthetic gases",
            "Store animals in secured carriers or cages rather than open runs",
            "Shut-off valves for gas and water should be labelled and accessible",
            "Conduct regular 'Drop, Cover, and Hold On' drills with all staff.",
            "Develop a plan for post-earthquake evacuation and a meeting location for staff.",
        ],
        "response_steps": [
            "Drop, cover, and hold on; do not run outdoors during shaking",
            "During the shaking: Drop to the ground, take cover under a sturdy desk or table, and hold on until the shaking stops. Stay away from windows and tall furniture.",
            "After shaking stops, activate the ICS and Emergency Coordinator if available and check staff for injuries and provide first aid",
            "Secure animals in carriers, then check them for injuries",
            "Shut off gas if you smell gas or hear hissing; leave the building if needed",
            "Expect aftershocks and repeat the drop-cover-hold response",
            "Evacuate the building if authorities deem it safe to do so, using stairs (not elevators). Assist animals and people with disabilities.",
            "Account for all staff and animals at the designated meeting location.",
            "Do not re-enter the building until it has been declared safe by authorities."
        ],
        "recovery_steps": [
            "Do not re-enter until a structural inspection for damage, gas leaks, and electrical hazards is complete",
            "Clean up spilled drugs and chemicals using the hazardous materials procedure",
            "Check animals for crush injuries, lacerations, and stress",
            "Replace broken containers and check drug inventory for losses",
            "Expect aftershocks; be prepared to 'Drop, Cover, and Hold On' again.",
            "Document all damage with photographs and video for insurance claims.",
            "Assess the psychological impact on staff and animals.",
            "Review and update the earthquake preparedness plan based on lessons learned."
        ],
        "emergency_contacts": [
            {"name": "Natural Resources Canada earthquake information", "phone": "See earthquakescanada.nrcan.gc.ca", "type": "Information"},
            {"name": "Structural engineer", "phone": "[Insert number]", "type": "Engineering"},
            {"name": "Local utility company", "phone": "[Insert number]", "type": "Utility"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Hard hats and work gloves", "quantity": 4, "unit": "sets"},
            {"item": "Spill kit for drugs and chemicals", "quantity": 1, "unit": "kit"},
            {"item": "Wrench or tool for shutting off gas and water", "quantity": 1, "unit": "unit"},
            {"item": "Extra Carriers and leashes", "quantity": 10, "unit": "units"},
            {"item": "Blankets or towels", "quantity": 10, "unit": "units"},
            {"item": "Weather radio or alert system", "quantity": 1, "unit": "unit"},
            {"item": "Whistle to signal for help", "quantity": 1, "unit": "unit"},
            *COMMON_SUPPLIES
        ],
        "training_requirements": [
            "Drop, cover, and hold on drills",
            "Hazardous material spill response for drugs and anesthetic gases",
            "Evacuation plan and the location of the meeting point training",
            "Post-earthquake safety training, including how to shut off gas and electricity.",
            *COMMON_TRAINING
        ],
    },
    "AVALANCHE": {
        "id": 12,
        "name": "Avalanche Protocol",
        "description": "Guidelines for preparing for and responding to avalanches, including securing the clinic, evacuating animals if necessary, and ensuring safety in avalanche-prone areas.",
        "disaster_type": "AVALANCHE",
        "created_at": "",
        "common_regions": [
                            'General: Mountain ranges, Ski areas, Steep slopes', 
                            'Canada: British Columbia (Rocky Mountains, Coast Mountains), Alberta (Rocky Mountains), and the Arctic (N.W.T., Yukon)'
                            ],
        "preparation_steps": [
            "Check the clinic's location against avalanche hazard maps from Avalanche Canada",
            "If the clinic is in an avalanche-prone area, have a professional avalanche risk assessment conducted for the site.",
            "Monitor local avalanche bulletins and be prepared to evacuate when the risk is high.",
            "Identify safe shelter away from avalanche paths and develop an evacuation plan that includes a route to safe terrain outside the avalanche runout zone.",
            "Plan alternate access routes in case roads close",
            "Require avalanche safety training for staff who travel to remote animal calls",
            "Assemble a winter 'go-kit' with extra warm clothing, blankets, and supplies for staff and animals.",
            "Ensure the clinic has a means of communication (e.g., satellite phone) that works if landlines and cell towers are down."
            "Carry avalanche rescue gear (beacon, probe, shovel) for field trips in avalanche terrain",
        ],
        "response_steps": [
            "Monitor avalanche bulletins at avalanche.ca and local road conditions",
            "If an avalanche warning is issued for the area, activate the ICS and consider pre-emptive evacuation if the risk is extreme and evacuation is deemed safe by authorities.",
            "Avoid travel through avalanche paths during high-hazard warnings",
            "Shelter in the safest interior room away from slopes if an avalanche threatens",
            "Keep animals indoors and monitor for signs of injury or stress",
            "Do not attempt rescue in avalanche terrain without training and proper gear",
            "If anyone is caught in the avalanche, initiate a search and rescue, call for professional help immediately.",
            "Provide emergency medical care to any injured animals or people."
        ],
        "recovery_steps": [
            "Do not return to the clinic until the area has been declared safe by avalanche professionals.",
            "Clear snow from vents, flues, and entrances; check for carbon monoxide before restarting heat",
            "Assess the building and access roads for damage before re-entry",
            "Treat animals and staff for cold injuries and trauma",
            "Report avalanche damage to local authorities and update the hazard map",
            "Document damage for insurance.",
            "Provide ongoing care for animals that were injured or stressed.",
            "Review and update the avalanche preparedness plan."
        ],
        "emergency_contacts": [
            {"name": "Avalanche Canada", "phone": "See avalanche.ca", "type": "Avalanche forecasting"},
            {"name": "Local search and rescue", "phone": "[Insert number]", "type": "Rescue"},
            *COMMON_CONTACTS
        ],
        "supplies_needed": [
            {"item": "Avalanche beacons, probes, and shovels", "quantity": 4, "unit": "sets"},
            {"item": "Thermal blankets", "quantity": 10, "unit": "units"},
            {"item": "Snow removal tools for vents and entrances", "quantity": 2, "unit": "units"},
            {"item": "Weather radio or alert system", "quantity": 1, "unit": "unit"},
            *COMMON_SUPPLIES
        ],
        "training_requirements": [
            "Avalanche Skills Training (AST 1) for field staff",
            "Companion rescue with beacon, probe, and shovel",
            "Avalanche evacuation plan training and the location of safe zones.",
            "Rapid evacuation in the event of an avalanche warning drills at least once yearly."
            *COMMON_TRAINING
        ],
    }
}