class Solution {
    public int[] getAverages(int[] nums, int k) {
        int n = nums.length;
        int[] ans = new int[n];
        Arrays.fill(ans, -1);

        int window = 2*k+1;
        if(window>n){
            return ans;
        }
        long sum = 0;
        for(int i = 0; i<window; i++){
            sum+=nums[i];
        }
        ans[k] = (int)(sum/window);
        for(int i = window; i<n; i++){
            sum+=nums[i];
            sum-=nums[i-window];
            ans[i-k] = (int)(sum/window);
        }
        return ans;
    }
}