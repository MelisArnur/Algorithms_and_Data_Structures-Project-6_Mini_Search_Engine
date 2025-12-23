from data_structures import Trie, HashTable, AVLTree, DoublyLinkedList, WeightedGraph
from algorithms import quick_sort, merge_sort, dijkstra
import os

class MiniSearchEngine:
    def __init__(self):
        self.trie = Trie()
        self.index = HashTable()
        self.word_freq = AVLTree()
        self.history = DoublyLinkedList()
        self.docs = {}

    def add_document(self, doc_id, content):
        if doc_id in self.docs:
            raise ValueError("Doc exists")

        if os.path.isfile(content):
            with open(content, encoding="utf-8") as f:
                content = f.read()

        self.docs[doc_id] = content
        words = content.lower().split()
        freq = {}

        for w in words:
            freq[w] = freq.get(w, 0) + 1

        for w, c in freq.items():
            self.trie.insert(w, doc_id)
            self.index.insert(w, doc_id)
            self.word_freq.insert(w, c)

    def remove_document(self, doc_id):
        if doc_id not in self.docs:
            raise ValueError("Not found")

        words = set(self.docs[doc_id].lower().split())
        for w in words:
            self.index.delete(w, doc_id)

        del self.docs[doc_id]

    def search(self, query):
        self.history.insert(query)
        docs = self.trie.search(query.lower())
        scores = self.index.search(query.lower())

        result = [(doc, scores.get(doc, 0)) for doc in docs]
        return quick_sort(result)[::-1]

    def get_top_words(self, k=5):
        all_words = self.word_freq.inorder()
        inv = [(-v, w) for w, v in all_words]
        sorted_words = merge_sort(inv)
        return [(w, -v) for v, w in sorted_words[:k]]

    def get_history(self):
        return self.history.to_list()

    def get_recommendations(self, doc_id):
        g = WeightedGraph()
        ids = list(self.docs.keys())

        for i in range(len(ids)):
            for j in range(i+1, len(ids)):
                a = set(self.docs[ids[i]].split())
                b = set(self.docs[ids[j]].split())
                common = len(a & b)
                if common:
                    g.add_edge(ids[i], ids[j], common)
                    g.add_edge(ids[j], ids[i], common)

        dist = dijkstra(g, doc_id)
        return sorted(dist.items(), key=lambda x: x[1])[1:]


    def prefix_search(self, prefix):
        return self.trie.prefix_search(prefix.lower())
