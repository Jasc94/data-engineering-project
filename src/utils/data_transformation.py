def read_file(spark, file_path):
  return (
        spark.read
        .option("header", True)
        .option("inferSchema", True)
        .csv(file_path)
    )

def create_table_name(file_path):
    return file_path.split("/")[-1].replace('olist_', '').replace('_dataset', '').replace('.csv', '')

def create_table_path(table_name, schema_path='de_pipeline.default'):
    return f"{schema_path}.{table_name}"

def check_if_table_exists(spark, table_path, table_schema):
    if spark.catalog.tableExists(table_path):
        table_sdf = spark.read.format('delta').table(table_path)
        print(f"Existing table has {table_sdf.count()} existing records")
        return table_sdf
    
    empty_sdf = spark.createDataFrame([], schema=table_schema)
    print(f"Table {table_path} does not exist yet.")
    return empty_sdf

def join_on_new_records(sdf1, sdf2, keys):
    return (
        sdf1
        .join(
            sdf2,
            on=keys,
            how='left_anti'
        )
    )

def append_new_records(spark, table_path, sdf, keys):
    existing_sdf = check_if_table_exists(
        spark=spark, table_path=table_path, table_schema=sdf.schema
    )

    print(f"Existing records: {existing_sdf.count()}")

    new_records_sdf = join_on_new_records(
        sdf1=sdf, sdf2=existing_sdf, keys=keys
    )
    
    print(f"New records to add: {new_records_sdf.count()}")

    (
        new_records_sdf
        .write
        .format("delta")
        .mode("append")
        .saveAsTable(table_path)
    )

    print(f"Appended data to {table_path}")

    check_records = spark.read.format('delta').table(table_path)
    print(f"Table {table_path} has {check_records.count()} records now.")