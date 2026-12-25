from human3 import *
S=MH+'skins/'
def make(who):
    if who=='hero':return Human3('hero',dict(skin=S+'young_asian_male/young_lightskinned_male_diffuse3.png',shirt=(.70,.70,.69),trim=(.012,.02,.075),shorts=(.012,.02,.080),socks=(.68,.68,.67),band=(-.455,.012,(.012,.02,.075)),sleeve=(.70,.70,.69),boot=dict(up=(.62,.055,.030),ac=(.80,.80,.78),pl=(.018,.018,.020),stud=(.70,.70,.68),lace=(.75,.75,.73))),{'asian':1},mus=.6,nohead=True,skinval=.92)
    X='expression/units/caucasian/'
    return Human3('gk',dict(skin=S+'young_caucasian_male/young_lightskinned_male_diffuse.png',shirt=(.030,.034,.042),pat=((.052,.058,.072),(.016,.018,.023)),trim=(.13,.135,.15),shorts=(.028,.032,.040),socks=(.030,.034,.042),boot=dict(up=(.66,.67,.66),ac=(.015,.016,.02),pl=(.02,.02,.022),stud=(.55,.06,.03),lace=(.70,.70,.69))),{'caucasian':.8,'african':.2},mus=.62,long=True,gloves=(.27,.28,.29),seed=3,skinval=.88,skinsat=1.05,
      face=[(X+'mouth-open',.40),(X+'eyebrows-left-down',.6),(X+'eyebrows-right-down',.6),(X+'nose-compression',.3),('head/head-oval',.5),('nose/nose-hump-incr',.4),('chin/chin-width-incr',.4)])
