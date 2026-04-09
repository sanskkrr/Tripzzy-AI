# 🌍 Tripzzy AI – Smart Travel Planner ✈️

Tripzzy AI is an AI-powered travel planning web app that helps users plan trips, estimate costs, and discover hotels—all in one place.

---

## 🚀 Features

- 🤖 AI Chat Assistant for trip planning  
- 🗺️ Smart itinerary generation  
- 💰 Cost estimation (travel, hotel, food)  
- 🏨 Hotel recommendations with booking links  
- 🧠 User preference-based suggestions  
- 🌙 Dark mode UI  

---

## 🛠️ Tech Stack

**Frontend**
- HTML, Tailwind CSS, JavaScript  

**Backend**
- FastAPI (Python)  

**AI**
- OpenRouter API  

---

## ⚙️ How It Works

1. User enters travel query (e.g., "Plan Kerala trip")  
2. System extracts preferences (destination, budget, etc.)  
3. Backend generates AI response  
4. Frontend displays:
   - Itinerary  
   - Cost breakdown  
   - Hotel suggestions  

---

## 📦 Setup Instructions

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/Tripzzy-AI.git
cd Tripzzy-AI

Backend setup

cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn main:app --reload

