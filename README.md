# 🧵 Women Skills Business Platform

A web-based marketplace that helps skilled women turn their talents (tailoring, baking, handicrafts, tutoring, beauty services and digital freelancing) into small businesses. Sellers get a free digital storefront, and customers can discover services, view portfolios and send booking requests.

**Live demo:** https://jasimrizwan27467085.streamlit.app

## The problem
- Many skilled women depend on word-of-mouth and have limited online visibility.
- Existing e-commerce platforms can be complex or expensive.
- Home-based entrepreneurs need a simple and trusted place to showcase their work.

## Features
| Feature | Description |
|---|---|
| Authentication | Email and password signup/login for sellers and buyers |
| Seller listings | Sellers publish a skill with category, city, price, description and photo |
| Marketplace | Public gallery with keyword search and category and city filters |
| Service details | Full description, photo, price and seller information |
| Inquiry form | Customers send a booking request (name, contact, message, preferred date) |
| Seller dashboard | Sellers view and delete their listings and manage incoming inquiries |
| Security | Row Level Security so each seller only sees their own inquiries |

## Tech stack
- **Frontend and backend:** Python, Streamlit
- **Database, authentication and file storage:** Supabase (PostgreSQL)
- **Hosting:** Streamlit Community Cloud
- **Version control:** Git and GitHub

All tools used are on free tiers (zero-cost architecture).

## Project structure
```
women-skills-platform/
├── Home.py                    # Landing page, login and signup
├── auth.py                    # Signup, login and logout functions
├── database.py                # Supabase connection (one client per user session)
├── requirements.txt
└── pages/
    ├── 1_Marketplace.py       # Search and filter listings
    ├── 2_Add_Listing.py       # Seller adds a skill
    ├── 3_Listing_Details.py   # Listing detail and inquiry form
    └── 4_Dashboard.py         # Seller dashboard
```

## Database
Three tables in Supabase:
- `profiles`: id, full_name, role (seller or buyer), location, bio, created_at
- `listings`: id, user_id, title, category, description, city, price, image_url, status, created_at
- `inquiries`: id, listing_id, buyer_name, buyer_contact, message, preferred_date, status, created_at

Photos are stored in a public Supabase Storage bucket named `listing-images`.

## Run locally
1. Clone the repository
   ```
   git clone https://github.com/M-Jasim-Rizwan/women-skills-platform.git
   cd women-skills-platform
   ```
2. Create and activate a virtual environment
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install the dependencies
   ```
   pip install -r requirements.txt
   ```
4. Create a `.env` file in the project folder with your own Supabase project details
   ```
   SUPABASE_URL=your-project-url
   SUPABASE_KEY=your-anon-public-key
   ```
5. Start the app
   ```
   streamlit run Home.py
   ```

## Testing
The app was tested manually with 25 test cases covering signup and login, listing creation, search and filters, inquiries, the seller dashboard, security and edge cases. All tests passed.

## Future roadmap
- Online payments
- Real-time in-app chat
- Automated identity verification
- Ratings and reviews
- Multi-language support
- AI-powered pricing tips for sellers

## Author
Built by M Jasim Rizwan as part of a team hackathon project.