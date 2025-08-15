def buildTree(self, preorder, inorder):
    if not inorder:
        return None
    
    root = preorder.pop(0)
    new_root = TreeNode(root)

    root_idx = inorder.index(root)
    new_root.left = self.buildTree(preorder, inorder[:root_idx])
    new_root.right = self.buildTree(preorder ,inorder[root_idx+1:])

    return new_root