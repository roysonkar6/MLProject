import os
from pathlib import Path
import logging
log = logging.basicConfig(level=logging.INFO)
project_name = "mlproject"

list_of_file = [
    f"scr/{project_name}/__init__.py",
    f"scr/{project_name}/components/__init__.py",
    f"scr/{project_name}/components/data_ingestion.py",
    f"scr/{project_name}/components/data_transformation.py",
    f"scr/{project_name}/components/model_trainer.py",
    f"scr/{project_name}/pipelines/__init__.py",
    f"scr/{project_name}/pipelines/training_pipelines.py",
    f"scr/{project_name}/pipelines/prediction_pipelines.py",
    f"scr/{project_name}/exception.py",
    f"scr/{project_name}/logger.py",
    f"scr/{project_name}/utils.py",
    "main.py",
    "app.py",
    "Dockerfile",
    "requirements.txt",
    "setup.py"
]


for filepath in list_of_file:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"creating directory {filedir} for the file {filename}")
         
    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating an empty file: {filepath}")


    else:
        logging.info(f"{filepath} is already exist")
