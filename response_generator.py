import json
import random


def generate_chatbot_response(user_name=None, eligible_schemes=None):
    """
    Generate a friendly conversational response for the chatbot.
    
    Args:
        user_name (str): User's name (optional)
        eligible_schemes (list): List of eligible schemes with benefits
        
    Returns:
        str: Complete chatbot response with greeting, schemes, and disclaimer
    """
    # Greeting variations
    greetings = [
        "Namaste! 🙏",
        "Hello! 👋",
        "Greetings! 🙏",
        "Welcome! 👋"
    ]
    
    if user_name:
        greeting = f"{random.choice(greetings)} {user_name},"
    else:
        greeting = random.choice(greetings)
    
    # Build response
    response = f"{greeting}\n\n"
    
    if not eligible_schemes or len(eligible_schemes) == 0:
        response += "I've checked our database, but unfortunately, I couldn't find any schemes that match your current profile. However, don't worry! Government schemes are updated regularly.\n\n"
        response += "**What you can do:**\n"
        response += "• Visit your nearest Jan Seva Kendra for personalized assistance\n"
        response += "• Check the official government portals regularly for new schemes\n"
        response += "• Contact your local government office for more information\n\n"
    else:
        response += f"Great news! Based on your profile, you are eligible for **{len(eligible_schemes)} government scheme(s)**. Here are the details:\n\n"
        
        for i, scheme in enumerate(eligible_schemes, 1):
            scheme_name = scheme.get("scheme_name", "Unknown Scheme")
            description = scheme.get("description", "")
            benefits = scheme.get("benefits", "Benefits information not available")
            
            response += f"**{i}. {scheme_name}**\n"
            
            if description:
                response += f"   {description}\n"
            
            response += f"   💰 **Benefits:** {benefits}\n\n"
        
        response += "**How to Apply:**\n"
        response += "• Visit the official scheme website or your nearest government office\n"
        response += "• Keep these documents ready: Aadhaar card, income certificate, residence proof, and bank details\n"
        response += "• You can also apply online through the respective scheme portals\n\n"
    
    # Add disclaimer
    response += "---\n\n"
    response += "⚠️ **Disclaimer:** These results are advisory. Please verify on official government portals.\n"
    
    return response


def generate_welcome_message():
    """Generate initial welcome message for the chatbot."""
    welcome = "Namaste! 🙏 Welcome to the Government Schemes Assistant.\n\n"
    welcome += "I'm here to help you discover government schemes you may be eligible for!\n\n"
    welcome += "To get started, please share some basic information about yourself:\n"
    welcome += "• Your age\n"
    welcome += "• Your occupation\n"
    welcome += "• Your state of residence\n"
    welcome += "• Your annual income\n\n"
    welcome += "You can share all details at once or one at a time. I'll guide you through the process! 😊"
    
    return welcome


def generate_thank_you_message():
    """Generate thank you message after conversation."""
    messages = [
        "Thank you for using the Government Schemes Assistant! If you have any questions, feel free to ask. 🙏",
        "I hope this information was helpful! Wishing you all the best with your application. 🙏",
        "Thank you! If you need any more assistance, I'm here to help. 😊"
    ]
    
    return random.choice(messages)


# Example usage
if __name__ == "__main__":
    import sys
    import io
    
    # Set UTF-8 encoding for Windows console
    if sys.platform == 'win32':
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
    
    print("=" * 70)
    print("CHATBOT RESPONSE GENERATOR - DEMO")
    print("=" * 70)
    print()
    
    # Test 1: Welcome message
    print("Test 1: Welcome Message")
    print("-" * 70)
    print(generate_welcome_message())
    print()
    print()
    
    # Test 2: Response with eligible schemes
    print("Test 2: Response with Eligible Schemes")
    print("-" * 70)
    
    sample_schemes = [
        {
            "scheme_name": "PM-KISAN (Pradhan Mantri Kisan Samman Nidhi)",
            "description": "Financial support for small and marginal farmers",
            "benefits": "Rs. 6,000 per year in three equal installments"
        },
        {
            "scheme_name": "Atal Pension Yojana",
            "description": "Pension scheme for unorganized sector workers",
            "benefits": "Guaranteed pension between Rs. 1,000 to Rs. 5,000 per month after 60 years"
        }
    ]
    
    response = generate_chatbot_response(user_name="Ramesh", eligible_schemes=sample_schemes)
    print(response)
    print()
    print()
    
    # Test 3: Response with no eligible schemes
    print("Test 3: Response with No Eligible Schemes")
    print("-" * 70)
    response = generate_chatbot_response(eligible_schemes=[])
    print(response)
    print()
    print()
    
    # Test 4: Thank you message
    print("Test 4: Thank You Message")
    print("-" * 70)
    print(generate_thank_you_message())
