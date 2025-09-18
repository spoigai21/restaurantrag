import chromadb
import ollama

client = chromadb.PersistentClient(path="../data/.chromadb")

collection = client.get_or_create_collection(name="restaurantData")

restData = [
    "In Palo Alto, California, there is a Chinese Restaurant called STEAM",
    "In Palo Alto, California, there is a Burmese Restaurant called Burma Ruby",
    "In Dublin, California, there is a Burmese Restaurant called Burma! Burma!",
    "In Santa Clara, California, there is a Chinese Restaurant called Din Tai Fung",
    "In San Francisco, California, there is a Cantonese Restaurant called Palette Tea House",
    "Address of Steam: 209 University Ave, Palo Alto, CA 94301",
    "Address of Burma Ruby: 445 Emerson St, Palo Alto, CA 94301",
    "Address of Burma! aBurma!: 7294 San Ramon Rd, Dublin, CA 94568",
    "Address of Din Tai Fung: 2855 Stevens Creek Blvd, Santa Clara, CA 95050",
    "Address of Palette Tea House: 900 North Point St, San Francisco, CA 94109"
            ]

for i,d in enumerate(restData):
    # i = index, d = string
    response = ollama.embed(model="mxbai-embed-large", input=d)
    embeddings = response["embeddings"]
    collection.add(ids=[str(i)],
                   embeddings=embeddings,
                   documents=[d]
                   )




