from spark_etl.spark import create_spark_session
from pyspark.sql.functions import date_format

def silver_transformation(spark, bronze_path, output_path):
    bronze_df = spark.read.format("delta").load(bronze_path)

    transformer_df = (bronze_df
                      .fillna({"rate_code": 0.0})
                      .where(bronze_df.passenger_count >= 1)
                      .withColumn("year_month", date_format("pickup_datetime", "yyyy-MM"))
                      )
    transformer_df.write.format("delta").mode("overwrite").partitionBy("year_month").save(output_path)


if __name__ == "__main__":
    spark = create_spark_session("SilverTransformation")
    bronze_path = "s3a://lakehouse/nyc/t_nyc_bronze"
    output_path = "s3a://lakehouse/nyc/t_nyc_silver"
    silver_transformation(spark, bronze_path, output_path)
    #   Future scope: Introduce quarantine table for the bad records