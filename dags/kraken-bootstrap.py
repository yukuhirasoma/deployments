from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

with DAG(
    dag_id='kraken-bootstrap',
    schedule='0 6 * * *',
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken", 'commit:85dcab5eba1978e42ef99f2e5015ac5c23ce47e0'],
):
    DockerOperator(
        task_id="run_job",
        image='ghcr.io/yukuhirasoma/kraken-bootstrap:85dcab5eba1978e42ef99f2e5015ac5c23ce47e0',
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
        environment={},
    )
