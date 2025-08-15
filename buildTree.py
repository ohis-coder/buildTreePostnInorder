# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution(object):
    def buildTree(self, preorder, inorder):
        """
        :type preorder: List[int]
        :type inorder: List[int]
        :rtype: Optional[TreeNode]
        """
        self.inorder_map = {}

        for i,v in enumerate(inorder):
            self.inorder_map[v] = i

        return self.buildTreeHelper(preorder, inorder)

    def buildTreeHelper(self, preorder, inorder):
        if not preorder:
            return None
        
        root = preorder[0]
        new_root = TreeNode(root)

        i = self.inorder_map[root]
        leftSubtreeSize = i

        leftPreOrder = preorder[1 : 1 + leftSubtreeSize]
        leftInOrder = inorder[:leftSubtreeSize]

        rightPreOrder = preorder[1 + leftSubtreeSize :] 
        rightInOrder = inorder[leftSubtreeSize + 1:]
        
        new_root.left = self.buildTreeHelper(leftPreOrder, leftInOrder)
        new_root.right = self.buildTreeHelper(rightPreOrder, rightInOrder)

        return new_root