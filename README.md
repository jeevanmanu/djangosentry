# Django registration and login

Needs Python 3.12 or newer.

```bash
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/register/

| URL | Page |
|---|---|
| `/register/` | Create an account |
| `/accounts/login/` | Log in |
| `/` | Home (login required) |

Run tests: `python manage.py test`

The settings are for local development. Before deploying, set `DEBUG = False`, load `SECRET_KEY` from the environment and fill in `ALLOWED_HOSTS`.
