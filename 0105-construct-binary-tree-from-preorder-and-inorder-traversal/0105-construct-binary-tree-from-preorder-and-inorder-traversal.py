# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        # Map each value to its index in inorder for O(1) lookup
        inorder_index = {val: idx for idx, val in enumerate(inorder)}
        self.pre_idx = 0

        def helper(left: int, right: int) -> TreeNode | None:
            # Base case: no elements left to construct the subtree
            if left > right:
                return None

            # Pick the current root from preorder and advance pointer
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1
            root = TreeNode(root_val)

            # Split inorder into left and right subtrees
            mid = inorder_index[root_val]
            
            # Build left subtree first because preorder visits left before right
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)

            return root

        return helper(0, len(inorder) - 1)