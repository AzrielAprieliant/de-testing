from airflow import DAG
from airflow.operators.python import PythonOperator
from datetime import datetime, timedelta
import sys
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

sys.path.append('/opt/airflow/api-request')
from insertrecord import main

default_args = {
    'description': 'A dag to orchestrate data',
    'start_date':datetime(2025, 4, 30),
    'catchup':False,
}

dag = DAG(
    dag_id='weather_api_orchestrator',
    default_args=default_args,
    schedule=timedelta(minutes=5)
)

with dag:
    task1 = PythonOperator(
        task_id='ingest_data_task',
        python_callable=main
    )
    task2 = DockerOperator(
        task_id='transform_data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.9.latest',
        command='run',
        working_dir='/usr/app',
        mounts=[
            Mount(
                source='/workspaces/de-testing/weather-data-project/dbt/my_project',
                target='/usr/app',
                type='bind'
            ),
            Mount(
                source='/workspaces/de-testing/weather-data-project/dbt',
                target='/root/.dbt',
                type='bind'
                )
            ],
            network_mode='weather-data-project_my-network',
            docker_url='unix://var/run/docker.sock',
            auto_remove='success'
    )   

    task1 >> task2
