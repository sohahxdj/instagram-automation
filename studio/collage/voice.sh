#!/bin/bash
# warm intimate voice chain, keeps the pauses (max ~0.95s): voice.sh raw.wav v.wav
ffmpeg -y -v error -i "$1" -af "highpass=f=65,equalizer=f=190:t=q:w=1:g=2.5,equalizer=f=4200:t=q:w=1.2:g=-1.5,lowpass=f=13000,silenceremove=start_periods=1:start_threshold=-46dB:stop_periods=-1:stop_duration=0.95:stop_threshold=-46dB:stop_silence=0.9,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=3,afade=t=in:d=0.02" "$2"
