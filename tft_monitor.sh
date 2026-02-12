#!/bin/bash
while true; do
    if waydroid shell ps -A | grep -q "com.riotgames.league.teamfighttactics"; then
        # No Bazzite, precisamos passar o PYTHONPATH para o sudo encontrar o evdev
        sudo PYTHONPATH=$PYTHONPATH python3 $HOME/tft_pro.py
    fi
    sleep 5
done
