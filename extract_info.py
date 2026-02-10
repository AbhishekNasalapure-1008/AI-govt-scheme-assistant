import re
import json


def extract_user_info(user_message):
    """
    Extract user information from a message for government scheme chatbot.
    
    Args:
        user_message (str): The user's input message
        
    Returns:
        str: JSON string with extracted fields
    """
    result = {
        "age": None,
        "occupation": None,
        "state": None,
        "annual_income": None
    }
    
    # Extract age
    age_patterns = [
        r'\b(\d{1,3})\s*(?:years?|yrs?)\s*old\b',
        r'\bage\s*(?:is\s*)?(\d{1,3})\b',
        r'\b(\d{1,3})\s*(?:year|yr)\b',
        r'\bI\s*am\s*(\d{1,3})\b'
    ]
    for pattern in age_patterns:
        match = re.search(pattern, user_message, re.IGNORECASE)
        if match:
            result["age"] = int(match.group(1))
            break
    
    # Extract occupation
    occupation_keywords = [
        'farmer', 'farming', 'teacher', 'teaching', 'doctor', 'engineer', 'student', 'businessman',
        'self-employed', 'employed', 'unemployed', 'retired', 'homemaker',
        'laborer', 'worker', 'professional', 'artisan', 'shopkeeper',
        'government employee', 'private employee', 'daily wage worker'
    ]
    occupation_patterns = [
        r'\boccupation\s*(?:is\s*)?:?\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|\bwith\b|$)',
        r'\bI\s*am\s*a\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|\bwith\b|$)',
        r'\bwork\s*as\s*a?\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|\bwith\b|$)',
        r'\bjob\s*(?:is\s*)?:?\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|\bwith\b|$)'
    ]
    
    # First, try pattern matching
    for pattern in occupation_patterns:
        match = re.search(pattern, user_message, re.IGNORECASE)
        if match:
            occupation = match.group(1).strip().lower()
            # Check if it matches known keywords
            for keyword in occupation_keywords:
                if keyword in occupation:
                    result["occupation"] = keyword if keyword != 'farming' else 'farmer'
                    break
            if result["occupation"] is None:
                result["occupation"] = occupation
            break
    
    # If no pattern match, check if the entire message is just an occupation keyword
    if result["occupation"] is None:
        message_lower = user_message.lower().strip()
        for keyword in occupation_keywords:
            if keyword == message_lower or keyword in message_lower:
                result["occupation"] = keyword if keyword != 'farming' else 'farmer'
                break
    
    # Extract state
    indian_states = [
        'andhra pradesh', 'arunachal pradesh', 'assam', 'bihar', 'chhattisgarh',
        'goa', 'gujarat', 'haryana', 'himachal pradesh', 'jharkhand', 'karnataka',
        'kerala', 'madhya pradesh', 'maharashtra', 'manipur', 'meghalaya',
        'mizoram', 'nagaland', 'odisha', 'punjab', 'rajasthan', 'sikkim',
        'tamil nadu', 'telangana', 'tripura', 'uttar pradesh', 'uttarakhand',
        'west bengal', 'delhi', 'jammu and kashmir', 'ladakh', 'puducherry',
        'chandigarh', 'dadra and nagar haveli', 'daman and diu', 'lakshadweep',
        'andaman and nicobar'
    ]
    
    state_patterns = [
        r'\bstate\s*(?:is\s*)?:?\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|$)',
        r'\bfrom\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|$)',
        r'\blive\s*in\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|$)',
        r'\bresident\s*of\s*([a-zA-Z\s]+?)(?:\.|,|\band\b|$)'
    ]
    
    message_lower = user_message.lower()
    for state in indian_states:
        if state in message_lower:
            result["state"] = state.title()
            break
    
    if result["state"] is None:
        for pattern in state_patterns:
            match = re.search(pattern, user_message, re.IGNORECASE)
            if match:
                result["state"] = match.group(1).strip()
                break
    
    # Extract annual income
    income_patterns = [
        r'\b(\d+(?:\.\d+)?)\s*lakh(?:s)?\b',
        r'\b(\d+(?:\.\d+)?)\s*lac(?:s)?\b',
        r'\bincome\s*(?:is\s*)?:?\s*(?:rs\.?|inr|₹)?\s*(\d+(?:,\d+)*)\b',
        r'\bearn\s*(?:rs\.?|inr|₹)?\s*(\d+(?:,\d+)*)\b',
        r'\bsalary\s*(?:is\s*)?:?\s*(?:rs\.?|inr|₹)?\s*(\d+(?:,\d+)*)\b',
        r'\b(?:rs\.?|inr|₹)\s*(\d+(?:,\d+)*)\s*(?:per\s*year|annually|annual)\b'
    ]
    
    for i, pattern in enumerate(income_patterns):
        match = re.search(pattern, user_message, re.IGNORECASE)
        if match:
            income_str = match.group(1).replace(',', '')
            income = float(income_str)
            
            # Convert lakh to actual number (first two patterns)
            if i < 2:
                income = int(income * 100000)
            else:
                income = int(income)
            
            result["annual_income"] = income
            break
    
    return json.dumps(result, indent=2)


# Example usage
if __name__ == "__main__":
    # Test cases
    test_messages = [
        "I am 25 years old, working as a farmer in Maharashtra with an annual income of 2 lakh",
        "My age is 45, I am a teacher from Kerala, earning Rs. 500000 per year",
        "I'm 30, self-employed in Gujarat, income is 3.5 lakhs",
        "Age 60, retired, from Tamil Nadu",
        "Student, 22 years old, living in Delhi"
    ]
    
    print("Information Extraction Engine - Test Results\n")
    print("=" * 60)
    
    for i, message in enumerate(test_messages, 1):
        print(f"\nTest {i}:")
        print(f"Input: {message}")
        print(f"Output: {extract_user_info(message)}")
        print("-" * 60)
