"""
Complete Government Scheme Chatbot - Final Demo

This demonstrates the complete end-to-end chatbot experience with:
1. Friendly greetings and responses
2. Information extraction
3. Conversational follow-ups
4. Scheme eligibility checking
5. User-friendly explanations with disclaimer

"""

import json
import sys
import io

from extract_info import extract_user_info
from conversation_assistant import generate_followup_question
from response_generator import generate_chatbot_response, generate_welcome_message


# Sample scheme database
SCHEMES = [
    {
        "scheme_name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
        "description": "Financial support for small and marginal farmers",
        "age_min": 18,
        "age_max": 70,
        "occupation": "farmer",
        "income_max": 200000,
        "state": "all",
        "benefits": "Rs. 6,000 per year in three equal installments"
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
    },
    {
        "scheme_name": "Pradhan Mantri Shram Yogi Maandhan",
        "description": "Pension scheme for workers in unorganized sector",
        "age_min": 18,
        "age_max": 40,
        "occupation": ["worker", "laborer", "daily wage worker"],
        "income_max": 180000,
        "state": "all",
        "benefits": "Monthly pension of Rs. 3,000 after 60 years"
    }
]


def check_eligibility(user_data, scheme):
    """Check if user is eligible for a scheme."""
    if "age_min" in scheme and (not user_data.get("age") or user_data["age"] < scheme["age_min"]):
        return False
    if "age_max" in scheme and (not user_data.get("age") or user_data["age"] > scheme["age_max"]):
        return False
    
    if "occupation" in scheme:
        user_occ = user_data.get("occupation", "").lower()
        scheme_occ = scheme["occupation"]
        if isinstance(scheme_occ, list):
            if user_occ not in [occ.lower() for occ in scheme_occ]:
                return False
        else:
            if user_occ != scheme_occ.lower():
                return False
    
    if "income_max" in scheme:
        if not user_data.get("annual_income") or user_data["annual_income"] > scheme["income_max"]:
            return False
    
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
    """Find all eligible schemes."""
    return [scheme for scheme in SCHEMES if check_eligibility(user_data, scheme)]


def chatbot_flow(user_message, state=None):
    """Main chatbot flow with friendly responses."""
    if state is None:
        state = {"age": None, "occupation": None, "state": None, "annual_income": None}
    
    # Extract information
    extracted = json.loads(extract_user_info(user_message))
    
    # Update state
    for field in ["age", "occupation", "state", "annual_income"]:
        if extracted[field] is not None:
            state[field] = extracted[field]
    
    # Check if complete
    missing = [f for f, v in state.items() if v is None]
    
    if missing:
        # Ask for missing info
        return {
            "response": generate_followup_question(state),
            "state": state,
            "complete": False
        }
    else:
        # Find eligible schemes
        eligible = find_eligible_schemes(state)
        response = generate_chatbot_response(eligible_schemes=eligible)
        
        return {
            "response": response,
            "state": state,
            "complete": True,
            "schemes_found": len(eligible)
        }


# Demo
if __name__ == "__main__":
    # Set UTF-8 encoding for Windows
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 80)
    print("GOVERNMENT SCHEME CHATBOT - COMPLETE DEMO")
    print("=" * 80)
    print()
    
    # Welcome
    print("🤖 BOT:", generate_welcome_message())
    print()
    print("=" * 80)
    print()
    
    # Simulate conversation
    conversation = [
        "Hi, I am 28 years old",
        "I work as a farmer",
        "I am from Maharashtra",
        "My income is 1.5 lakh per year"
    ]
    
    state = None
    
    for i, message in enumerate(conversation, 1):
        print(f"👤 USER: {message}")
        print()
        
        result = chatbot_flow(message, state)
        state = result["state"]
        
        print(f"🤖 BOT: {result['response']}")
        print()
        
        if result["complete"]:
            print("=" * 80)
            print(f"✅ Conversation Complete! Found {result['schemes_found']} eligible scheme(s)")
            print("=" * 80)
            break
        else:
            print("-" * 80)
            print()
