# MaxApply - AI-Powered LinkedIn Job Automation 🚀

> Apply to 10+ LinkedIn jobs in minutes using Amazon Nova AI

**🔗 Live Deployment:** **_[Website Link](https://max-apply-jd.vercel.app)_**

---

**📺 Demo Video:** **_[Link](https://youtu.be/iKr0cAODe50?si=XS9-BDrNgv06Xeyo)_**

---

## 🎯 Problem

Job seekers waste **2-3 hours per application** filling repetitive forms with the same information.

**Traditional approach for 50 applications:** 100-150 hours of manual work

---

## 💡 Solution

**MaxApply** automates LinkedIn Easy Apply using:
- 🤖 **Amazon Nova Lite** for intelligent form filling
- 🌐 **Selenium** for browser automation  
- 🍪 **Cookie-based auth** (login once, apply forever)
- 💻 **Beautiful web UI** for bulk applications

**With MaxApply:** Apply to 50 jobs in 2-3 hours (90% time saved)

---

## ✨ Features

✅ Smart form filling with AI field detection  
✅ Multi-step form navigation (4-10 steps)  
✅ Dropdown auto-selection  
✅ Persistent LinkedIn session (no repeated logins)  
✅ Bulk job applications  
✅ Test mode (practice without submitting)  
✅ Real-time status tracking  
✅ Cost: ~$0.15 per application  

---

## 🛠️ Tech Stack

**Frontend:** Next.js 16, TypeScript, Tailwind CSS, React 19  
**Backend:** Python 3.13, Selenium, AWS Bedrock  
**AI:** Amazon Nova Lite 2 
**Hosting:** Vercel (frontend)

---

## 🏗️ Architecture
```
┌─────────────┐
│   User UI   │  (Web or CLI)
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Next.js    │  Receives job URL
│  API Route  │  Spawns Python script
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Python +   │  Opens browser
│  Selenium   │  Detects form fields
└──────┬──────┘
       │
       ├──────────────┬─────────────┐
       ▼              ▼             ▼
  ┌─────────┐   ┌──────────┐  ┌─────────┐
  │  Rules  │   │   Nova   │  │ Fill &  │
  │  Engine │   │   Lite   │  │ Submit  │
  └─────────┘   └──────────┘  └─────────┘
   (Name,         (Complex       (Form
    Email)         Fields)        Done!)
                     ▼
              ┌──────────────┐
              │   LinkedIn   │
              │  Application │
              └──────────────┘
```

**Flow:**
1. Fill in your profile information once
2. Paste a LinkedIn Easy Apply job URL
3. Click "Apply For Real(WILL SUBMIT)" button
4. API spawns Python automation
5. Nova Lite intelligently maps data to form fields
6. Selenium navigates multi-step forms
7. Application submitted (or saved if test mode checked)

**Smart Recommendations:**  
After applying to your specified job, the system can continue to LinkedIn's recommended similar positions, often resulting in 3-5 applications from a single URL input.

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- Node.js 18+
- AWS account with Bedrock access
- Chrome browser

### Installation
```bash
# Clone repo
git clone https://github.com/jaya6400/max-apply.git
cd max-apply

# Setup Python
python -m venv venv
source venv\Scripts\activate  # bash
pip install -r requirements.txt

# Setup AWS
aws configure
# Enter your credentials

# Setup Frontend
cd frontend
npm install

# One-time LinkedIn login
cd ../automation
python setup_session.py
# Login manually in browser, session saved
```

---

## 📖 Usage

### Web UI (Recommended)
```bash
cd frontend
npm run dev
```

Open http://localhost:3000

**Test Mode:**  
✅ Fills all forms  
✅ Shows what would happen  
❌ Doesn't actually submit  

**Production Mode:**  
Uncheck test mode → Actually submits applications

---

### CLI (Developers)
```bash
cd automation

# Test mode (default)
python linkedin_navigator.py \
  -n "Your Name" \
  -e "your@email.com" \
  -p "9xxxxxxxxx" \
  -l "https://linkedin.com/in/yourprofile" \
  --exp-years 1 \
  --exp-months 6 \
  --location "City" \
  --job-url "https://linkedin.com/jobs/view/123456"

# Production mode (actually submit)
python linkedin_navigator.py [args] --submit

# Headless mode (no browser window)
python linkedin_navigator.py [args] --headless
```

---

## 💰 Cost Breakdown

| Applications | Traditional Time | MaxApply Time | AI Cost | Time Savings |
|--------------|------------------|---------------|---------|--------------|
| 10 jobs | 20-30 hrs | 30 mins | $1.50 | 95% |
| 50 jobs | 100-150 hrs | 2-3 hrs | $7.50 | 98% |
| 100 jobs | 200-300 hrs | 4-5 hrs | $15.00 | 98% |

**Per application:** ~$0.15 (Nova Lite API calls)

---

## 🔧 Development

### Project Structure
```
max-apply/
├── frontend/               # Next.js web UI
│   ├── app/
│   │   ├── page.tsx       # Main interface
│   │   └── api/apply/     # Backend API
│   └── package.json
├── automation/            # Python automation
│   ├── linkedin_navigator.py
│   ├── form_filler.py
│   ├── cookie_manager.py
│   └── setup_session.py
├── venv/                  # Python environment
├── requirements.txt
└── README.md
```

## 📸 Screenshots

### Web Interface

> **Frontend UI**

  > ![Frontend UI](./screenshots/frontend.png)

### CLI Mode

> ### 1. 5-step automation completed - form filled and submitted in 30 seconds

> ![Submit](./screenshots/submit.PNG)

> ### 2. Nova Lite intelligently selecting "1 year" from 33 dropdown options*

> ![Amazon Nova Dropdown Selection](./screenshots/dropdown.PNG)

>### 3. Session cookies saved - no login needed for future applications

> ![Session Saved](./screenshots/session.PNG)

---

## 🗺️ Future Roadmap

### Planned Extensions

**Multi-Platform Support:**
- Naukri.com (India's largest job portal)
- Hirist.tech (Tech jobs)
- Indeed.com (Global)

**Future Enhancement:**  
Batch processing with CSV upload for precise control over multiple specific job URLs.

**Advanced Features:**
- Resume upload automation
- AI-generated cover letters (using Nova)
- Application tracking dashboard
- Chrome extension
- Mobile app

---

## 🤝 Contributing

1. Fork repo
2. Create a new branch
3. Commit changes
4. Push and open PR

---

## 📝 Blog Post

[Read the full writeup on AWS Builder](https://builder.aws.com/content/3Az1XAY8aBBudTDVCXMnnJ0ttGZ/from-100-hours-to-30-minutes-building-job-automation-for-indias-job-seekers-with-amazon-nova-ai)

---

<div align="center">

**Built with ⚡ using Amazon Nova AI | Category: UI Automation 🚀**

</div>
