#!/bin/bash
# Chaque dessin de personnage du mod qui a une mort (b?) doit avoir son corps au sol (r?.frm) : sans lui, le moteur plante en revenant sur la carte. Rien a lire : tout va bien.
cd "${1:-$(dirname "$0")/../work/game/mods/dernier_boulon}/art/critters" || exit 1; bad=0
for f in *r[a-p].fr0; do [ -f "${f%.fr0}.frm" ] || { echo "!!! CORPS SANS DESSIN : ${f%.fr0}"; bad=1; }; done
for f in *b[a-p].fr0 *b[a-p].frm; do s=${f%.fr?}; r=${s:0:6}r${s:7:1}; [ -f "$r.frm" ] || { echo "!!! MORT SANS CORPS : $s"; bad=1; }; done; [ $bad = 0 ] && echo "corps au sol : tous la"; exit $bad
