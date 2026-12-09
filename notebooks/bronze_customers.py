# ---- PARAMETERS (in Fabric: mark this cell "Toggle parameter cell") ----
customer_csv_path = "Files/raw/customers.csv"
bronze_write_mode = "append"
bronze_customers_table = "bronze_customers"

# ---- LOGIC ----
from pyspark.sql.types import StructType, StructField, StringType, DateType

CUSTOMER_SCHEMA = StructType([
    StructField("customer_id", StringType(), False),
    StructField("customer_name", StringType(), True),
    StructField("email", StringType(), True),
    StructField("signup_date", DateType(), True),
])

def load_bronze_customers(spark, csv_path, write_mode, table_name):
    if not csv_path:
        raise ValueError("csv_path must not be empty")
    if write_mode not in ("append", "overwrite"):
        raise ValueError("write_mode must be 'append' or 'overwrite'")

    df = (
        spark.read
        .option("header", "true")
        .schema(CUSTOMER_SCHEMA)
        .csv(csv_path)
    )
    df.write.mode(write_mode).saveAsTable(table_name)
    return df.count()

# ---- RUN (only inside Fabric, where `spark` already exists) ----
if "spark" in globals():
    rows = load_bronze_customers(spark, customer_csv_path, bronze_write_mode, bronze_customers_table)
    print(f"Loaded {rows} rows into {bronze_customers_table}")