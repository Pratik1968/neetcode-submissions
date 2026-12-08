
class Solution {

    public int longestConsecutive(int[] nums) {
        Set<Integer> numset = new HashSet<>();
        for(int n : nums){
            numset.add(n);
        }
        int longest = 0;
        for(int n:numset){
           int length = 0;
            if(!numset.contains(n-1)){
                while(numset.contains(n+length)){
                    length++;
                }
                longest = Math.max(longest,length);
            }

        }        
        return longest;
    }
}
