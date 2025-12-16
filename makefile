runs:
	docker compose up -d

stop_serv:
	docker compose down

makemigrations:
	docker compose exec web python manage.py makemigrations

migrate:
	docker compose exec web python manage.py migrate

createsuser:
	docker compose exec web python manage.py createsuperuser

shell:
	docker compose exec web python manage.py shell

