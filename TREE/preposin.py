class TreeNode:

    def __init__(self, val = 0, right = None, left = None):
        self.val = val 
        self.left = left 
        self.right = right 

def preorder_traversal(root):
    return [root.val] + preorder_traversal(root.left) + preorder_traversal(root.right) if root else []

def inorder_traversal(root):
    return inorder_traversal(root.left) + [root.val] + inorder_traversal(root.right) if root else []

def postorder_traversal(root):
    return postorder_traversal(root.left) + postorder_traversal(root.right) + [root.val] if root else []

root = TreeNode(1)
root.left = TreeNode(2)
root.right = TreeNode(3)
root.left.left = TreeNode(4)
root.left.right = TreeNode(5)
root.right.right = TreeNode(6)

print("Preorder:", preorder_traversal(root))   
print("Inorder:", inorder_traversal(root))     
print("Postorder:", postorder_traversal(root)) 