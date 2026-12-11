import pandas as pd
import random
from datetime import datetime, timedelta

def run_outreach_bot():
    random.seed(42)
    names = [
        "Alice Smith", "Bob Jones", "Charlie Brown", "Diana Prince", "Evan Wright",
        "Fiona Gallagher", "George Clark", "Hannah Abbott", "Ian Malcolm", "Julia Roberts",
        "Kevin Bacon", "Laura Croft", "Michael Scott", "Nina Simone", "Oscar Isaac",
        "Paula Patton", "Quentin Tarantino", "Rachel Green", "Steve Rogers", "Tina Fey",
        "Aaron Burr", "Betty White", "Chris Evans", "David Bowie", "Elena Gilbert",
        "Frank Castle", "Grace Hopper", "Harry Potter", "Ivy Pepper", "Jack Ryan"
    ]
    roles = ["Data Engineer", "Full Stack Developer", "DevOps Engineer"]
    statuses = ["Contacted", "Replied", "No Reply"]
    
    today = datetime.now().date()
    
    data = []
    for i, name in enumerate(names):
        role = random.choice(roles)
        status = random.choices(statuses, weights=[0.4, 0.3, 0.3], k=1)[0]
        
        # Random days ago between 1 and 15
        days_ago = random.randint(1, 15)
        contact_date = today - timedelta(days=days_ago)
        
        data.append({
            "Candidate_ID": f"O{i+1:03d}",
            "Name": name,
            "Role": role,
            "Status": status,
            "Last_Contact_Date": contact_date.strftime("%Y-%m-%d")
        })
        
    df = pd.DataFrame(data)
    df.to_excel("outreach_tracker.xlsx", index=False, engine="openpyxl")
    
    # Filter candidates who haven't replied in 7+ days (Status == "No Reply" and Last_Contact_Date >= 7 days ago)
    drafts = []
    for _, row in df.iterrows():
        last_date = datetime.strptime(row["Last_Contact_Date"], "%Y-%m-%d").date()
        delta_days = (today - last_date).days
        
        if row["Status"] == "No Reply" and delta_days >= 7:
            draft = f"""--------------------------------------------------------------------------------
To: {row["Name"]}
Subject: Following up regarding {row["Role"]} opportunity at our company

Hi {row["Name"]},

I wanted to circle back regarding the {row["Role"]} position we recently discussed. We were impressed by your background and wanted to check if you have any questions or if you'd be open to a brief introductory chat this week.

Best regards,
Talent Acquisition Team
--------------------------------------------------------------------------------
"""
            drafts.append(draft)
            
    with open("email_drafts.txt", "w", encoding="utf-8") as f:
        f.writelines(drafts)
        
    print(f"outreach_tracker.xlsx created with 30 records. Generated {len(drafts)} follow-up email drafts in email_drafts.txt.")

if __name__ == "__main__":
    run_outreach_bot()
