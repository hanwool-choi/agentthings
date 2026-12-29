"""time of every frame of the close tracking shot on the clock of the main shot: the first part was replayed at 90 % (one half step in five), then normal speed"""
import numpy as np
HALF=[5,10,15,20,25,30,35,40,44,49,54,59,64,69,74,79,84,89,94,98,103,108,113,118,123,128,133,138,144,151,159,165]
def tA(k,end=616.,half=HALF):
    st=np.ones(260);st[half]=.5;c=np.cumsum(st)-1.;c=c-c[200]+(200+699-end);return np.interp(k,np.arange(260),c)
if __name__=='__main__':
    for k in(9,29,49,69,89,109,129,149,169,209):print(k+699,round(k+699-float(tA(k)),1),end=' | ')
