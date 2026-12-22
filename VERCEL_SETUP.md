# Vercel production setup

Set these project environment variables for Production, Preview, and Development:

- DJANGO_SECRET_KEY: a newly generated Django secret key (sensitive).
- DJANGO_DEBUG: False
- DJANGO_ALLOWED_HOSTS: .vercel.app,localhost,127.0.0.1
- DJANGO_CSRF_TRUSTED_ORIGINS: https://*.vercel.app

Generate a key locally with:
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

Do not commit the key or paste it into chat. Configure it directly in Vercel.

The existing SQLite database is retained for now. Vercel's serverless filesystem is not durable; use managed PostgreSQL before relying on persistent users, sessions, or application data. Back up and migrate any needed data before changing databases.

The previous Django SECRET_KEY was committed to Git. Rotate it and consider rewriting Git history if the repository has been shared. Rotating it may invalidate existing signed sessions and password-reset links.
