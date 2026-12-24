import time


def model(dbt, session):
    dbt.ref("wait_2")
    time.sleep(15)
    return session.sql("select 3 as step")
