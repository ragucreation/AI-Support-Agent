import os
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
import glob

class KnowledgeBase:
    def __init__(self, kb_dir="knowledge/"):
        self.kb_dir = kb_dir
        self.model = SentenceTransformer('all-MiniLM-L6-v2')
        self.index = None
        self.documents = []
        
    def load_documents(self):
        """Load text files from the knowledge directory."""
        files = glob.glob(os.path.join(self.kb_dir, "*.txt"))
        self.documents = []
        for file_path in files:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Split basic chunks by double newlines for better context
                chunks = [c.strip() for c in content.split("\n\n") if len(c.strip()) > 20]
                self.documents.extend(chunks)
        
        if not self.documents:
            self.documents = ["No documentation available yet. Please add .txt files to the knowledge/ directory."]
            
        print(f"Loaded {len(self.documents)} document chunks.")
        self._build_index()

    def _build_index(self):
        """Build FAISS index from documents."""
        embeddings = self.model.encode(self.documents)
        dimension = embeddings.shape[1]
        self.index = faiss.IndexFlatL2(dimension)
        self.index.add(np.array(embeddings).astype('float32'))

    def search(self, query, top_k=3):
        """Search the knowledge base for relevant chunks."""
        if not self.index:
            self.load_documents()
            
        query_vector = self.model.encode([query])
        distances, indices = self.index.search(np.array(query_vector).astype('float32'), top_k)
        
        results = [self.documents[i] for i in indices[0] if i < len(self.documents)]
        return "\n\n".join(results)

# Singleton instance for the app
kb_engine = KnowledgeBase()
