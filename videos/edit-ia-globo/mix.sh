set -e
ffmpeg -v error -y -i src/IMG_5205.MOV  -i /home/user/unchainedlife-app/brand/sfx-earshot/whoosh_fast_heavy.wav -i /home/user/unchainedlife-app/brand/sfx-earshot/impact_punch.wav  -i /home/user/unchainedlife-app/brand/sfx-earshot/riser_build.wav -i /home/user/unchainedlife-app/brand/sfx-earshot/impact_deep.wav -i /home/user/unchainedlife-app/brand/sfx/ding.mp3  -i /home/user/unchainedlife-app/brand/sfx-earshot/whoosh_big_swell.wav -i /home/user/unchainedlife-app/brand/sfx-earshot/whoosh_fast_crisp.wav -i /home/user/unchainedlife-app/brand/sfx-earshot/impact_punch.wav -i /home/user/unchainedlife-app/brand/sfx/pop.mp3  -filter_complex "
 [0:a:0]highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,volume=1.0[v];
 [1:a]adelay=2230|2230,volume=0.30[s1];
 [2:a]adelay=2540|2540,volume=0.22[s2];
 [3:a]adelay=12440|12440,volume=0.18[s3];
 [4:a]adelay=14200|14200,volume=0.26[s4];
 [5:a]adelay=14250|14250,volume=0.22[s5];
 [6:a]adelay=24350|24350,volume=0.28[s6];
 [7:a]adelay=31150|31150,volume=0.28[s7];
 [8:a]adelay=31560|31560,volume=0.20[s8];
 [9:a]adelay=36000|36000,volume=0.25[s9];
 [s1][s2][s3][s4][s5][s6][s7][s8][s9]amix=inputs=9:normalize=0[sfx];
 [v][sfx]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]"  -map "[out]" -t 37.94 -c:a pcm_s16le work/mix.wav
