#!/bin/bash
# check stills in parallel: ./qa.sh from to name [from to name ...]
while [ $# -gt 0 ]; do python3 ml_video.py qa $1 $2 $3 2>&1 | grep -vi fontconfig | tail -4 & shift 3; done; wait
