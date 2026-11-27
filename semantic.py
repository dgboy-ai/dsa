from sentence_transformers import SentenceTransformer
import numpy as np
from docs import documents

model = SentenceTransformer("all-MiniLM-L6-v2")

D = model.encode_document(documents,normalize_embeddings=True,convert_to_numpy=True)

def serach(query:str,k=3):
    q = model.encode_query(query,normalize_embeddings=True,convert_to_numpy=True)

    score = D @ q
    
    k = max(1,min(k,len(documents)))
    best = np.argsort(score)[::-1][:k]
    return [(float(score[i]),documents[i]) for i in best]


while True:
    query = input("\nQuery: ").strip()
    print("press q to escape: ")
    if query in {'q','quit','end','finish'}:
        break

    elif query == None:
        raise Exception("Enter a Query to Serach")
        continue

    else:
        for score,text in serach(query,k=3):
            print(f"{score:.3f} | {text}")