from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
from langserve import add_routes
from langchain.prompts import ChatPromptTemplate
from fastapi import FastAPI

# Initialize FastAPI app
app = FastAPI(
    title="Naruto Q&A API",
    description="API for querying Naruto characters",
    version="1.0.0",
)

# Load environment variables

load_dotenv()
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY not found in .env file")
# Initialize model
try:
    ans = ChatGroq(model="gemma2-9b-it", groq_api_key=GROQ_APyI_KEY)
except Exception as e:
    raise ValueError(f"Failed to initialize ChatGroq: {str(e)}")
# Create prompt and chain
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant transalting into {language}"),
    ("human", "{input}")
])
seq = prompt | ans

# Test the chain locally (optional, comment out if not needed)
try:
    res = seq.invoke({"language":"telugu","input": "hi"})
    print("----")
    print(res.content)
except Exception as e:
    print(f"Local invocation failed: {str(e)}")

# Add routes for API
add_routes(app, seq, path="/test1")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8000)