class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        result = []

        def inorder(node):

            if not node:
                return

            inorder(node.left)

            result.append(node.val)

            inorder(node.right)

        inorder(root)

        return result[k - 1]