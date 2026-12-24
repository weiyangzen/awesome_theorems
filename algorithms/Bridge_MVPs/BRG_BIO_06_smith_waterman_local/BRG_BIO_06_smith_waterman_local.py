"""Smith-Waterman Local Sequence Alignment with Zero-Floor Semiring
Domain: bio | CatCore: CAT-COMP-04 | X4S L1: life_health_medicine_and_bioresource_sciences
License: MIT-NC
"""
def sw(s1,s2,m=3,mm=-3,g=-2):
    r,c=len(s1),len(s2); dp=[[0]*(c+1) for _ in range(r+1)]; best=0
    for i in range(1,r+1):
        for j in range(1,c+1): dp[i][j]=max(0,dp[i-1][j-1]+(m if s1[i-1]==s2[j-1] else mm),dp[i-1][j]+g,dp[i][j-1]+g); best=max(best,dp[i][j])
    return best
def selftest(): assert sw('TGTTACGG','GGTTGACTA')==13

if __name__ == "__main__":
    selftest()
