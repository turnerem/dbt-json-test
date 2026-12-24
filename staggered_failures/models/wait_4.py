import time


def model(dbt, session):
    dbt.ref("wait_3")
    time.sleep(15)
    return session.sql("select 4 as step")
