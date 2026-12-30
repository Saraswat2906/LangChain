from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langserve import add_routes
load_dotenv()
groq_api=os.getenv("GROQ_API_KEY")
model=ChatGroq(model="openai/gpt-oss-20b",groq_api_key=groq_api)

system_template="Translate the message into {language}"
prompt=ChatPromptTemplate.from_messages(
    [("system",system_template),
    ("user","{text}")]
)
parser=StrOutputParser()
chain=prompt|model|parser 


## App Definition

app=FastAPI(title="Langchain Server ",
            version="1.0",
            description="A Simple API server using Langchain runnable interface"
            )
## Adding chain route
add_routes(
    app,
    chain,
    path="/chain"
)

if __name__=="__main__" :
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=8000)

