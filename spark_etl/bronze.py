
from spark_etl.spark import create_spark_session


def ingest_into_bronze_delta_table(spark, input_data_path, output_delta_path):

   input_df = (
          spark
          .read
          .format("csv")
          .option("sep", ",")
          .option("header", "true")
          .option("inferSchema", "true")
          .load(input_data_path)
   )

   input_df.write.format("delta").mode("overwrite").save(output_delta_path)
   df = spark.read.format("delta").load(output_delta_path)
   df.show()
   df.printSchema()


if __name__ == "__main__":
    spark = create_spark_session("BronzeLoader")
    try:
        spark = create_spark_session("BronzeIngestion")
        input_path = "file:///opt/spark/work-dir/spark_etl/data/nyc.csv"
        output_path = "s3a://lakehouse/nyc/t_nyc_bronze"
        ingest_into_bronze_delta_table(spark,input_path , output_path)
       # df.write.format("delta").mode("append").save(output_path)

       # print("Successfully wrote Delta table to MinIO!")
        spark.read.format("delta").load(output_path).show()
    finally:
        spark.stop()