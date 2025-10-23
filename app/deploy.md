
# MotoMate Chatbot - Deployment Guide

## 🚀 Quick Deploy Options

### Option 1: Render.com
1. Connect your GitHub repository to Render
2. Create a new Web Service
3. Set build command: `pip install -r requirements.txt && reflex export`
4. Set start command: `reflex run --env prod --backend-only`
5. Add environment variables:
   - `SUPABASE_URL`: Your Supabase project URL
   - `SUPABASE_KEY`: Your Supabase anon key

### Option 2: Railway.app
1. Connect repository to Railway
2. Add environment variables in dashboard
3. Railway will auto-detect Python and deploy
4. Default port 3000 will be used

### Option 3: Vercel
1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` in project directory
3. Configure environment variables in dashboard
4. Automatic deployments on git push

## 🔧 Environment Variables for Production

env
# Required
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key

# Optional
SECRET_KEY=your-secret-key-for-sessions
REFLEX_APP_NAME=motomate


## 📊 Production Checklist

- [ ] Environment variables configured
- [ ] Supabase tables created with correct schemas
- [ ] Sample data in Specs table for testing
- [ ] Supabase Auth configured (email providers, etc.)
- [ ] Domain configured (if using custom domain)
- [ ] SSL certificate enabled (automatic on most platforms)
- [ ] Monitoring set up (optional)

## 🔒 Security Notes

- Use environment variables for all secrets
- Enable Row Level Security (RLS) in Supabase for production
- Configure CORS settings in Supabase
- Use service role key only if needed for admin functions
- Regular security audits of dependencies

The app is production-ready and follows security best practices!

# MotoMate Chatbot - Deployment Guide

## 

### Option 1: Render.com
1. Connect your GitHub repository to Render
2. Create a new Web Service
3. Set build command: `pip install -r requirements.txt && reflex export`
4. Set start command: `reflex run --env prod --backend-only`
5. Add environment variables:
   - `SUPABASE_URL`: Your Supabase project URL
   - `SUPABASE_KEY`: Your Supabase anon key

### Option 2: Railway.app
1. Connect repository to Railway
2. Add environment variables in dashboard
3. Railway will auto-detect Python and deploy
4. Default port 3000 will be used

### Option 3: Vercel
1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` in project directory
3. Configure environment variables in dashboard
4. Automatic deployments on git push

## 

env
# Required
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key

# Optional
SECRET_KEY=your-secret-key-for-sessions
REFLEX_APP_NAME=motomate


## 

- [ ] Environment variables configured
- [ ] Supabase tables created with correct schemas
- [ ] Sample data in Specs table for testing
- [ ] Supabase Auth configured (email providers, etc.)
- [ ] Domain configured (if using custom domain)
- [ ] SSL certificate enabled (automatic on most platforms)
- [ ] Monitoring set up (optional)

## 

- Use environment variables for all secrets
- Enable Row Level Security (RLS) in Supabase for production
- Configure CORS settings in Supabase
- Use service role key only if needed for admin functions
- Regular security audits of dependencies

The app is production-ready and follows security best practices!
