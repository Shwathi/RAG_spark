import sys, os
import great_expectations as gx

from spark import create_spark_session

os.environ["GE_USAGE_STATISTICS"] = "False"

def main():

    spark = create_spark_session("SilverTransformation")
    print("📊 Creating Spark DataFrame...")
    df = spark.read.format("delta").load("s3a://lakehouse/nyc/t_nyc_silver")
    df.show()

    context = gx.get_context(mode="ephemeral")
    data_source = context.data_sources.add_spark(name="my_spark_source")
    data_asset = data_source.add_dataframe_asset(name="my_spark_asset")
    batch_definition = data_asset.add_batch_definition_whole_dataframe(name="whole_df")

    suite = context.suites.add(gx.ExpectationSuite(name="silver_quality_suite"))
    suite.add_expectation(
        gx.expectations.ExpectColumnValuesToNotBeNull(column="vendor_id")
    )
    suite.add_expectation(
        gx.expectations.ExpectColumnToExist (
            column="year_month"
        )
    )
    suite.add_expectation( # Failure check max value 9 passengers in the csv
        gx.expectations.ExpectColumnValuesToBeBetween(
            column="passenger_count",
            min_value=1,
            max_value=8
        )
    )


    validation_definition = context.validation_definitions.add(
        gx.ValidationDefinition(
            name="my_validation",
            data=batch_definition,
            suite=suite
        )
    )
    checkpoint = context.checkpoints.add(
        gx.Checkpoint(
            name="my_checkpoint",
            validation_definitions=[validation_definition]
        )
    )
    result = checkpoint.run(
        batch_parameters={"dataframe": df}  # <-- Explicitly passes the spark dataframe reference
    )

    if not result.success:
        for validation_id, run_result in result.run_results.items():
            # In GX 1.x, run_result is a ValidationResult object directly.
            # In GX 0.18.x, it is a dict containing "validation_result".
            validation_result = (
                run_result["validation_result"]
                if isinstance(run_result, dict)
                else run_result
            )

            for res in validation_result.results:
                if not res.success:
                    # Handles both GX 1.x (.type) and GX 0.18.x (.expectation_type)
                    exp_type = getattr(
                        res.expectation_config, "type", None
                    ) or getattr(res.expectation_config, "expectation_type", None)

                    print(f"Failed Expectation: {exp_type}")
                    print(
                        f"Column: {res.expectation_config.kwargs.get('column')}"
                    )
                    print(
                        f"Unexpected values: {res.result.get('partial_unexpected_list')}"
                    )
                    print(f"Failure count: {res.result.get('unexpected_count')}")
                    print("-" * 40)

    print("\n================ VALIDATION RESULTS ================")
    success = result.success
    if success:
        print("[INFO] VALIDATION SUCCESS: Data meets all quality standards.")
        sys.exit(0)
    else:
        print("[ERROR] VALIDATION FAILED: Found anomalies or null values.")
        sys.exit(1)

if __name__ == "__main__":
    main()

