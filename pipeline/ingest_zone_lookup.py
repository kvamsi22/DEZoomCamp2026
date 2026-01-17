#!/usr/bin/env python
import pandas as pd
import click
from sqlalchemy import create_engine

@click.command()
@click.option("--pg-user", default="root")
@click.option("--pg-pass", default="root")
@click.option("--pg-host", default="pgdatabase")
@click.option("--pg-port", default=5432)
@click.option("--pg-db", default="ny_taxi")
@click.option("--table", default="taxi_zone_lookup")
def main(pg_user, pg_pass, pg_host, pg_port, pg_db, table):

    engine = create_engine(
        f"postgresql+psycopg2://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}"
    )

    url = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/misc/taxi_zone_lookup.csv"
    df = pd.read_csv(url)

    df.to_sql(name=table, con=engine, if_exists="replace", index=False)

    print(f"Inserted {len(df)} rows into {table}")

if __name__ == "__main__":
    main()