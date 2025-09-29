# Add to .config/sway/config

for_window [app_id="pomodoro"] floating enable, sticky enable, border none, move position 96ppt 0ppt
exec $HOME/[path to project]/timer/.venv/bin/python3 $HOME/[path to project]/timer/pomodoro.py
