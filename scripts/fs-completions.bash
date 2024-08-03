_fs()
{
    COMPREPLY=()
    local cur prev words cword
    _init_completion || return
    local subcmds="new list start toggle drop"
    if [[ ${cword} -eq 1 ]]; then
        COMPREPLY=( $(compgen -W "${subcmds}" -- ${cur}) )
    fi
}
complete -F _fs fs

