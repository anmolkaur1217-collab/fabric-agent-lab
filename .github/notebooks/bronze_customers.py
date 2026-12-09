df = spark.read.csv("abfss://myworkspace@onelake.dfs.fabric.microsoft.com/lh.Lakehouse/Files/customers.csv")
pdf = df.toPandas()
pdf.to_csv("/tmp/out.csv")
df.write.saveAsTable("Customers")