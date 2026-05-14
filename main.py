def run_etl():
    success = True
    cities = ["Chennai", "Mumbai", "Delhi"]

    for city in cities:
        data = extract(city)
        if data:
            df = transform(data)
            load(df)
        else:
            success = False

    if success:
        print("✅ ETL Completed Successfully")
    else:
        print("⚠️ ETL Completed with Errors")