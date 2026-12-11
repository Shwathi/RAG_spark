$ErrorActionPreference = "Stop"

$CONTAINER = "rag_spark-spark-master-1"
$SPARK_SUBMIT = "/opt/spark/bin/spark-submit"
$SCRIPT_PATH = "/opt/spark/work-dir/spark_etl/ge_silver.py"
$PACKAGES = "io.delta:delta-spark_2.12:3.3.0,org.apache.hadoop:hadoop-aws:3.3.4"

Write-Host "Submitting Spark job to $CONTAINER..." -ForegroundColor Cyan

docker exec -i -e PYTHONPATH=/opt/spark/work-dir $CONTAINER `
    $SPARK_SUBMIT `
    --master spark://spark-master:7077 `
    --packages $PACKAGES `
    --conf "spark.jars.ivy=/tmp/.ivy2" `
    --conf "spark.sql.extensions=io.delta.sql.DeltaSparkSessionExtension" `
    --conf "spark.sql.catalog.spark_catalog=org.apache.spark.sql.delta.catalog.DeltaCatalog" `
    --conf "spark.hadoop.fs.s3a.endpoint=http://minio:9000" `
    --conf "spark.hadoop.fs.s3a.access.key=minioadmin" `
    --conf "spark.hadoop.fs.s3a.secret.key=minioadmin" `
    --conf "spark.hadoop.fs.s3a.path.style.access=true" `
    --conf "spark.hadoop.fs.s3a.impl=org.apache.hadoop.fs.s3a.S3AFileSystem" `
    --conf "spark.hadoop.fs.s3a.connection.ssl.enabled=false" `
    $SCRIPT_PATH
