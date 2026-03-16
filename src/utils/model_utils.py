from langchain_openai import ChatOpenAI, OpenAIEmbeddings
import dotenv

dotenv.load_dotenv()  

embedding_model = OpenAIEmbeddings(model="text-embedding-3-large",)
llm = ChatOpenAI(
    model="gpt-4o",
    temperature=0.0003,
    max_tokens=800,
)
