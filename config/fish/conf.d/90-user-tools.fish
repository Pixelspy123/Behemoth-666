alias ll="ls -lah"
alias la="ls -A"
alias l="ls -CF"
alias ..="cd .."
alias ...="cd ../.."
alias ....="cd ../../.."
alias cls="clear"
alias grep="grep --color=auto"
alias py="python"

function mkvenv
    if test -e .venv
        echo "A .venv directory already exists."
        return 1
    end
    uv venv .venv; and source .venv/bin/activate.fish
end

function venv-on
    if test -f .venv/bin/activate.fish
        source .venv/bin/activate.fish
    else
        echo "No .venv found in the current directory."
        return 1
    end
end
function venv-off
    if set -q VIRTUAL_ENV
        deactivate
    else
        echo "No active virtual environment."
    end
end

function venv-rm
    if not test -d .venv
        echo "No .venv directory found."
        return 1
    end
    if set -q VIRTUAL_ENV
        echo "Deactivate the environment before removing it."
        return 1
    end
    read -P "Remove this project's .venv? [y/N] " answer
    if test "$answer" = y -o "$answer" = Y
        rm -rf .venv
        echo "Virtual environment removed."
    else
        echo "Cancelled."
    end
end
