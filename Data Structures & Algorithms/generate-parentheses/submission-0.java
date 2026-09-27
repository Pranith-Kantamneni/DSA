class Solution {
    public List<String> generateParenthesis(int n) {
        String s ="";
        List<String> ans = new ArrayList<>();
        solve(n,0,0,s,ans);
        return ans;
    }
        public void solve(int n,int open,int close,String s, List<String> ans){
            if(open==close && close==n){
                String temp = s;
                ans.add(temp);
            }

            if(open<n){
                solve(n,open+1,close,s+"(",ans);
            }

            if(close<open){
                solve(n,open,close+1,s+")",ans);
            }
        }

}
