import os
from dotenv import load_dotenv
load_dotenv()
import psycopg2
from langchain_openai import AzureChatOpenAI,AzureOpenAIEmbeddings
from logging_config import logger

##llm model connection
def llm_model_conn():
    try:
        logger.info("LLM Model Connection Start :")
        model=AzureChatOpenAI(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_version=os.getenv("api_version"),
            model=os.getenv("AZURE_OPENAI_MODEL"),
            temperature=0.2
        )
        logger.info("LLM Model Connection Successfull :")
        return model

    except Exception as e:
        logger.info("LLM Model Connection Failed %s:",e)


##embedding model
def embd_model_conn():
    try:
        logger.info("Embedding Model Connection Start :")
        embd_model=AzureOpenAIEmbeddings(
            api_key=os.getenv("AZURE_OPENAI_API_KEY"),
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT"),
            api_version=os.getenv("api_version"),
            model=os.getenv("AZURE_OPENAI_DEPLOYMENT")
        )
        logger.info("Embedding Model Connection Succesfull :")
        return embd_model

    except Exception as e:
        logger.info("Embedding Model Connection Failed :%s",e)


##database connection 
def database_conn():
    try:
        logger.info("Database Connection Start :")
        conn=psycopg2.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            database=os.getenv("DB_NAME"),
            password=os.getenv("DB_PASSWORD"),
            port=os.getenv("DB_PORT")
        )
        logger.info("Database Connection Successfull :")
        return conn

    except Exception as e:
        logger.info("Database Connection Failed :%s",e)




