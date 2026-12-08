start: 
	docker compose up -d

stop:
	docker compose down

hard-stop:
	docker compose down -v

status:
	@echo "Статус контейнеров:"
	@docker ps --format "table {{.Names}}\t{{.Status}}"


db_init:
	