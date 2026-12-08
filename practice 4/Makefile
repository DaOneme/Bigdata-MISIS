start:
	docker compose up -d

stop:
	docker compose stop

submit:
	docker exec -i practice4-spark-master-1 /opt/spark/bin/spark-submit \
	--master spark://master:7077 \
	/opt/spark/work-dir/main.py 2>&1 | tee run.log

submit-h:
	docker exec -it practice4-spark-master-1 /opt/spark/bin/spark-submit \
	--master spark://master:7077 \
	--conf spark.eventLog.enabled=true \
	--conf spark.eventLog.dir=/opt/spark/spark-events \
	/opt/spark/work-dir/main.py