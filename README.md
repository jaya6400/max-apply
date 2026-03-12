# MaxApply - AI-Powered LinkedIn Job Automation 🚀

> Apply to 10+ LinkedIn jobs in minutes using Amazon Nova AI

You're Absolutely Right! 🎯
Let me redesign the top section with:

Live demo link first (clean, no banner clutter)
Embedded video (plays right there, no click needed)
Simpler, cleaner architecture


Updated README.md (Top Section)
markdown# MaxApply - AI-Powered LinkedIn Job Automation

> Apply to 10+ LinkedIn jobs in minutes using Amazon Nova AI

**🔗 Live Demo:** [Link](https://max-apply.vercel.app)

---

## 📺 Demo Video

https://github.com/user-attachments/assets/your-video-id-here.mp4

> *3-minute walkthrough showing bulk job application with AI-powered form filling*

---

Built for **Amazon Nova Hackathon 2026** | Category: UI Automation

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
**AI:** Amazon Nova Lite  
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
│  Next.js    │  Receives job URLs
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
1. User fills profile once
2. Pastes multiple job URLs
3. API spawns Python automation
4. Nova Lite intelligently maps data to form fields
5. Selenium navigates multi-step forms
6. Application submitted or saved (test mode)

---

## 📸 Screenshots

### Web Interface
![Frontend UI](./screenshots/frontend.png)

### CLI Mode
![Terminal](./screenshots/cli.png)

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
git clone https://github.com/yourusername/max-apply.git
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

1. Fill your profile info
2. Paste job URLs (one per line)
3. Check **Test Mode** to practice without submitting
4. Click "Start AutoApply"
5. Watch progress in real-time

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
  -n "Jaya Dubey" \
  -e "your@email.com" \
  -p "9xxxxxxxxx" \
  -l "https://linkedin.com/in/yourprofile" \
  --exp-years 1 \
  --exp-months 6 \
  --location "Jamshedpur" \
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
**Hackathon credits:** $100 = 666 applications!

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

### Testing

**Test CLI:**
```bash
python linkedin_navigator.py [args] --job-url "test-url"
```

**Test Web UI:**
```bash
cd frontend && npm run dev
# Use test mode checkbox
```

---

## 🗺️ Future Roadmap

### Planned Extensions

**Multi-Platform Support:**
- Naukri.com (India's largest job portal)
- Hirist.tech (Tech jobs)
- Indeed.com (Global)

**Advanced Features:**
- Resume upload automation
- AI-generated cover letters (using Nova)
- Application tracking dashboard
- Chrome extension
- Mobile app

**Estimated time for Naukri integration:** 1-2 weeks

---

## 🤝 Contributing

1. Fork repo
2. Create feature branch
3. Commit changes
4. Push and open PR

---

<div align="center">

**Built with ❤️ using Amazon Nova AI**

</div>