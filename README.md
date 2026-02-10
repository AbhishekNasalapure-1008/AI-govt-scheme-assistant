# Government Scheme Chatbot System

A complete conversational AI system for helping citizens discover and understand their eligibility for government schemes.

## 📋 Overview

This system consists of three main components that work together to provide an intelligent chatbot experience:

1. **Information Extraction** - Extracts user details from natural language
2. **Conversation Management** - Guides users through data collection
3. **Scheme Explanation** - Explains eligibility in simple language

## 🚀 Quick Start

```python
from chatbot_integration import chatbot_conversation

# Start a conversation
response = chatbot_conversation("I am 28 years old farmer from Maharashtra")
print(response['bot_message'])
```

## 📁 Files

### Core Components

- **`extract_info.py`** - Information extraction engine
  - Extracts: age, occupation, state, annual_income
  - Handles multiple input formats
  - Converts "2 lakh" → 200000

- **`conversation_assistant.py`** - Conversation flow manager
  - Identifies missing fields
  - Generates polite follow-up questions
  - One question at a time approach

- **`scheme_explainer.py`** - Eligibility explanation generator
  - Converts technical criteria to simple language
  - Uses bullet points for clarity
  - Includes benefits and next steps

- **`chatbot_integration.py`** - Complete integration example
  - Full conversation flow
  - Scheme database
  - Eligibility checking logic

## 💡 Usage Examples

### Example 1: Extract Information

```python
from extract_info import extract_user_info
import json

message = "I am 25 years old, farmer from Maharashtra, earning 2 lakh per year"
result = extract_user_info(message)
print(result)
```

**Output:**
```json
{
  "age": 25,
  "occupation": "farmer",
  "state": "Maharashtra",
  "annual_income": 200000
}
```

### Example 2: Generate Follow-up Questions

```python
from conversation_assistant import generate_followup_question

user_data = {
    "age": 25,
    "occupation": None,
    "state": "Maharashtra",
    "annual_income": 200000
}

question = generate_followup_question(user_data)
print(question)
# Output: "What do you do for a living?"
```

### Example 3: Explain Eligibility

```python
from scheme_explainer import explain_eligibility

user_profile = {
    "age": 28,
    "occupation": "farmer",
    "state": "Maharashtra",
    "annual_income": 150000
}

schemes = [
    {
        "scheme_name": "PM-KISAN",
        "description": "Financial support for farmers",
        "age_min": 18,
        "age_max": 70,
        "occupation": "farmer",
        "income_max": 200000,
        "benefits": "Rs. 6,000 per year"
    }
]

explanation = explain_eligibility(user_profile, schemes)
print(explanation)
```

### Example 4: Full Conversation

```python
from chatbot_integration import chatbot_conversation

state = None

# Turn 1
response = chatbot_conversation("I am 28 years old", state)
state = response['state']
print(response['bot_message'])
# Output: "What do you do for a living?"

# Turn 2
response = chatbot_conversation("I am a farmer", state)
state = response['state']
print(response['bot_message'])
# Output: "Which state are you from?"

# Continue until complete...
```

## 🎯 Features

### Information Extraction
- ✅ Multiple age formats: "25 years old", "age is 30", "I am 45"
- ✅ Common occupations: farmer, teacher, engineer, student, etc.
- ✅ All Indian states and UTs
- ✅ Income formats: "2 lakh", "Rs. 200000", "3.5 lakhs"

### Conversation Flow
- ✅ Natural, polite questions
- ✅ One question at a time
- ✅ Multiple question variations
- ✅ Completion confirmation

### Scheme Explanation
- ✅ Simple, user-friendly language
- ✅ Clear bullet points
- ✅ No technical jargon
- ✅ Benefits and next steps included

## 🔧 Customization

### Adding New Schemes

Edit `chatbot_integration.py` and add to `SCHEME_DATABASE`:

```python
{
    "scheme_name": "Your Scheme Name",
    "description": "Brief description",
    "age_min": 18,
    "age_max": 60,
    "occupation": "farmer",  # or ["farmer", "teacher"]
    "income_max": 300000,
    "state": "all",  # or "Maharashtra" or ["Maharashtra", "Gujarat"]
    "benefits": "What users will receive"
}
```

### Adding New Occupations

Edit `extract_info.py` and add to `occupation_keywords` list:

```python
occupation_keywords = [
    'farmer', 'teacher', 'doctor', 'engineer',
    'your_new_occupation',  # Add here
    # ...
]
```

### Customizing Questions

Edit `conversation_assistant.py` and modify the `questions` dictionary:

```python
questions = {
    "age": [
        "Could you please tell me your age?",
        "Your custom question here",
    ],
    # ...
}
```

## 📊 Scheme Database Structure

Each scheme should have the following fields:

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `scheme_name` | string | Yes | Name of the scheme |
| `description` | string | No | Brief description |
| `age_min` | number | No | Minimum age requirement |
| `age_max` | number | No | Maximum age requirement |
| `occupation` | string/array | No | Required occupation(s) |
| `income_max` | number | No | Maximum annual income (INR) |
| `state` | string/array | No | Eligible state(s) or "all" |
| `benefits` | string | No | What the scheme provides |

## 🧪 Testing

Run the demo:

```bash
python chatbot_integration.py
```

Test individual components:

```bash
python extract_info.py
python conversation_assistant.py
python scheme_explainer.py
```

## 📝 Notes

- All income values are in INR
- "lakh" is automatically converted to actual numbers (1 lakh = 100,000)
- State matching is case-insensitive
- Occupation matching supports variations

## 🤝 Integration

This system can be integrated with:
- Web applications (Flask, Django)
- Chat platforms (WhatsApp, Telegram)
- Voice assistants
- Mobile apps

## 📄 License

This is a demonstration system for government scheme assistance.

---

**Created for:** Government Scheme Chatbot Project  
**Version:** 1.0  
**Last Updated:** February 2026
