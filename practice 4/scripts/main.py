from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, count, to_date, year, month, length

spark = SparkSession.builder \
    .appName("SamsungReviewsAnalysis") \
    .getOrCreate()

# ========== 1. Загрузка исходных данных ==========
# Используем абсолютный путь, который реально существует в контейнере.
# Ранее в логе было: file:/opt/spark/work-dir/data/samsung_reviews.csv
df = spark.read.csv(
    "./samsung_customer_reviews.csv",  # проверьте фактический путь
    header=True,
    inferSchema=True
)
print("=== Исходная схема ===")
df.printSchema()
print("=== Первые 5 строк ===")
df.show(5, truncate=False)
print("Всего строк в исходном DataFrame:", df.count())

# ========== 2. Фильтрация и преобразование данных ==========
# 2.1 Отбрасываем строки, где текст отзыва пустой или состоит из пробелов.
# Раньше использовался isNotNull, но если в CSV пустые строки читаются как "",
# isNotNull их не отфильтрует. Используем length(trim(...)) > 0.
df_clean = df.filter(length(col("Review Text").cast("string")) > 0)

# 2.2 Преобразование даты и извлечение года/месяца
df_transformed = df_clean \
    .withColumn("Review Date", to_date(col("Review Date"), "yyyy-MM-dd")) \
    .withColumn("Year", year(col("Review Date"))) \
    .withColumn("Month", month(col("Review Date")))

print("Строк после фильтрации:", df_transformed.count())

# ========== 3. Агрегация с группировкой ==========
product_stats = df_transformed.groupBy("Product Name").agg(
    avg("Rating").alias("Avg_Rating"),
    count("Review ID").alias("Review_Count")
)

# ========== 4. Сортировка и вывод ==========
result = product_stats.orderBy(
    col("Avg_Rating").desc(),
    col("Review_Count").desc()
)

print("=== Агрегация по продуктам ===")
print("Строк в result:", result.count())   # диагностика: если 0 — данных нет
result.show(truncate=False)

monthly_stats = df_transformed.groupBy("Year", "Month").agg(
    avg("Rating").alias("Monthly_Avg_Rating"),
    count("Review ID").alias("Monthly_Review_Count")
).orderBy("Year", "Month")

print("=== Ежемесячная статистика ===")
monthly_stats.show()

# ========== 5. Сохранение в формате Parquet ==========
output_path = "/opt/spark/work-dir/output/product_rating_stats.parquet"

# Защита от записи пустого DataFrame: если result пуст, Parquet не создаст data-файлов,
# и последующее чтение упадёт с UNABLE_TO_INFER_SCHEMA.
if result.count() == 0:
    print("ВНИМАНИЕ: result пуст. Parquet не будет записан. Проверьте фильтры и путь к CSV.")
else:
    print("=== Физический план выполнения ===")
    result.explain(mode="formatted")
    result.write.mode("overwrite").parquet(output_path)
    print(f"Сохранено в: {output_path}")

    # Проверка обратного чтения
    print("=== Чтение сохранённого Parquet ===")
    spark.read.parquet(output_path).show(truncate=False)

spark.stop()