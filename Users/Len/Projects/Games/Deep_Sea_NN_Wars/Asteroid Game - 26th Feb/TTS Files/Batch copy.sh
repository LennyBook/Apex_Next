#!/bin/bash


say -v cello -f/Users/len/Desktop/cellowelcome.txt -o /Users/len/Desktop/welcome
say -v jamie -f/Users/len/Desktop/welcome.txt -o /Users/len/Desktop/welcome2
say -v isha -f/Users/len/Desktop/welcome.txt -o /Users/len/Desktop/welcome3

say -v wobble -f/Users/len/Desktop/maha.txt -o /Users/len/Desktop/Maha
say -v wobble -f/Users/len/Desktop/maha2.txt -o /Users/len/Desktop/Maha2
say -v wobble -f/Users/len/Desktop/maha3.txt -o /Users/len/Desktop/Maha3

for f in *.aiff; do ./ffmpeg -i "$f" "${f%.aiff}.wav"; done
mv *.aiff > ./Masters
