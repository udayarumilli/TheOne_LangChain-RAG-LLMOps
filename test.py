from langserve import RemoteRunnable

chain = RemoteRunnable("http://localhost:8000/chain/c/N4XyA")
res = chain.invoke({"language": "French", "text": "Open AI is the one of the top pre trained LLM"})
print(res)