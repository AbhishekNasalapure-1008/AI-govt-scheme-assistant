"""
Government Scheme Chatbot - Complete Integration Example

This module demonstrates how to use all three components together:
1. extract_info.py - Extract user information from messages
2. conversation_assistant.py - Generate follow-up questions
3. scheme_explainer.py - Explain scheme eligibility

"""

import json
from extract_info import extract_user_info
from conversation_assistant import generate_followup_question, get_missing_fields_summary
from scheme_explainer import explain_eligibility
from response_generator import generate_chatbot_response, generate_welcome_message


# Sample scheme database
SCHEME_DATABASE = [
    {
        "scheme_name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
        "description": "Financial support for small and marginal farmers",
        "age_min": 18,
        "age_max": 70,
        "occupation": "farmer",
        "income_max": 200000,
        "state": "all",
        "benefits": "Rs. 6,000 per year in three installments"
    },
    {
        "scheme_name": "Pradhan Mantri Mudra Yojana",
        "description": "Loans for small businesses and entrepreneurs",
        "age_min": 18,
        "occupation": ["self-employed", "businessman", "shopkeeper"],
        "income_max": 500000,
        "state": "all",
        "benefits": "Loans up to Rs. 10 lakh at low interest rates"
    },
    {
        "scheme_name": "National Pension Scheme for Traders",
        "description": "Pension scheme for small traders and shopkeepers",
        "age_min": 18,
        "age_max": 60,
        "occupation": ["shopkeeper", "trader", "businessman"],
        "income_max": 150000,
        "state": "all",
        "benefits": "Monthly pension of Rs. 3,000 after 60 years"
    },
    {
        "scheme_name": "Atal Pension Yojana",
        "description": "Pension scheme for unorganized sector workers",
        "age_min": 18,
        "age_max": 40,
        "state": "all",
        "benefits": "Guaranteed pension between Rs. 1,000 to Rs. 5,000 per month"
    }
]


def check_scheme_eligibility(user_data, scheme):
    """Check if user is eligible for a specific scheme."""
    # Check age
    if "age_min" in scheme:
        if not user_data.get("age") or user_data["age"] < scheme["age_min"]:
            return False
    if "age_max" in scheme:
        if not user_data.get("age") or user_data["age"] > scheme["age_max"]:
            return False
    
    # Check occupation
    if "occupation" in scheme:
        user_occ = user_data.get("occupation", "").lower()
        scheme_occ = scheme["occupation"]
        if isinstance(scheme_occ, list):
            if user_occ not in [occ.lower() for occ in scheme_occ]:
                return False
        else:
            if user_occ != scheme_occ.lower():
                return False
    
    # Check income
    if "income_max" in scheme:
        if not user_data.get("annual_income") or user_data["annual_income"] > scheme["income_max"]:
            return False
    
    # Check state
    if "state" in scheme and scheme["state"] != "all":
        user_state = user_data.get("state", "").lower()
        scheme_state = scheme["state"]
        if isinstance(scheme_state, list):
            if user_state not in [s.lower() for s in scheme_state]:
                return False
        else:
            if user_state != scheme_state.lower():
                return False
    
    return True


def find_eligible_schemes(user_data):
    """Find all schemes the user is eligible for."""
    eligible = []
    for scheme in SCHEME_DATABASE:
        if check_scheme_eligibility(user_data, scheme):
            eligible.append(scheme)
    return eligible


def chatbot_conversation(user_message, conversation_state=None):
    """
    Main chatbot function that handles the entire conversation flow.
    
    Args:
        user_message (str): User's input message
        conversation_state (dict): Current state of conversation (optional)
        
    Returns:
        dict: Response with bot message and updated state
    """
    if conversation_state is None:
        conversation_state = {
            "age": None,
            "occupation": None,
            "state": None,
            "annual_income": None
        }
    
    # Step 1: Extract information from user message
    extracted_json = extract_user_info(user_message)
    new_data = json.loads(extracted_json)
    
    # Step 2: Update conversation state with new information
    for field in ["age", "occupation", "state", "annual_income"]:
        if new_data[field] is not None:
            conversation_state[field] = new_data[field]
    
    # Step 3: Check if all information is collected
    missing_fields = [field for field, value in conversation_state.items() if value is None]
    
    if missing_fields:
        # Ask for missing information
        question = generate_followup_question(conversation_state)
        return {
            "bot_message": question,
            "state": conversation_state,
            "complete": False
        }
    else:
        # All information collected, find eligible schemes
        eligible_schemes = find_eligible_schemes(conversation_state)
        
        if eligible_schemes:
            explanation = explain_eligibility(conversation_state, eligible_schemes)
            return {
                "bot_message": explanation,
                "state": conversation_state,
                "complete": True,
                "eligible_schemes": eligible_schemes
            }
        else:
            return {
                "bot_message": "Unfortunately, you don't currently qualify for any schemes in our database based on the information provided. Please check back later or contact your local government office for more assistance.",
                "state": conversation_state,
                "complete": True,
                "eligible_schemes": []
            }


# Example conversation flow
if __name__ == "__main__":
    import sys
    import io
    
    # Set UTF-8 encoding for Windows console
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 70)
    print("GOVERNMENT SCHEME CHATBOT - DEMO")
    print("=" * 70)
    print()
    
    # Simulate a conversation
    conversation_state = None
    
    user_messages = [
        "Hello, I am 28 years old",
        "I am a farmer",
        "I live in Maharashtra",
        "My annual income is 1.5 lakh"
    ]
    
    for i, message in enumerate(user_messages, 1):
        print(f"Turn {i}")
        print(f"User: {message}")
        
        response = chatbot_conversation(message, conversation_state)
        conversation_state = response["state"]
        
        print(f"Bot: {response['bot_message']}")
        print()
        print("-" * 70)
        print()
        
        if response["complete"]:
            print("Conversation completed!")
            if response.get("eligible_schemes"):
                print(f"Found {len(response['eligible_schemes'])} eligible scheme(s)")
            break
