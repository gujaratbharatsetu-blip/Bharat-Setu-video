#!/bin/bash
# voice.mp3 stopped at 2 minutes; tail.mp3 holds the ending. Joins at 115.13 s and cleans -> voice.wav
ffmpeg -v error -y -t 115.13 -i voice.mp3 -i tail.mp3 -filter_complex "[0:a]aresample=44100,aformat=channel_layouts=stereo[a];[1:a]aresample=44100,aformat=channel_layouts=stereo[b];[a][b]concat=n=2:v=0:a=1" j.wav && bash ../voice_clean.sh j.wav voice.wav && rm j.wav
