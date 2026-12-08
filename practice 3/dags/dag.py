from airflow.decorators import dag, task
from airflow.providers.postgres.hooks.postgres import PostgresHook
import logging

@dag(
    dag_id="postgres_query_multiply_log",
    schedule=None,
    catchup=False,
    tags=["example", "postgres"],
)


def postgres_pipeline():
    @task
    def query_and_process():
        hook = PostgresHook(postgres_conn_id="postgres_conn")
        result = hook.get_first("SELECT AVG(age) FROM students;")

        if result and result[0] is not None:
            avg_age = result[0]
            multiplied_value = float(avg_age) * 2
            logging.info(f"Средний возраст (AVG): {avg_age}")
            logging.info(f"Результат после умножения на 2: {multiplied_value}")
            return multiplied_value
        else:
            logging.warning("Запрос не вернул данных (таблица пуста или результат NULL)")
            return None


    query_and_process()

postgres_pipeline()