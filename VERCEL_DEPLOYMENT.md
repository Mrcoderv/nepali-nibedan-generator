# Vercel Deployment Guide

Your Django application has been configured for Vercel deployment. Follow these steps to get it running:

## Step 1: Set Environment Variables in Vercel

1. Go to [vercel.com](https://vercel.com) and sign in
2. Navigate to your project: **nepali-nibedan-generator**
3. Click **Settings** in the top menu
4. Go to **Environment Variables** in the left sidebar
5. Add the following environment variables:

### Required Variables

| Variable | Value | Description |
|----------|-------|-------------|
| `SECRET_KEY` | Generate a unique key | Use: `python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"` |
| `DEBUG` | `False` | MUST be False for production |
| `ALLOWED_HOSTS` | `nepali-nibedan-generator-ds7l.vercel.app` | Your specific Vercel domain |

### Optional Variables

| Variable | Value |
|----------|-------|
| `DATABASE_URL` | PostgreSQL connection string (for production database) |
| `CSRF_TRUSTED_ORIGINS` | `https://*.vercel.app` (already configured in code) |

## Step 2: Redeploy

After adding environment variables:

1. Go to **Deployments** tab
2. Click the three dots on the latest deployment
3. Select **Redeploy**
4. OR push a new commit to trigger automatic redeploy

## Step 3: Verify Deployment

Once deployed, visit `https://nepali-nibedan-generator-ds7l.vercel.app` and you should see the application running.

## Troubleshooting

### DisallowedHost Error
If you see "Invalid HTTP_HOST header", the `ALLOWED_HOSTS` environment variable isn't set. Add your Vercel domain to the environment variables.

### Database Issues
If you need to use a database other than SQLite:
1. Set `DATABASE_URL` environment variable
2. The build script automatically runs migrations

### Static Files Not Loading
Static files are handled by WhiteNoise middleware and configured in vercel.json. This should work automatically.

## Important Notes

- **DEBUG must be False** in production - sensitive information is exposed when DEBUG=True
- **Keep SECRET_KEY secret** - don't commit it to GitHub
- **Use environment variables** for all configuration that changes between environments
- **First deployment** may take longer as it runs migrations

For more help, see the Vercel documentation: https://vercel.com/docs/concepts/functions/serverless-functions/python
