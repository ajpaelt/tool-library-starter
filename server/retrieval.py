import math
import json
from llm import embed
from data.tools import tools

def dot_product(a,b):
    total = 0
    for i in range(len(a)):
        total+= a[i] * b[i]
    return total

def magnitude(vector):
    return math.sqrt(dot_product(vector, vector))

def cosine_similarity(a, b):
    return dot_product(a,b) /(magnitude(a) * magnitude(b))

def tool_to_text(tool):
    return json.dumps(tool)

# question = embed("something to dig up my vegetable patch")
# name = embed(tools[14]["name"])
# full = embed(tool_to_text(tools[14]))

# print(cosine_similarity(question, name))
# print(cosine_similarity(question, full))

store = []

def build_store():
    store.clear()
    for tool in tools:
        tool_dict = {
            "item": tool["name"],
            "text": tool_to_text(tool),
            "vector": embed(tool_to_text(tool))
        }
        store.append(tool_dict)
        
def retrieve(question, k=3):
    query_vector = embed(question)

    scored = []

    for entry in store:
        score = cosine_similarity(query_vector, entry["vector"])
        scored_entry= {**entry, "score": score}
        scored.append(scored_entry)


    scored.sort(key=lambda entry: entry["score"], reverse=True)
    return scored[:k]
