#!/bin/sh
# Pasang skill dari https://ll.my.id/skill:
#   curl -fsSL https://ll.my.id/skill/pasang.sh | sh -s <nama> [<nama> ...]
# SKILL_DIR    folder tujuan (bawaan: ~/.claude/skills; mis. .claude/skills untuk satu proyek, .agents/skills)
# Setiap berkas dicek sha256-nya terhadap files.txt. Skill yang sudah ada diganti utuh.
set -eu

main() {
    base=${SKILL_BASE:-https://ll.my.id/skill}
    dir=${SKILL_DIR:-$HOME/.claude/skills}
    if [ $# -eq 0 ]; then
        echo "Pakai: curl -fsSL $base/pasang.sh | sh -s <nama-skill> ..."
        echo "Daftar skill: $base/llms.txt"
        exit 2
    fi
    tmp=$(mktemp -d)
    trap 'rm -rf "$tmp"' EXIT
    unduh "$base/files.txt" "$tmp/files.txt"
    tab=$(printf '\t')
    for n in "$@"; do
        case $n in '' | *[!a-z0-9-]*) gagal "nama skill '$n' tidak sah" ;; esac
        grep "^$n$tab" "$tmp/files.txt" > "$tmp/daftar" || gagal "skill $n tidak ada; daftar: $base/llms.txt"
        while IFS="$tab" read -r _ p sum; do
            case $p in /* | *..*) gagal "path $p tidak sah" ;; esac
            mkdir -p "$tmp/$n/$(dirname "$p")"
            unduh "$base/skills/$n/$p" "$tmp/$n/$p"
            [ "$(hash "$tmp/$n/$p")" = "$sum" ] || gagal "checksum $n/$p tidak cocok; tidak dipasang"
            case $p in scripts/*) chmod +x "$tmp/$n/$p" ;; esac
        done < "$tmp/daftar"
        mkdir -p "$dir"
        rm -rf "$dir/$n"
        mv "$tmp/$n" "$dir/$n"
        echo "Terpasang: $dir/$n"
    done
}

hash() {
    if command -v sha256sum > /dev/null; then sha256sum "$1"; else shasum -a 256 "$1"; fi | cut -d' ' -f1
}

unduh() {
    if command -v curl > /dev/null; then
        curl -fsSL --proto '=https' -o "$2" "$1" || gagal "tidak bisa mengunduh $1"
    else
        wget -q -O "$2" "$1" || gagal "tidak bisa mengunduh $1"
    fi
}

gagal() {
    echo "pasang.sh: $1" >&2
    exit 1
}

main "$@"
