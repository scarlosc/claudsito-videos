cd /home/claude/work/memo3d
L=""; c=0; for n in $(seq 66 395); do [ -f f/$(printf %03d $n).png ] || { L="$L $n"; c=$((c+1)); }; [ $c -ge 42 ] && break; done
[ -n "$L" ] && timeout 590 python3 memo2.py $L > log.txt 2>&1
echo "listos: $(ls f | wc -l)/396"; grep -E "^Traceback|Error:" log.txt | head -3
