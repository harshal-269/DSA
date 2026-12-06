class Solution {
    public boolean isValidBST(TreeNode root) {
        return bst(root, Long.MIN_VALUE, Long.MAX_VALUE);
    }

    private boolean bst(TreeNode root, long min, long max) {

        if (root == null) {
            return true;
        }

        if (root.val <= min || root.val >= max) {
            return false;
        }

        return bst(root.left, min, root.val)
            && bst(root.right, root.val, max);
    }
}