#!/bin/bash
# Approved BHARAT SETU voice clarity chain. Usage: voice_clean.sh in.mp3 out.wav
ffmpeg -v error -y -i "$1" -ar 44100 -ac 2 -af "highpass=f=80,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.0:g=3,equalizer=f=9000:t=q:w=1.5:g=1.5,deesser=i=0.3,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=2,aecho=0.8:0.5:18:0.06,loudnorm=I=-16:TP=-1.5" "$2"
