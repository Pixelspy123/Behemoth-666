if status is-interactive
    function __prompt_spacing_after_command --on-event fish_postexec
        printf '\n'
    end
end
