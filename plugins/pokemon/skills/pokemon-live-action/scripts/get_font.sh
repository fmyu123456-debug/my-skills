#!/bin/bash
# 함렛(Hahmlet, OFL) 가변 폰트 받기 → /home/user/fonts/Hahmlet[wght].ttf
mkdir -p /home/user/fonts
[ -s "/home/user/fonts/Hahmlet[wght].ttf" ] || curl -sSL -o "/home/user/fonts/Hahmlet[wght].ttf" "https://github.com/google/fonts/raw/main/ofl/hahmlet/Hahmlet%5Bwght%5D.ttf"
ls -la /home/user/fonts/
