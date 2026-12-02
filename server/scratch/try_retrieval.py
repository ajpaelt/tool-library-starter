import sys
from retrieval import retrieve, build_store


questions = sys.argv[1:]

def try_retrieval(questions):
    build_store()
    for question in questions:
        print(question)
        top_entrys= retrieve(question)
        print(f"{top_entrys[0]["item"]} {top_entrys[0]["score"]} | {top_entrys[1]["item"]} {top_entrys[1]["score"]} | {top_entrys[2]["item"]} {top_entrys[2]["score"]}")


try_retrieval(questions)