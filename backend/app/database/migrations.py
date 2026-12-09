from sqlalchemy import Float, JSON, String, inspect, text
from sqlalchemy.engine import Engine


def migrate_report_test_normalized_columns(engine: Engine) -> None:
    columns = {
        column["name"]
        for column in inspect(engine).get_columns("report_tests")
    }
    additions = {
        "normalized_value": Float(),
        "normalized_unit": String(40),
    }
    missing = {
        name: column_type
        for name, column_type in additions.items()
        if name not in columns
    }
    if not missing:
        return

    with engine.begin() as connection:
        for name, column_type in missing.items():
            sql_type = column_type.compile(dialect=engine.dialect)
            connection.execute(
                text(f'ALTER TABLE report_tests ADD COLUMN "{name}" {sql_type}')
            )


def migrate_report_patient_screening_columns(engine: Engine) -> None:
    if engine.dialect.name == "sqlite":
        with engine.connect() as connection:
            columns = {
                row[1]
                for row in connection.exec_driver_sql("PRAGMA table_info(reports)")
            }
    else:
        columns = {
            column["name"]
            for column in inspect(engine).get_columns("reports")
        }

    additions = {
        "patient_sex": String(8),
        "disease_codes": JSON(),
    }
    missing = {
        name: column_type
        for name, column_type in additions.items()
        if name not in columns
    }
    if not missing:
        return

    with engine.begin() as connection:
        for name, column_type in missing.items():
            sql_type = column_type.compile(dialect=engine.dialect)
            connection.execute(
                text(f'ALTER TABLE reports ADD COLUMN "{name}" {sql_type}')
            )
