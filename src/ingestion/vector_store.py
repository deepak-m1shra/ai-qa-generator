import chromadb
from chromadb.utils import embedding_functions

# Using a generic hashing embedding for demo purposes if OpenAI is not set
# In real prod, this would be OpenAIEmbeddingFunction
default_ef = embedding_functions.DefaultEmbeddingFunction()

class KnowledgeBase:
    def __init__(self, persist_path="./chroma_db"):
        self.client = chromadb.PersistentClient(path=persist_path)
        self.collection = self.client.get_or_create_collection(
            name="qa_knowledge_base",
            embedding_function=default_ef
        )

    def add_documents(self, documents):
        ids = []
        metadatas = []
        documents_text = []

        for i, d in enumerate(documents):
            # Generate a unique ID
            ids.append(f"doc_{len(self.collection.get()['ids']) + i}")
            
            # Handle Structured Code Items (from AST)
            if isinstance(d, dict) and "type" in d:
                # Store full JSON in content for retrieval parsing, but index a summary
                if d["type"] == "step_definition":
                    content = f"Step Definition: {d['pattern']}\nFunction: {d['function_name']}\nDoc: {d['docstring']}"
                    meta = {"source": d["file"], "type": "step", "pattern": d["pattern"]}
                elif d["type"] == "class":
                    methods = ", ".join([m['name'] for m in d['methods']])
                    content = f"Page Object Class: {d['name']}\nMethods: {methods}\nDoc: {d['docstring']}"
                    meta = {"source": d["file"], "type": "class", "name": d["name"]}
                else:
                    content = str(d)
                    meta = {"source": "unknown"}
            
            # Handle Raw Text Documents
            else:
                content = d["content"]
                meta = {"source": d["source"], "type": "doc"}

            documents_text.append(content)
            metadatas.append(meta)
        
        self.collection.add(
            documents=documents_text,
            metadatas=metadatas,
            ids=ids
        )
        print(f"Added {len(documents)} items to Knowledge Base.")

    def query(self, query_text, n_results=2):
        results = self.collection.query(
            query_texts=[query_text],
            n_results=n_results
        )
        return results
