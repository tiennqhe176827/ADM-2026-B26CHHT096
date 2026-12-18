"""Cấu hình Spark local chung cho bốn bài thực hành ADM."""
from pathlib import Path
import os
import sys
from pyspark.sql import SparkSession

ROOT = Path(__file__).resolve().parents[1]


def spark_session(name: str, master: str = 'local[2]') -> SparkSession:
    # Dùng JDK riêng của dự án nếu đã giải nén vào .venv/jdk17.
    jdk = ROOT / '.venv' / 'jdk17'
    if (jdk / 'bin' / 'java.exe').is_file():
        os.environ['JAVA_HOME'] = str(jdk)
    os.environ.setdefault('SPARK_LOCAL_IP', '127.0.0.1')
    os.environ['PYSPARK_PYTHON'] = sys.executable
    os.environ['PYSPARK_DRIVER_PYTHON'] = sys.executable
    return (SparkSession.builder.appName(name)
            .master(master)
            .config('spark.sql.shuffle.partitions', '4')
            .config('spark.default.parallelism', '2')
            .config('spark.driver.memory', '2g')
            .config('spark.sql.session.timeZone', 'UTC')
            .getOrCreate())


def ensure_dirs():
    for d in ('data/raw', 'lake', 'reports', 'models'):
        (ROOT / d).mkdir(parents=True, exist_ok=True)
