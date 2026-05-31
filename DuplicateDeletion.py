student_data = {
    "id1": {"name": "Tubers93", "class": "V", "subject_integration": "english, math, hacking"},
    
    "id2": {"name": "1x1x1x1", "class": "V", "subject_integration": "english, math, hacking"},

    "id3": {"name": "Tubers93", "class": "V", "subject_integration": "english, math, hacking"},

    "id4": {"name": "Coolkid", "class": "V", "subject_integration": "english, math, hacking"}
}

result = {}
seen_keys = []

for student_id, details in student_data.items():
    unique_key = (details["name"], details["class"], details["subject_integration"])

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[student_id] = details

for k, v in result.items():
    print(k, ":", v)        