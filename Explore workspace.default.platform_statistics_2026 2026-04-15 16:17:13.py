# Databricks notebook source
# MAGIC %sql
# MAGIC SELECT * FROM `workspace`.`default`.`platform_statistics_2026`;

# COMMAND ----------

df = spark.read.csv("/Users/nityanandshukla/Downloads/archive 3/platform_statistics_2026.csv", header=True, inferSchema=True)

df.show()
