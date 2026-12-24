"""Hard-Decision Viterbi Dynamic Programming Trellis Decoder
Domain: dsp | CatCore: CAT-COMP-04 | X4S L1: formal_computational_and_inference_sciences
License: MIT-NC
"""
def viterbi(obs):
    dp={0:(0,[]),1:(10**9,[])}
    for r0,r1 in obs:
        nx={}
        for s,(c,p) in dp.items():
            for b in (0,1):
                nc=c+((s^b)!=r0)+(b!=r1)
                if b not in nx or nc<nx[b][0]: nx[b]=(nc,p+[b])
        dp=nx
    return min(dp.values(),key=lambda t:t[0])[1]
def selftest():
    msg=[1,0,1,1,0,0]; s=0; enc=[]
    for b in msg: enc.append((s^b,b)); s=b
    enc[2]=(1-enc[2][0],enc[2][1]); assert viterbi(enc)==msg

if __name__ == "__main__":
    selftest()
