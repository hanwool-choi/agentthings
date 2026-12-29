ST=[(-105,-99.5),(-94,-88.5),(-82.5,-76.5),(-70.5,-64.5),(-58.5,-52.5),(-46.5,-40.5),(-34.5,-28.5),(-22.5,-16.5),(-11,-5.5)]
SX=[(-34.2,-28.5),(-22.8,-17.1),(-11.4,-5.7),(0,5.7),(11.4,17.1),(22.8,28.5)]
STAD=dict(kind='thfc',crowd=dict(E='tot',N='totd',W='totd',M='totd'),mowZ=ST,mowX=SX,wear=.35,rows=30,seed=9,cheer='tot totd')
PITCH=dict(light=[106,142,62],dark=[91,127,49],worn=[118,128,70],line=[232,238,228],lineA=.95,grain=.60,strip=[72,122,70],stripAt=1.35)
def boards(tA):
    """LED state at time tA (frames of the main shot): [lilac, even state, progress, odd state, progress]; measured from the unrolled boards"""
    ev=[(None,0),(200,207,1),(284,291,0),(323,331,1)];od=[(None,1),(204,210,0),(272,279,1),(328,336,0)]   # settled colour after each change: 0 white 1 red
    def st(l):
        c=l[0][1]
        for a,b,n in l[1:]:
            if tA>=b:c=n
            elif tA>=a:return [2 if n else 3,(tA-a)/(b-a)]
        return [c,0.]
    return [float(max(0,min(1,(191.5-tA)/2.)))]+st(ev)+st(od)
HT=dict(SON=1.83,S20=1.88,S27=1.72,S17=1.87,S10=1.88,S15=1.88,S4=1.87,S5=1.89,S6=1.87,S24=1.76,S22=1.95,B2=1.78,B11=1.83,B5=1.85,B12=1.75,B13=1.83,B23=1.82,B6=1.82,B4=1.85,B19=1.80,B9=1.91,BGK=1.91,REF=1.80)   # heights
