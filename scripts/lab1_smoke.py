"""LAB 1: kiểm tra Spark local, DataFrame và tác vụ groupBy."""
import argparse
import json
import platform
from common import ROOT, spark_session, ensure_dirs
from pyspark.sql import functions as F

parser = argparse.ArgumentParser()
parser.add_argument('--groups', type=int, choices=[5, 10], default=5)
k = parser.parse_args().groups
ensure_dirs()
spark = spark_session('ADM-Lab1-Smoke')
try:
    df = spark.range(0, 10000).withColumn('group_id', F.col('id') % k)
    summary = [(int(r['group_id']), int(r['count'])) for r in df.groupBy('group_id').count().orderBy('group_id').collect()]
    result = {'spark_version': spark.version, 'python': platform.python_version(),
              'master': spark.sparkContext.master, 'rows': df.count(),
              'partitions': df.rdd.getNumPartitions(), 'groups': summary}
    expected = [(i, 10000 // k) for i in range(k)]
    assert result['master'] == 'local[2]' and result['rows'] == 10000
    assert summary == expected, (summary, expected)
    outfile = ROOT / 'reports' / ('lab1_environment.json' if k == 5 else 'lab1_groups10.json')
    outfile.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding='utf-8')
    print(json.dumps(result))
    print(f"PASS | {k} groups x {10000 // k} rows | {outfile.relative_to(ROOT)}")
finally:
    spark.stop()
