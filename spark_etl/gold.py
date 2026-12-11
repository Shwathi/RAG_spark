from spark_etl.spark import create_spark_session
from pyspark.sql.functions import *

def gold_agg(spark, silver_path, output_path):
    silver_df = spark.read.format("delta").load(silver_path)

    transformer_df = (silver_df
    .groupBy(
        "year_month",
        "vendor_id",
        "rate_code")
    .agg(
        round(avg("passenger_count"), 2)
        .alias("avg_passengers"),
        round(sum("total_amount"), 2)
        .alias("total_revenue"),
        count("*")
        .alias("total_trips")
    )
    )
    transformer_df.write.format("delta").mode("overwrite").save(output_path)


if __name__ == "__main__":
    spark = create_spark_session("goldLayer")
    silver_path = "s3a://lakehouse/nyc/t_nyc_silver"
    output_path = "s3a://lakehouse/nyc/t_nyc_gold"
    gold_agg(spark, silver_path, output_path)
