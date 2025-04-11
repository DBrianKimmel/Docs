#!/bin/bash

cd /NAS/Projects/Omada/src
cp ./run-omada-appdev.sh /usr/local/bin/
sudo chmod a+x /usr/local/bin/run-omada-appdev.sh
#source omadaappenv/bin/activate

./appMain.py

### END DBK
