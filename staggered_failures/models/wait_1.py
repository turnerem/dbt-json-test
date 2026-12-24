import time


def model(dbt, session):
    time.sleep(15)
    return session.sql("select 1 as step")
