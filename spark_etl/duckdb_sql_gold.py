import os
import duckdb

# Force Rust DeltaKernel / object_store to use MinIO and skip EC2 metadata
os.environ["AWS_ACCESS_KEY_ID"] = "minioadmin"
os.environ["AWS_SECRET_ACCESS_KEY"] = "minioadmin"
os.environ["AWS_DEFAULT_REGION"] = "us-east-1"
os.environ["AWS_ENDPOINT_URL"] = "http://localhost:9000"
os.environ["AWS_ALLOW_HTTP"] = "true"
os.environ["AWS_EC2_METADATA_DISABLED"] = "true"

con = duckdb.connect()
con.execute("INSTALL delta; LOAD delta;")
con.execute("INSTALL httpfs; LOAD httpfs;")

con.execute("""
    CREATE OR REPLACE SECRET minio_secret (
        TYPE s3,
        PROVIDER config,
        KEY_ID 'minioadmin',
        SECRET 'minioadmin',
        REGION 'us-east-1',
        ENDPOINT 'localhost:9000',
        URL_STYLE 'path',
        USE_SSL false
    );
""")

df = con.sql("SELECT * FROM delta_scan('s3://lakehouse/nyc/t_nyc_gold') LIMIT 10;").df()
print(df)
