"""Khảo sát file mô phỏng và kiểm tra đẳng thức của biến mục tiêu."""
import json
from common import ROOT, spark_session, ensure_dirs

ensure_dirs()
spark = spark_session("Lab1-BikeSharing-Exploration")
try:
    df = spark.read.csv(str(ROOT / "data/raw/hour.csv"),
                        header=True, inferSchema=True)
    df.printSchema()
    df.show(10, truncate=False)
    rows = df.count()
    print("Number of rows:", rows)
    print("Number of columns:", len(df.columns))
    stats = df.select("temp", "hum", "windspeed", "cnt").describe()
    stats.show(truncate=False)
    errors = df.filter("NOT (cnt <=> casual + registered) OR cnt IS NULL").count()
    print("Rows violating cnt = casual + registered:", errors)
    assert (rows, len(df.columns), errors) == (17544, 17, 0)
    result = dict(rows=rows, columns=len(df.columns), schema=df.dtypes,
                  sample=[r.asDict() for r in df.take(10)],
                  describe=[r.asDict() for r in stats.collect()],
                  invalid_totals=errors)
    (ROOT / "reports/lab1_explore.json").write_text(
        json.dumps(result, default=str, indent=2), encoding="utf-8")
finally:
    spark.stop()
