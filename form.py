import re

def extract_insights(document):
    insights = {}

    # Extract participant information
    participant_info = re.search(r'Participant Information:\s*(.*)', document, re.DOTALL)
    if participant_info:
        insights['Participant Information'] = participant_info.group(1).strip()

    # Extract course information
    course_info = re.search(r'Course Information:\s*(.*)', document, re.DOTALL)
    if course_info:
        insights['Course Information'] = course_info.group(1).strip()

    # Extract payment information
    payment_info = re.search(r'Payment Information:\s*(.*)', document, re.DOTALL)
    if payment_info:
        insights['Payment Information'] = payment_info.group(1).strip()

    # Extract accessibility and special needs
    accessibility_info = re.search(r'Accessibility & Special Needs:\s*(.*)', document, re.DOTALL)
    if accessibility_info:
        insights['Accessibility & Special Needs'] = accessibility_info.group(1).strip()

    return insights

# Example document
document = """
Participant Information: Full Name, Email, Phone Number, ID Number, Job Role
Course Information: Title, Code, Date, Mode of Study (online or in-person)
Payment Information: Total Course Fee, Payment Methods (bank transfer, credit card, or other), Company Sponsorship
Accessibility & Special Needs: Special Requirements, Dietary Needs, Accessibility Needs
"""

# Extract insights
insights = extract_insights(document)
for key, value in insights.items():
    print(f"{key}: {value}\n")
