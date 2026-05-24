# Databricks notebook source
# MAGIC %md
# MAGIC # Access ADLS GEN2 & data using access key

# COMMAND ----------


adls_key = dbutils.secrets.get(scope="my-retail-scope", key="ADLS-GEN2-ACCESS-KEY-")


storage_account_name = "storageretail1" 
container_name = "raw"             


spark.conf.set(
    f"fs.azure.account.key.{storage_account_name}.dfs.core.windows.net",
    adls_key
)


file_path = f"abfss://{container_name}@{storage_account_name}.dfs.core.windows.net/olist_customers_dataset.csv"


df = spark.read.format("csv").option("header", "true").load(file_path)
display(df)

# COMMAND ----------

df_filtered = df.filter(df.customer_city == "sao paulo")

df_filtered.display()
