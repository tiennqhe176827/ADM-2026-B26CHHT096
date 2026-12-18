"""E2: nhu cầu lúc 8h và 12h theo thứ trong ngày làm việc."""
import csv
import json
import math
from collections import defaultdict
from pyspark.sql import functions as F
from common import ROOT, ensure_dirs, spark_session

source = ROOT / "data/raw/hour.csv"
ensure_dirs()
spark = spark_session("Lab1-E2")
try:
    df = spark.read.csv(str(source), header=True, inferSchema=True)
    query = (df.filter((F.col("workingday") == 1) & F.col("hr").isin(8, 12))
             .groupBy("weekday", "hr")
             .agg(F.count("*").alias("n"), F.sum("cnt").alias("total"),
                  F.avg("cnt").alias("mean_cnt"))
             .orderBy("weekday", "hr"))
    query.select("weekday", "hr", "n", "total",
                 F.round("mean_cnt", 3).alias("mean_cnt")).show()
    stats = [r.asDict() for r in query.collect()]
finally:
    spark.stop()

# Đọc lại CSV bằng thư viện chuẩn. Xác định thứ từ ngày, bỏ cuối tuần và lễ.
from datetime import date
values = defaultdict(list)
with source.open(encoding="utf-8", newline="") as fp:
    for row in csv.DictReader(fp):
        day = date.fromisoformat(row["dteday"]).isoweekday()
        hour = int(row["hr"])
        if day <= 5 and row["holiday"] == "0" and hour in (8, 12):
            values[day, hour].append(int(row["cnt"]))
assert len(stats) == len(values) == 10
for item in stats:
    group = values.pop((item["weekday"], item["hr"]))
    assert (item["n"], item["total"]) == (len(group), sum(group))
    item["python_mean"] = sum(group) / len(group)
    assert math.isclose(item["python_mean"], item["mean_cnt"], rel_tol=1e-12)
assert not values
print("PASS | Python csv + calendar vs Spark: 10/10 groups (n, total, mean)")
(ROOT / "reports/lab1_e2.json").write_text(json.dumps(stats, indent=2), encoding="utf-8")
with (ROOT / "reports/lab1_e2.csv").open("w", encoding="utf-8", newline="") as out:
    writer = csv.DictWriter(out, fieldnames=stats[0].keys())
    writer.writeheader()
    writer.writerows(stats)
