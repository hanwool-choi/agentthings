"""relook.py name,name,... [out prefix] : give finished scene files the PS2 look without computing the motion again"""
import sys,shutil,json;from common import look
for s in sys.argv[1].split(','):
    o=(sys.argv[2] if len(sys.argv)>2 else '')+s;m=look(json.load(open(s+'.json')));json.dump(m,open(o+'.json','w'))
    if o!=s:shutil.copy(s+'.bin',o+'.bin')
