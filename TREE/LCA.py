class TreeNode:
    def __init__(self, val = 0, right = None, left = None):
        self.val = val 
        self.right = right 
        self.left = left 

def LCA(root,p,q):
    if not root or root ==p or root == q:
        return root 
    left = LCA(root.left,p,q)
    right = LCA(root.right,p,q)
    return root if left and right else left or right 


# Define the tree nodes
root = TreeNode(3)
root.left = TreeNode(5)
root.right = TreeNode(1)
root.left.left = TreeNode(6)
root.left.right = TreeNode(2)
root.right.left = TreeNode(0)
root.right.right = TreeNode(8)
root.left.right.left = TreeNode(7)
root.left.right.right = TreeNode(4)

p = root.left  
q = root.left.right.right  

ancestor = LCA(root, p, q)

print(f"The lowest common ancestor of nodes {p.val} and {q.val} is {ancestor.val}")