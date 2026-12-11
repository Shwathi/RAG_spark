from pyspark.sql import SparkSession


def create_spark_session(app_name: str = "imdb-etl") -> SparkSession:
    return (
        SparkSession.builder
        .master("spark://spark-master:7077")
        .appName(app_name)
        .getOrCreate()
    )