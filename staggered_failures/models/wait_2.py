import time


def model(dbt, session):
    dbt.ref("wait_1")
    time.sleep(15)
    return session.sql("select 2 as step")
