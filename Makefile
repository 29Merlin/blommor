.PHONY: up build stop pause down reset add-test

up:
	docker compose up -d

build:
	docker compose up --build -d

stop:
	docker compose stop

pause:
	docker compose pause

down:
	docker compose down

reset:
	docker compose down -v

add-test:
