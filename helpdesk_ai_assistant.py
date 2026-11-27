import json

ticket_json = '''
{
    "employee_id": 101,
    "department": "HR",
    "question": "My laptop is connected to Wi-Fi but internet is not working"
}
'''

ticket = json.loads(ticket_json)

print("Employee ID:", ticket["employee_id"])
print("Department:", ticket["department"])
print("Question:", ticket["question"])

response = {
    "employee_id": ticket["employee_id"],
    "detected_category": "Network",
    "suggested_action": "Check Wi-Fi settings and reconnect to the approved network."
}

print(response)

response_json = json.dumps(response, indent=4)

print("\nJSON Response:")
print(response_json)

faq = {
    "password": "Use the company password reset portal. Never share your password.",
    "wifi": "Check Wi-Fi, reconnect to the approved network, and restart the network adapter.",
    "software": "Raise an access request through the approved service desk.",
    "overheating": "Close unnecessary apps and keep laptop ventilation clear.",
    "locked": "Use the approved account unlock process. Never share passwords or OTPs."
}

print("\nFAQ Knowledge Base Created Successfully!")

user_question = input("\nEnter your IT question: ").lower().replace("-", "")

found = False

for keyword, answer in faq.items():
    if keyword in user_question:
        print("Approved Answer:", answer)
        found = True
        break

if not found:
    print("I could not find a verified answer. Please contact the IT service desk.")

# Approved retrieval is safer because it provides verified company
# guidance instead of allowing the system to invent answers.

def classify_issue(question):
    question = question.lower()

    if "wifi" in question or "internet" in question or "network" in question:
        return "Network"
    elif "password" in question or "login" in question or "locked" in question:
        return "Access"
    elif "laptop" in question or "keyboard" in question or "hardware" in question:
        return "Hardware"
    elif "software" in question or "application" in question:
        return "Software"
    else:
        return "Unknown"

issue = input("\nEnter your IT issue: ")
category = classify_issue(issue)

print("Detected Category:", category)

# Search the FAQ knowledge base for a matching keyword.
# If a match is found, return approved guidance.
# If no match is found, escalate the issue to the IT service desk.

matched_answer = None

for keyword, answer in faq.items():
    if keyword in issue.lower().replace("-", ""):
        matched_answer = answer
        break

if matched_answer:
    action = matched_answer
    status = "Guidance Found"
else:
    action = "Please contact the IT service desk."
    status = "Escalated"

print("Suggested Action:", action)
print("Status:", status)

# Create a JSON response containing the issue category, suggested action, and status.

import json

agent_response = {
    "category": category,
    "action": action,
    "status": status
}

print("\nAgent Response:")
print(json.dumps(agent_response, indent=4))