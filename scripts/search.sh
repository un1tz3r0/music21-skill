#!/bin/bash
if [ "$1" == "" ]; then
    echo "Usage: $0 <keyword>"
    exit 1
fi
# Simple grep search within reference directory
grep -ri "$1" reference/
