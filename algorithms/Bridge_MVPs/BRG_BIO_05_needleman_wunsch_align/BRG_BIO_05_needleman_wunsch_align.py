"""Needleman-Wunsch Global Sequence Alignment Semiring DP
Domain: bio | CatCore: CAT-COMP-04 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
def nw(s1,s2,m=2,mm=-1,g=-2):
    r,c=len(s1),len(s2); dp=[[0]*(c+1) for _ in range(r+1)]
    for i in range(r+1): dp[i][0]=i*g
    for j in range(c+1): dp[0][j]=j*g
    for i in range(1,r+1):
        for j in range(1,c+1): dp[i][j]=max(dp[i-1][j-1]+(m if s1[i-1]==s2[j-1] else mm),dp[i-1][j]+g,dp[i][j-1]+g)
    return dp[r][c]
def selftest(): assert nw('GATTACA','GATTACA')==14 and nw('GATTACA','GCATGCU')==2

if __name__ == "__main__":
    selftest()
