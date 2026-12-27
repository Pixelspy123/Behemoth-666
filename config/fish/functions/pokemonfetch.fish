function pokemonfetch --description "Display a random animated Pokemon in Fastfetch"
    set -l gif_dir "$HOME/.cache/fastfetch/animations-full"
    set -l animations (command find "$gif_dir" -maxdepth 1 -type f -name "*.gif" -print)
    if test (count $animations) -eq 0
        echo "No Pokemon GIFs found in $gif_dir"
        return 1
    end
    set -l selected $animations[(random 1 (count $animations))]
    fastfetch --logo "$selected" --logo-type kitty --logo-width 34 --show-errors $argv
end
