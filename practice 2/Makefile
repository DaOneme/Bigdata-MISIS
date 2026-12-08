start:
	docker compose up -d
	@echo "Ждём запуск содержимого контейнеров"
# 	@sleep(15)

stop: 
	docker compose down -v

status:
	@echo "Статус контейнеров:"
	@docker ps --format "table {{.Names}}\t{{.Status}}"

hive-status:
	docker exec hive-server hdfs dfsadmin -report

hive_init:
	docker exec hive-server hdfs dfs -put -f /students /user/hive/
	docker cp ./scripts/hdfs_scripts/ext_init.sql hive-server:/tmp/ext_init.sql
	docker exec -i hive-server beeline -u jdbc:hive2://localhost:10000/default -n hive -f /tmp/ext_init.sql

hive_test:
	docker exec hive-server beeline -u jdbc:hive2://localhost:10000/default -n hive -e "select count(*) from students;"