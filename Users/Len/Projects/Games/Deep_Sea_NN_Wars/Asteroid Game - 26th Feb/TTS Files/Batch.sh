#!/bin/bash

How to tell script what folder to run from?

say -v cello -f [playername] -o Scripts/Temp/Namev1
say -v isha -f [playername] -o Namev2
say -v jamie -f [playername] -o Namev3
say -v wobble -f [playername] -o Namev4

for f in *.aiff; do ./ffmpeg -i "$f" "${f%.aiff}.wav"; done
mv *.wav Sound/Player
rm *.aiff





