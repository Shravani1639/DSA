class Solution {
public:
    int maxDistance(vector<int>& colors) {
        int n = colors.size();
        int l = n-1, r = 0;

        while(colors[l] == colors[0])l--;
        while(colors[r] == colors[n-1])r++;

        return max(l,n-r-1);
        
    }
};