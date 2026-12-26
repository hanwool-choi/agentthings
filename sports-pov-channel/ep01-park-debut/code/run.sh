#!/bin/bash
# run.sh <first> <last> <step> <chunk>  (env passed through) : render in restartable chunks, one process at a time
cd "$(dirname "$0")"
for((a=$1;a<=$2;a+=$4*$3));do b=$((a+$4*$3-$3)); [ $b -gt $2 ] && b=$2; FR=$(seq -s, $a $3 $b) python3 scene5.py 2>&1 | grep --line-buffered -E "Error|error|^[0-9]+s (ready|[0-9]+ )" ; done
