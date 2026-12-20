# Women Skills Platform

A marketplace where skilled women can showcase their services (food, crafts, tutoring, design, beauty and more) and buyers can discover them and send booking requests.

**Live app:** https://jasimrizwan27467085.streamlit.app/

## Features

- Sign up and login with user roles
- Add a skill listing with title, category, description, location, starting price, currency and photo
- Marketplace with search and filters by category and city
- Listing details page with seller information
- Booking / inquiry request form for buyers
- Automatic confirmation email to the buyer and a new request notification email to the seller
- Dashboard to manage listings and view requests
- Responsive, mobile-friendly interface with a custom theme and logo

## Tech Stack

- **Frontend and backend:** Python, Streamlit
- **Database, authentication and photo storage:** Supabase
- **Emails:** Gmail SMTP
- **Deployment:** Streamlit Community Cloud

## Run Locally

```
git clone https://github.com/M-Jasim-Rizwan/women-skills-platform.git
cd women-skills-platform
pip install -r requirements.txt
streamlit run Home.py
```

Create `.streamlit/secrets.toml` (never commit this file):

```toml
SUPABASE_URL = "your-supabase-url"
SUPABASE_KEY = "your-supabase-key"
EMAIL_SENDER = "your-gmail@gmail.com"
EMAIL_APP_PASSWORD = "your-gmail-app-password"
```

## Testing

All 25 test cases written for the functional requirements (FR-1 to FR-6) passed.

## Team

| Member | Contribution |
|---|---|
| M Jasim Rizwan | Coding (full frontend and backend), database design, testing |
| Sana | Project video |
| Aqil | Project video |
| Salik Shirani | Presentation |
| Ismail | Presentation |
| Sajjad Khan | Product Requirements Document (PRD) |

## Future Work

- Keep seller emails in a separate private table
- Ratings and reviews for sellers
- WhatsApp contact button
- Online payments