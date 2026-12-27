if status is-interactive
    set -g fish_greeting ""
    set -l animations (command find "$HOME/.config/fastfetch/animations" -maxdepth 1 -type f -name "*.gif" -print)
    if test (count $animations) -gt 0
        set -l selected $animations[(random 1 (count $animations))]
        fastfetch --logo "$selected" --logo-type kitty --logo-width 34 --logo-animation-frame 0 --show-errors
        printf "\n"
    end
end
