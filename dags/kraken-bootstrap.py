from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='30 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:29a8e07dc1c7303967411488a2326c17f7a0b688'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/yukuhirasoma/kraken-bootstrap:29a8e07dc1c7303967411488a2326c17f7a0b688',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
