class Solution(object):
    def countValidStrings(self, n, k):
        mod=10**9+7
        fullRows=n//k
        left=n%k

        ways=26*pow(25,fullRows,mod)
        ways=ways%mod
        if fullRows==0:
            short=1
        else:
            short=26*pow(25,fullRows-1,mod)
        short=short%mod

        result=pow(ways,left,mod)
        result=result*pow(short,k-left,mod)
        result=result%mod

        return result