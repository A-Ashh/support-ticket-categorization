# Support Ticket Categorization

This project processes raw support ticket data and organizes it into **clean categories** with assigned **priority levels**.  
It also provides simple analytics such as ticket counts per category and priority.

---

## 🚀 Features
- Cleans and standardizes raw support tickets  
- Categorizes tickets (Login Issue, Pricing, Billing/Refund, etc.)  
- Assigns **priority levels** (High / Medium / Low)  
- Generates quick summaries:
  - Ticket count per category
  - Ticket count per priority

---

## 📂 Project Structure 
📦 support-ticket-categorization
┣ 📜 tickets_llm_analysis.py # Main script for ticket cleaning & analysis
┣ 📜 README.md # Documentation
┗ 📜 requirements.txt # Dependencies (optional)


---

## ⚙️ How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com/<your-username>/support-ticket-categorization.git
   cd support-ticket-categorization


Install dependencies:
pip install pandas


Run the script:
python tickets_llm_analysis.py

📊 Sample Output
✅ Cleaned & Categorized Tickets:
sender             subject                         category            priority
eve@startup.io     Help required with account...   Integration         Low
diana@client.co    General query about subs...     General Query       Medium
...

📊 Ticket Count per Category:
Login Issue             2
Billing/Refund          2
Integration             1
...

📊 Ticket Count per Priority:
High      4
Low       3
Medium    2

📌 Notes

This implementation is rule-based (no external APIs used).

Can be extended with ML/LLM models for more advanced classification.

👩‍💻 Author

Aastha Agnihotri


✨ This way, your repo looks **authentic**, with a clear **project structure, instructions, and sample output**.  

Do you also want me to prepare a **requirements.txt** file (just one line: `pandas`) so you can include it in the repo?
