#!/bin/bash
# alle vaste beelden naar renders/: camera, zon (richting,hoogte), belichting, formaat
cd "$(dirname "$0")"; printf '%s\n' "geheel 215,52 -.05 1400x1050" "straat 215,52 -.05 1400x1050" "zijgevel 225,50 -.05 1400x1050" "deur 215,52 -.05 1400x1050" "terras 240,48 -.05 1400x1050" "lucht 215,52 -.1 1400x1100" "lucht_dak 215,52 -.1 1400x1100" "achter 270,48 -.05 1400x1050" |
xargs -P 2 -L 1 sh -c './render.sh --camera $0 --zon $1 --licht=$2 --formaat $3 --samples ${SAMPLES:-72} >/dev/null 2>&1 && echo $0'
