import chromadb
import ollama

#runs queries for chromadb
client = chromadb.PersistentClient(path="../.chromadb")
collection = client.get_collection(name="restaurantData")


def insert(data:list[str]) -> None:
    start_index = collection.count()
    for i, d in enumerate(data):
        response = ollama.embed(model="mxbai-embed-large", input=d)
        embeddings = response["embeddings"]
        collection.add(
            documents=[d],
            embeddings=embeddings,
            ids = [str(start_index + i)],
        )

# enter list of strings as data and call insert function to run query
data = []
insert(data)
