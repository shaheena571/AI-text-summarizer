import nltk
nltk.download('punkt')

from nltk.tokenize import sent_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
import networkx as nx

def summarize_text(text, ratio=0.3):
    sentences = sent_tokenize(text)

    if len(sentences) <= 2:
        return text, sentences

    tfidf = TfidfVectorizer().fit_transform(sentences)
    similarity_matrix = (tfidf * tfidf.T).toarray()

    graph = nx.from_numpy_array(similarity_matrix)
    scores = nx.pagerank(graph)

    ranked_sentences = sorted(
        ((scores[i], s, i) for i, s in enumerate(sentences)),
        reverse=True
    )

    n = max(1, int(len(sentences) * ratio))
    selected = sorted(ranked_sentences[:n], key=lambda x: x[2])

    summary = " ".join([s for _, s, _ in selected])
    key_sentences = [s for _, s, _ in ranked_sentences[:n]]

    return summary, key_sentences