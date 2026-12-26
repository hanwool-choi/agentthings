# interleaved full render, one process at a time (7 GB each); coarse to fine
cd "$(dirname "$0")"; export OUT=full Q=.667 S=10
for st in 8 4 2 1; do WHO=hero,mate,def1,def2,def3,gk ./run.sh 0 227 $st 20; WHO=hero,mate,def1,def3,pal,mat2 ./run.sh 228 383 $st 20; done
