import json
import random


def generate_followup_question(user_json):
    """
    Generate a polite follow-up question for missing fields.
    
    Args:
        user_json (str or dict): JSON string or dict with extracted user info
        
    Returns:
        str: A polite question asking for missing information
    """
    # Parse JSON if it's a string
    if isinstance(user_json, str):
        data = json.loads(user_json)
    else:
        data = user_json
    
    # Identify missing fields
    missing_fields = [field for field, value in data.items() if value is None]
    
    # If no missing fields, return completion message
    if not missing_fields:
        return "Thank you! I have all the information needed to check your eligibility for government schemes."
    
    # Generate question based on the first missing field
    field = missing_fields[0]
    
    questions = {
        "age": [
            "Could you please tell me your age?",
            "How old are you?",
            "May I know your age please?"
        ],
        "occupation": [
            "What do you do for a living?",
            "Could you share your occupation?",
            "What is your current profession?"
        ],
        "state": [
            "Which state are you from?",
            "Could you tell me your state of residence?",
            "In which state do you currently live?"
        ],
        "annual_income": [
            "What is your annual income?",
            "Could you share your yearly income?",
            "May I know your annual income in rupees?"
        ]
    }
    
    # Return a random question for variety
    return random.choice(questions.get(field, [f"Could you provide your {field}?"]))


def get_missing_fields_summary(user_json):
    """
    Get a summary of which fields are missing.
    
    Args:
        user_json (str or dict): JSON string or dict with extracted user info
        
    Returns:
        dict: Summary with missing fields list and generated question
    """
    # Parse JSON if it's a string
    if isinstance(user_json, str):
        data = json.loads(user_json)
    else:
        data = user_json
    
    # Identify missing fields
    missing_fields = [field for field, value in data.items() if value is None]
    
    return {
        "missing_fields": missing_fields,
        "question": generate_followup_question(data)
    }


# Example usage
if __name__ == "__main__":
    # Test cases
    test_cases = [
        {
            "age": 25,
            "occupation": None,
            "state": "Maharashtra",
            "annual_income": 200000
        },
        {
            "age": None,
            "occupation": "teacher",
            "state": None,
            "annual_income": None
        },
        {
            "age": 30,
            "occupation": "farmer",
            "state": "Gujarat",
            "annual_income": None
        },
        {
            "age": 45,
            "occupation": "engineer",
            "state": "Karnataka",
            "annual_income": 800000
        }
    ]
    
    print("Conversation Assistant - Test Results\n")
    print("=" * 60)
    
    for i, test_data in enumerate(test_cases, 1):
        print(f"\nTest {i}:")
        print(f"Input JSON: {json.dumps(test_data, indent=2)}")
        
        summary = get_missing_fields_summary(test_data)
        print(f"\nMissing fields: {summary['missing_fields']}")
        print(f"Generated question: {summary['question']}")
        print("-" * 60)
