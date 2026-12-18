"""E1: chỉ thay master. Mỗi cấu hình chạy trong một tiến trình riêng."""
import json
import statistics
import subprocess
import sys
from time import perf_counter
from pyspark.sql import functions as F
from common import ROOT, ensure_dirs, spark_session

N, PARTS, WARMUP, REPEATS = 2_000_000, 8, 2, 5


def workload(df):
    return (df.withColumn("bucket", F.col("id") % 32)
            .withColumn("digest", F.sha2(F.col("id").cast("string"), 256))
            .groupBy("bucket").agg(F.count("*").alias("n"), F.max("digest").alias("mx"))
            .orderBy("bucket").collect())


def measure(threads):
    master = f"local[{threads}]"
    spark = spark_session("Lab1-E1", master)
    try:
        assert spark.sparkContext.master == master
        df = spark.range(N, numPartitions=PARTS)
        parts = df.rdd.getNumPartitions()
        assert parts == PARTS
        reference = workload(df)
        assert len(reference) == 32 and all(r.n == N // 32 for r in reference)
        for _ in range(WARMUP - 1):
            assert workload(df) == reference
        times = []
        for _ in range(REPEATS):
            t0 = perf_counter()
            result = workload(df)
            times.append(round((perf_counter() - t0) * 1000, 3))
            assert result == reference
        record = dict(master=master, partitions=parts, rows=N, warmup=WARMUP,
                      times_ms=times, median_ms=statistics.median(times),
                      result=[r.asDict() for r in reference])
        print(master, "partitions:", parts, "ms:", times, "median:", record["median_ms"])
        (ROOT / f"reports/lab1_e1_{threads}.json").write_text(
            json.dumps(record, indent=2), encoding="utf-8")
    finally:
        spark.stop()


if __name__ == "__main__":
    ensure_dirs()
    if len(sys.argv) == 2 and sys.argv[1] in ("1", "2"):
        measure(int(sys.argv[1]))
    else:
        records = []
        for n in (1, 2):
            subprocess.run([sys.executable, __file__, str(n)], check=True)
            records.append(json.loads((ROOT / f"reports/lab1_e1_{n}.json").read_text()))
        assert records[0]["result"] == records[1]["result"]
        print("PASS | identical results | speedup: %.3fx" %
              (records[0]["median_ms"] / records[1]["median_ms"]))
