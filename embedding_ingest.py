from logging_config import logger
from model_database_conn import llm_model_conn,embd_model_conn,database_conn

##Data Load
from langchain_community.document_loaders import PyPDFLoader
try:
    logger.info("1st Phase Start :")
    loader=PyPDFLoader("Rag_Series/Rudramadhab_Mishra_Resume_ATS.pdf")
    docs=loader.load()
    logger.info("1st Phase Complete :")

except Exception as e:
    logger.info("1st Phase Failed :%s",e)


##chunking
from langchain_text_splitters import RecursiveCharacterTextSplitter
try:
    logger.info("2nd Phase Start :")
    rec_obj=RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )
    chunk=rec_obj.split_documents(docs)
    print("length of chunk is :",len(chunk))

    logger.info("2nd Phase Complete :")

except Exception as e:
    logger.info("2nd Phase Failed :%s",e)


##embedding
embd_model=embd_model_conn()
conn=database_conn()
for i in chunk:
    
    content=i.page_content
    embedding=embd_model.embed_query(content)

    query="""
          Insert into "Rudra"."Resume"("content","embedding")
          values(%s,%s)"""

    cur=conn.cursor()
    cur.execute(query,(content,embedding))

conn.commit()
conn.close()
logger.info("Embedding Store Successfully :")

    
