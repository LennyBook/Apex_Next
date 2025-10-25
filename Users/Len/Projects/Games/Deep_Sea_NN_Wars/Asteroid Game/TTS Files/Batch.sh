#!/bin/bash

say -v cello -f fowchie.txt -o fowchie
say -v isha -f fowchie.txt -o fowchie1
say -v jamie -f fowchie.txt -o fowchie2
say -v wobble -f fowchie.txt -o fowchie3

for f in *.aiff; do ./ffmpeg -i "$f" "${f%.aiff}.wav"; done
mv *.wav Masters
rm *.aiff
