from kernel.kernel import MemoryKernel
from services.retrieval import RetrievalService

kernel = MemoryKernel()
retriever = RetrievalService(kernel)

kernel.store("User prefers dark mode", ["ui", "preference"])
kernel.store("User opened settings page", ["behavior"])
kernel.store("User prefers English language", ["preference"])

print("\nAll memories:")
for m in retriever.retrieve():
    print(m.to_dict())

print("\nPreference memories only:")
for m in retriever.retrieve(tags=["preference"]):
    print(m.to_dict())

print("\nSearch 'dark':")
for m in retriever.retrieve(query="dark"):
    print(m.to_dict())
