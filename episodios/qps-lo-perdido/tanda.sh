cd /home/claude/work/perd
for a in 0 30 60 90 120 150 180 210; do /opt/b3d/bin/python escenas.py $(seq $a $((a+29<238?a+29:238))) >> log.txt 2>&1; done; echo LISTO >> log.txt
