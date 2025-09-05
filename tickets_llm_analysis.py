# Customer Support Ticket Categorization & Prioritization
import pandas as pd
import matplotlib.pyplot as plt

data = {
    "sender": [
        "eve@startup.io","diana@client.co","eve@startup.io","alice@example.com",
        "eve@startup.io","alice@example.com","diana@client.co","diana@client.co",
        "alice@example.com","alice@example.com","diana@client.co","alice@example.com",
        "eve@startup.io","alice@example.com","alice@example.com","alice@example.com",
        "charlie@partner.org","diana@client.co","eve@startup.io","bob@customer.com"
    ],
    "subject": [
        "Help required with account verification","General query about subscription",
        "Immediate support needed for billing error","Urgent request: system access blocked",
        "Question: integration with API","Critical help needed for downtime",
        "Help required with account verification","Support needed for login issue",
        "General query about subscription","Help required with account verification",
        "Support needed for login issue","Help required with account verification",
        "Critical help needed for downtime","Query about product pricing",
        "General query about subscription","Immediate support needed for billing error",
        "Help required with account verification","Request for refund process clarification",
        "Query about product pricing","Urgent request: system access blocked"
    ],
    "body": [
        "Do you support integration with third-party APIs? Specifically, I’m looking for CRM integration options.",
        "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "Hello, I wanted to understand the pricing tiers better. Could you share a detailed breakdown?",
        "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "Despite multiple attempts, I cannot reset my password. The reset link doesn’t seem to work.",
        "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "There is a billing error where I was charged twice. This needs immediate correction.",
        "I am facing issues with verifying my account. The verification email never arrived. Can you assist?",
        "Our servers are down, and we need immediate support. This is highly critical.",
        "Do you support integration with third-party APIs? Specifically, I’m looking for CRM integration options.",
        "Hi team, I am unable to log into my account since yesterday. Could you please help me resolve this issue?",
        "Do you support integration with third-party APIs? Specifically, I’m looking for CRM integration options.",
        "Our servers are down, and we need immediate support. This is highly critical.",
        "There is a billing error where I was charged twice. This needs immediate correction.",
        "I am facing issues with verifying my account. The verification email never arrived. Can you assist?",
        "Despite multiple attempts, I cannot reset my password. The reset link doesn’t seem to work.",
        "This is urgent – our system is completely inaccessible, and this is affecting our operations.",
        "Could you clarify the steps involved in requesting a refund? I submitted one last week but have no update.",
        "Our servers are down, and we need immediate support. This is highly critical.",
        "Despite multiple attempts, I cannot reset my password. The reset link doesn’t seem to work."
    ],
    "sent_date": [
        "8/19/2025 0:58","8/25/2025 0:58","8/20/2025 12:58","8/21/2025 21:58",
        "8/20/2025 4:58","8/18/2025 8:58","8/20/2025 19:58","8/23/2025 6:58",
        "8/26/2025 2:58","8/21/2025 13:58","8/26/2025 15:58","8/24/2025 5:58",
        "8/21/2025 19:58","8/24/2025 13:58","8/26/2025 1:58","8/19/2025 7:58",
        "8/18/2025 0:58","8/22/2025 17:58","8/22/2025 9:58","8/19/2025 13:58"
    ]
}

df = pd.DataFrame(data)
df = df.drop_duplicates(subset=["body"]).reset_index(drop=True)

def categorize(text):
    t = text.lower()
    if any(w in t for w in ["login", "reset", "password"]):
        return "Login Issue"
    if "verification" in t:
        return "Account Verification"
    if any(w in t for w in ["billing","refund","charged"]):
        return "Billing/Refund"
    if any(w in t for w in ["down","inaccessible"]):
        return "Downtime"
    if any(w in t for w in ["integration","api","crm"]):
        return "Integration"
    if any(w in t for w in ["pricing","tiers","cost"]):
        return "Pricing"
    if "subscription" in t:
        return "General Query"
    return "Other"

def priority(text):
    t = text.lower()
    if any(w in t for w in ["urgent","immediate","critical","inaccessible","down"]):
        return "High"
    if any(w in t for w in ["unable","issue","error"]):
        return "Medium"
    return "Low"

df["category"] = df["body"].apply(categorize)
df["priority"] = df["body"].apply(priority)

print("\nCleaned & Categorized Tickets\n")
print(df[["sender","subject","category","priority","sent_date"]])

print("\nTicket Count per Category\n")
print(df["category"].value_counts())

print("\nTicket Count per Priority\n")
print(df["priority"].value_counts())

plt.figure(figsize=(8,4))
df["category"].value_counts().plot(kind="bar", color="steelblue", title="Tickets per Category")
plt.xticks(rotation=45)
plt.show()

plt.figure(figsize=(5,5))
df["priority"].value_counts().plot(kind="pie", autopct='%1.1f%%', colors=["red","orange","green"], title="Ticket Priority")
plt.ylabel("")
plt.show()
