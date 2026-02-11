class Node:
    def __init__(self, val):
        self.val = val
        self.left = None
        self.right = None 

class BST:
    def __init__(self):
        self.root = None 
    
    def insert(self,key):
        if self.root == None:
            self.root = Node(key)
        else:
            self._insert(self.root, key)
    
    def print_tree(self):
        if self.root is not None:
            self._print_tree(self.root)