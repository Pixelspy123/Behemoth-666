
# Space Invaders - arcade animation for Fish

set -l frames 96

for frame in (seq 1 $frames)
    set -l phase (math "$frame % 48")

    if test $phase -le 24
        set -l offset $phase
    else
        set -l offset (math "48 - $phase")
    end

    set -l ship_phase (math "$frame % 120")

    if test $ship_phase -le 60
        set -l ship_x (math "2 + $ship_phase")
    else
        set -l ship_x (math "2 + 120 - $ship_phase")
    end

    set -l bullet_y (math "17 - $frame % 13")

    printf "\033[2J\033[H"
    printf "\033[1;36m       SPACE INVADERS\033[0m\n"
    printf "\033[2;33m SCORE: "(math "$frame * 10")"       LIVES: 03\033[0m\n"

    for alien_row in 4 7 10
        for alien_col in (seq 0 5)
            set -l x (math "3 + $alien_col * 9 + $offset")

            if test (math "$frame % 2") -eq 0
                printf "\033[%d;%dH\033[1;32m%s\033[0m" $alien_row $x "<0>"
            else
                printf "\033[%d;%dH\033[1;32m%s\033[0m" $alien_row $x "<V>"
            end
        end
    end

    printf "\033[%d;%dH\033[1;31m|\033[0m" $bullet_y (math "$ship_x + 2")
    printf "\033[19;%dH\033[1;36m%s\033[0m" $ship_x "<A>"

    printf "\033[21;2H\033[90m==============================================\033[0m"

    sleep 0.09
end

printf "\033[2J\033[H"
