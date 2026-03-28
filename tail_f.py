#!/usr/bin/env python3
"""tail_f - Tail files with follow mode and filtering."""
import sys,os,time,re
def tail(path,n=10):
    with open(path) as f:
        lines=f.readlines();return lines[-n:]
def follow(path,pattern=None):
    with open(path) as f:
        f.seek(0,2)
        while True:
            line=f.readline()
            if line:
                if pattern is None or re.search(pattern,line):sys.stdout.write(line);sys.stdout.flush()
            else:time.sleep(0.1)
if __name__=="__main__":
    import argparse
    p=argparse.ArgumentParser();p.add_argument("file");p.add_argument("-n","--lines",type=int,default=10)
    p.add_argument("-f","--follow",action="store_true");p.add_argument("-g","--grep")
    a=p.parse_args()
    for line in tail(a.file,a.lines):
        if a.grep is None or re.search(a.grep,line):sys.stdout.write(line)
    if a.follow:follow(a.file,a.grep)
