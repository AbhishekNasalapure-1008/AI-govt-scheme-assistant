import json


def explain_eligibility(user_json, eligible_schemes_json):
    """
    Generate simple explanations for why a user is eligible for schemes.
    
    Args:
        user_json (str or dict): User profile data
        eligible_schemes_json (str or dict): List of eligible schemes with criteria
        
    Returns:
        str: User-friendly explanation with bullet points
    """
    # Parse JSON inputs if they're strings
    if isinstance(user_json, str):
        user_data = json.loads(user_json)
    else:
        user_data = user_json
    
    if isinstance(eligible_schemes_json, str):
        schemes = json.loads(eligible_schemes_json)
    else:
        schemes = eligible_schemes_json
    
    # If no schemes are eligible
    if not schemes or len(schemes) == 0:
        return "Unfortunately, you don't currently qualify for any schemes based on the information provided. Please check back later or contact your local government office for more assistance."
    
    # Build explanation
    explanation = "Great news! You are eligible for the following government schemes:\n\n"
    
    for i, scheme in enumerate(schemes, 1):
        scheme_name = scheme.get("scheme_name", "Unknown Scheme")
        explanation += f"**{i}. {scheme_name}**\n"
        
        # Generate reasons based on matching criteria
        reasons = []
        
        # Check age criteria
        if "age_min" in scheme or "age_max" in scheme:
            age = user_data.get("age")
            age_min = scheme.get("age_min")
            age_max = scheme.get("age_max")
            
            if age_min and age_max:
                reasons.append(f"Your age ({age} years) falls within the required range of {age_min}-{age_max} years")
            elif age_min:
                reasons.append(f"You are {age} years old, which is above the minimum age of {age_min} years")
            elif age_max:
                reasons.append(f"You are {age} years old, which is below the maximum age of {age_max} years")
        
        # Check occupation criteria
        if "occupation" in scheme:
            occupation = user_data.get("occupation", "").lower()
            scheme_occupation = scheme.get("occupation", "").lower()
            if occupation and scheme_occupation:
                if isinstance(scheme_occupation, list):
                    if occupation in [occ.lower() for occ in scheme_occupation]:
                        reasons.append(f"This scheme is specifically designed for {occupation}s")
                else:
                    if occupation == scheme_occupation or occupation in scheme_occupation:
                        reasons.append(f"This scheme is specifically designed for {occupation}s")
        
        # Check income criteria
        if "income_max" in scheme:
            income = user_data.get("annual_income")
            income_max = scheme.get("income_max")
            if income and income_max:
                income_lakh = income / 100000
                max_lakh = income_max / 100000
                reasons.append(f"Your annual income (₹{income_lakh:.1f} lakh) is below the maximum limit of ₹{max_lakh:.1f} lakh")
        
        # Check state criteria
        if "state" in scheme:
            user_state = user_data.get("state", "").lower()
            scheme_state = scheme.get("state", "").lower()
            if user_state and scheme_state:
                if isinstance(scheme_state, list):
                    if user_state in [s.lower() for s in scheme_state]:
                        reasons.append(f"You are a resident of {user_data.get('state')}, which is covered by this scheme")
                else:
                    if user_state == scheme_state or "all" in scheme_state:
                        reasons.append(f"You are a resident of {user_data.get('state')}, which is covered by this scheme")
        
        # Add description if available
        if "description" in scheme:
            explanation += f"   *{scheme['description']}*\n\n"
        
        # Add reasons
        if reasons:
            explanation += "   **Why you qualify:**\n"
            for reason in reasons:
                explanation += f"   • {reason}\n"
        
        # Add benefits if available
        if "benefits" in scheme:
            explanation += f"\n   **Benefits:** {scheme['benefits']}\n"
        
        explanation += "\n"
    
    explanation += "---\n\n"
    explanation += "**Next Steps:** Visit your nearest government office or the official scheme website to apply. Make sure to bring necessary documents like ID proof, income certificate, and residence proof."
    
    return explanation


# Example usage
if __name__ == "__main__":
    import sys
    import io
    
    # Set UTF-8 encoding for Windows console
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    # Test case
    user_profile = {
        "age": 28,
        "occupation": "farmer",
        "state": "Maharashtra",
        "annual_income": 150000
    }
    
    eligible_schemes = [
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
            "scheme_name": "Maharashtra Farmer Loan Waiver Scheme",
            "description": "Debt relief for farmers in Maharashtra",
            "occupation": "farmer",
            "state": "Maharashtra",
            "income_max": 200000,
            "benefits": "Waiver of agricultural loans up to Rs. 1.5 lakh"
        }
    ]
    
    print("Government Schemes Eligibility Explanation\n")
    print("=" * 70)
    print()
    
    explanation = explain_eligibility(user_profile, eligible_schemes)
    print(explanation)
