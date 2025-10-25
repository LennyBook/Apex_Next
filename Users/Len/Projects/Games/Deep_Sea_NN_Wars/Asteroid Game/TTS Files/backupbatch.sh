#!/bin/bash

say -v cello -f welcome.txt -o welcome

say -v cello -f racist.txt -o racist
say -v cello -f bullet.txt -o bullet
say -v cello -f bigot.txt -o bigot
say -v cello -f dictator.txt -o dictator
say -v cello -f deadnamer.txt -o deadnamer
say -v cello -f misogynist.txt -o misogynist
say -v cello -f notmyking.txt -o notmyking
say -v cello -f notmypresident.txt -o notmypresident

say -v cello -f cooking.txt -o cooking
say -v cello -f cooking2.txt -o cooking2
say -v cello -f cooking3.txt -o cooking3

say -v cello -f maha.txt -o Maha
say -v cello -f maha2.txt -o Maha2
say -v cello -f maha3.txt -o Maha3

for f in *.aiff; do ./ffmpeg -i "$f" "${f%.aiff}.wav"; done
mv *.wav Masters
rm *.aiff
