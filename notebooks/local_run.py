import runpy
from pyspark.sql import SparkSession

spark = SparkSession.builder.master("local[*]").appName("local-test").getOrCreate()

# Load the notebook's functions without running its Fabric-only RUN block
nb = runpy.run_path("notebooks/bronze_customers.py")

rows = nb["load_bronze_customers"](spark, "sample_data/customers.csv", "overwrite", "bronze_customers")
print(f"Loaded {rows} rows")
spark.table("bronze_customers").show()
spark.stop()