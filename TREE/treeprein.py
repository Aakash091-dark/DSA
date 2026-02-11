class TreeNode:
    def __init__(self, val = 0, right = None, left = None):
        self.val = val 
        self.right = self.left = None 

def build_tree_pre_in(preorder, inorder):
    if not inorder: return None 
    root = TreeNode(preorder.pop(0))
    idx = inorder.index(root.val)
    root.left = build_tree_pre_in(preorder, inorder[:idx])
    root.right = build_tree_pre_in(preorder, inorder[idx+1:])
    return root 

def build_tree_post_in(postorder, inorder):
    if not inorder: return None 
    root = TreeNode(postorder.pop())
    idx = inorder.index(root.val)
    root.right = build_tree_post_in(postorder, inorder[idx+1:])
    root.left = build_tree_post_in(postorder, inorder[:idx])
    return root