class Solution {
    public int[] searchRange(int[] nums, int target) {
       int first = firstoccurance(nums, target); 
       int second = secondtoccurance(nums, target);

       return new int[]{first, second}; 
    }

    private int firstoccurance(int[] nums, int target){
        int low = 0;
        int high = nums.length-1;
        int ans = -1;
        while(low<=high){
            int mid = low + (high-low)/2;
            if(nums[mid]==target){
                ans = mid;
                high = mid - 1;
            }else if(nums[mid]<target){
                low = mid + 1;
            }else{
                high = mid - 1;
            }

            

        }
        return ans;
    }

    private int secondtoccurance(int[] nums, int target){
        int low = 0;
        int high = nums.length-1;
        int ans = -1;
        while(low<=high){
            int mid = low + (high-low)/2;
            if(nums[mid]==target){
                ans = mid;
                low = mid + 1;
            }else if(nums[mid]<target){
                low = mid + 1;
            }else{
                high = mid - 1;
            }

            

        }
        return ans;
    }

    
}