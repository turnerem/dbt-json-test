import time


def model(dbt, session):
    dbt.ref("wait_4")
    time.sleep(15)
    return session.sql("select 5 as step")
