from src.textSummarizer.logging import logger
from src.textSummarizer.pipeline.state_1_data_ingestion_pipeline import DataIngestionPipeline

STAGE_NAME = "Data Ingestion Stage"

try:
    logger.info(f"Starting {STAGE_NAME}.")
    data_ingestion_pipeline = DataIngestionPipeline()
    data_ingestion_pipeline.initiate_data_ingestion()
    logger.info(f"{STAGE_NAME} is completed.")
except Exception as e:
    logger.exception(e)
    raise e