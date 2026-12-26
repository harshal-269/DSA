
class Solution {
    public long maximumSubarraySum(int[] nums, int k) {

        HashMap<Integer, Integer> map = new HashMap<>();

        long sum = 0;
        long maxSum = 0;
        int left = 0;

        for (int right = 0; right < k; right++) {

            sum += nums[right];

            map.put(nums[right],
                    map.getOrDefault(nums[right], 0) + 1);
        }

        if (map.size() == k) {
            maxSum = sum;
        }

        for (int right = k; right < nums.length; right++) {

            sum -= nums[left];

            map.put(nums[left], map.get(nums[left]) - 1);

            if (map.get(nums[left]) == 0) {
                map.remove(nums[left]);
            }

            left++;

            sum += nums[right];

            map.put(nums[right],
                    map.getOrDefault(nums[right], 0) + 1);

            if (map.size() == k) {
                maxSum = Math.max(maxSum, sum);
            }
        }

        return maxSum;
    }
}
