python3 -m venv .venv

. .venv/bin/activate

pip install -r requirements.txt

python3 main.py

redis-server

celery -A main:celery_app worker --loglevel=info

celery -A main:celery_app beat --loglevel=info

npm run dev