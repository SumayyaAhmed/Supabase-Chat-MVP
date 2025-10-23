
# MotoMate Chatbot - Complete End-to-End Demo

A fully functional chatbot application with user authentication, chat interface, message retrieval from Supabase, and feedback system.

## 🚀 Features

- **User Authentication**: Signup/Login with Supabase Auth
- **Real-time Chat**: Interactive chat interface with message history
- **Smart Retrieval**: Queries Supabase `Specs` table for motorcycle rental information
- **Intent Detection**: Rule-based classification of user queries
- **Feedback System**: Thumbs up/down feedback for bot responses
- **Modern UI**: Clean, responsive design with Tailwind CSS

## 🛠️ Setup Instructions

### 1. Environment Variables

Create a `.env` file in the root directory:

env
SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_anon_or_service_key


### 2. Install Dependencies

bash
pip install -r requirements.txt


### 3. Run the Application

bash
reflex run


The app will be available at `http://localhost:3000`

## 🗄️ Database Schema

The app uses the following Supabase tables:

- **users**: `id`, `display_name`, `email`, `created_at`
- **chats**: `id`, `user_id`, `title`, `created_at`, `lang`, `metadata`
- **messages**: `id`, `content`, `sender`, `chat_id`, `created_at`
- **feedback**: `id`, `message_id`, `user_id`, `rating`, `created_at`
- **intents**: `id`, `message_id`, `intent`, `confidence`, `created_at`
- **Specs**: Motorcycle rental data with `model`, `category`, `asset_cost`, `duration`, `total_monthly_installment`

## 🎯 How to Test

### 1. User Registration & Login
1. Navigate to `http://localhost:3000`
2. Click "Sign up" to create a new account
3. Fill in Full Name, Email, and Password
4. After signup, you'll be redirected to the chat page
5. Or use existing credentials to log in

### 2. Chat Testing
Try these sample queries to test different intents:

**Pricing Queries:**
- "What is the price of Activa?"
- "How much does Honda cost?"
- "Tell me about Splendor rental cost"

**Specification Queries:**
- "Show me specs for Activa"
- "What are the specifications of Honda?"

**General Queries:**
- "Hello"
- "How are you?"
- "Help me"

### 3. Feedback Testing
- After each bot response, click 👍 or 👎 buttons
- Feedback is saved to the database and persists across sessions

## 🔧 API Endpoints (Internal)

The Reflex app handles all backend logic internally:

- **Authentication**: Handled by AuthState with Supabase Auth
- **Chat Logic**: Managed by ChatState with message persistence
- **Retrieval**: Direct Supabase queries to Specs table
- **Feedback**: Real-time feedback storage with visual updates

## 📊 Intent Detection

The bot uses keyword-based intent detection:

- **pricing**: "price", "cost", "how much"
- **specifications**: "specs", "specification", "engine", "mileage"  
- **test_ride**: "test ride", "test drive"
- **complaint**: "complain", "issue", "problem"
- **general**: Default for all other queries

## 🎨 UI Features

- **Modern Design**: Clean SaaS-style interface
- **Responsive**: Works on desktop and mobile
- **Real-time**: Live message updates and feedback
- **Loading States**: Visual indicators during processing
- **Message History**: Persistent chat history per session
- **User Feedback**: Interactive thumbs up/down system

## 🚦 Demo Flow

1. **Signup**: Create account → Auto-login → Redirect to chat
2. **Login**: Existing user → Authenticate → Load chat history
3. **Chat**: Send message → Intent detection → Database retrieval → Bot response
4. **Feedback**: Click thumbs → Save to database → Visual confirmation
5. **Logout**: Clear session → Redirect to login

## 🛡️ Security

- JWT-based authentication with Supabase
- Protected routes (redirect to login if not authenticated)
- Secure session management with HTTP-only cookies
- Input validation on all forms
- Foreign key constraints in database

## 🔍 Troubleshooting

**Database Connection Issues:**
- Verify SUPABASE_URL and SUPABASE_KEY in .env
- Check Supabase project is active
- Ensure tables exist with correct schemas

**Authentication Problems:**
- Clear browser cookies and try again
- Check Supabase Auth settings
- Verify user exists in both Auth and users table

**Chat Not Working:**
- Check browser console for errors
- Verify Specs table has sample data
- Ensure all foreign key relationships are correct

## 📈 Production Deployment

Ready for deployment on:
- **Render**: Use provided environment variables
- **Vercel**: Configure environment in dashboard  
- **Railway**: Add env vars in project settings

The app is fully containerized and production-ready!

