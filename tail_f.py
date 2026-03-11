#!/usr/bin/env python3
"""tail_f - Follow file changes like tail -f with patterns. Zero deps."""
import sys,time,re,os
def main():
    if len(sys.argv)<2:print('Usage: tail_f.py <file> [--grep pattern] [-n lines]');sys.exit(1)
    fn=sys.argv[1];pattern=None;n=10
    if '--grep' in sys.argv:pattern=re.compile(sys.argv[sys.argv.index('--grep')+1])
    if '-n' in sys.argv:n=int(sys.argv[sys.argv.index('-n')+1])
    with open(fn) as f:
        lines=f.readlines();start=max(0,len(lines)-n)
        for l in lines[start:]:
            if not pattern or pattern.search(l):print(l,end='')
        try:
            while True:
                line=f.readline()
                if line:
                    if not pattern or pattern.search(line):print(line,end='')
                else:time.sleep(0.5)
        except KeyboardInterrupt:pass
if __name__=='__main__':main()
