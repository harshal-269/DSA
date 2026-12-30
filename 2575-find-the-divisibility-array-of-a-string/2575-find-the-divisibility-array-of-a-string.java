class Solution {
    public int[] divisibilityArray(String word, int m) {
        int n = word.length();
        int[] ans = new int[n];
        long rem = 0;
        for(int i = 0; i<word.length(); i++){
            rem = (rem*10+(word.charAt(i)-'0'))%m;
            if(rem==0){
                ans[i] = 1;
            }
        }
        return ans;
    }
}