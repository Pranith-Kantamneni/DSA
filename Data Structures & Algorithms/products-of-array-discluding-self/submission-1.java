class Solution {
    public int[] productExceptSelf(int[] nums) {
        int n = nums.length;
        int arr[] = new int[n];
        arr[0] = 1;
        for(int i=1;i<n;i++){
            arr[i] = arr[i-1]*nums[i-1];
        }
        int p = nums[n-1];
        for(int j=n-2;j>=0;j--){
            arr[j] = arr[j]*p;
            p = p*nums[j];
        }

        return arr;
    }
}  
