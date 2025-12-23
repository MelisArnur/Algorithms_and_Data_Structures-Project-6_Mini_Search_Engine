class TrieNode:
    def __init__(self):
        self.children = {}
        self.docs = set()

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word, doc_id):
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.docs.add(doc_id)

    def search(self, word):
        node = self.root
        for ch in word:
            if ch not in node.children:
                return set()
            node = node.children[ch]
        return node.docs

    # ✅ ВАЖНОЕ ИЗМЕНЕНИЕ
    def prefix_search(self, prefix):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return {}
            node = node.children[ch]

        result = {}
        self._collect(node, prefix, result)
        return result

    def _collect(self, node, current_word, result):
        if node.docs:
            result[current_word] = list(node.docs)
        for ch, child in node.children.items():
            self._collect(child, current_word + ch, result)

   


# ---------- HASH TABLE (CHAINING) ----------

class HashTable:
    def __init__(self, size=101):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, doc_id):
        idx = self._hash(key)
        for k, docs in self.table[idx]:
            if k == key:
                docs[doc_id] = docs.get(doc_id, 0) + 1
                return
        self.table[idx].append([key, {doc_id: 1}])

    def search(self, key):
        idx = self._hash(key)
        for k, docs in self.table[idx]:
            if k == key:
                return docs
        return {}

    def delete(self, key, doc_id):
        idx = self._hash(key)
        for pair in self.table[idx]:
            if pair[0] == key and doc_id in pair[1]:
                del pair[1][doc_id]
                if not pair[1]:
                    self.table[idx].remove(pair)
                return


# ---------- AVL TREE (word frequency) ----------

class AVLNode:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def __init__(self):
        self.root = None

    def _h(self, n):
        return n.height if n else 0

    def _update(self, n):
        n.height = 1 + max(self._h(n.left), self._h(n.right))

    def _balance(self, n):
        return self._h(n.left) - self._h(n.right)

    def _rotate_right(self, y):
        x = y.left
        y.left = x.right
        x.right = y
        self._update(y)
        self._update(x)
        return x

    def _rotate_left(self, x):
        y = x.right
        x.right = y.left
        y.left = x
        self._update(x)
        self._update(y)
        return y

    def insert(self, key, value):
        self.root = self._insert(self.root, key, value)

    def _insert(self, node, key, value):
        if not node:
            return AVLNode(key, value)
        if key < node.key:
            node.left = self._insert(node.left, key, value)
        elif key > node.key:
            node.right = self._insert(node.right, key, value)
        else:
            node.value += value
            return node

        self._update(node)
        b = self._balance(node)

        if b > 1 and key < node.left.key:
            return self._rotate_right(node)
        if b < -1 and key > node.right.key:
            return self._rotate_left(node)
        if b > 1 and key > node.left.key:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if b < -1 and key < node.right.key:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)

        return node

    def inorder(self):
        res = []
        self._in(self.root, res)
        return res

    def _in(self, n, res):
        if n:
            self._in(n.left, res)
            res.append((n.key, n.value))
            self._in(n.right, res)


# ---------- DOUBLY LINKED LIST (history) ----------

class DoublyLinkedListNode:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None

class DoublyLinkedList:
    def __init__(self):
        self.head = self.tail = None

    def insert(self, data):
        n = DoublyLinkedListNode(data)
        if not self.head:
            self.head = self.tail = n
        else:
            self.tail.next = n
            n.prev = self.tail
            self.tail = n

    def to_list(self):
        res, cur = [], self.head
        while cur:
            res.append(cur.data)
            cur = cur.next
        return res


# ---------- WEIGHTED GRAPH ----------

class WeightedGraph:
    def __init__(self):
        self.adj_list = {}

    def add_edge(self, u, v, w):
        self.adj_list.setdefault(u, []).append((v, w))
