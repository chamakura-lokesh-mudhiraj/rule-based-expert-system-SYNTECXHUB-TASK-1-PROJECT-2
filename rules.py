rules = [
    {
        "if": ["fever", "cough"],
        "then": "flu"
    },
    {
        "if": ["flu", "body_pain"],
        "then": "severe_flu"
    },
    {
        "if": ["headache", "sensitivity_to_light"],
        "then": "migraine"
    },
    {
        "if": ["stomach_pain", "vomiting"],
        "then": "food_poisoning"
    }
]