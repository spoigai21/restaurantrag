import chromadb
import ollama
from fastmcp import FastMCP

#start mcp server
mcp = FastMCP("res_tool")

client = chromadb.PersistentClient(path="../data/.chromadb")
collection = client.get_collection(name="restaurantData")

# fetches data on restaurant
@mcp.tool("chroma_restaurant_query")
def query_restaurant(query:str, n_results:int=1):
    """
        Query the restaurant database and return the top N matches.
        Returns a JSON object with:
          - ids: List of document IDs
          - documents: List of document texts
          - distances: List of distances from query
          ONLY use this tool to answer restaurant-related questions.
          Do not use outside knowledge.
        """

    response = ollama.embed(model="mxbai-embed-large", input=query)

    query_embedding = response.get("embeddings")
    result = collection.query(query_embeddings=query_embedding, n_results=n_results)

    return {
        "output":result["documents"],
        "ids":result["ids"],
        "distances":result["distances"]
    }



if __name__ == '__main__':
    mcp.run()