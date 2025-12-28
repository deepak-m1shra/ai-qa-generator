import glob
import os

def load_docs(doc_dir):
    """Loads text documents from the specified directory."""
    documents = []
    files = glob.glob(os.path.join(doc_dir, "*.txt"))
    for f in files:
        with open(f, "r") as file:
            documents.append({"source": f, "content": file.read()})
    return documents

def load_features(feature_dir):
    """Loads feature files and splits them into scenarios."""
    features = []
    files = glob.glob(os.path.join(feature_dir, "*.feature"))
    for f in files:
        with open(f, "r") as file:
            content = file.read()
            # Naive splitting by Scenario keyword for demonstration
            scenarios = content.split("Scenario:")
            for i, scene in enumerate(scenarios[1:]): # Skip header
                features.append({
                    "source": f, 
                    "content": "Scenario:" + scene, 
                    "type": "gherkin"
                })
    return features
