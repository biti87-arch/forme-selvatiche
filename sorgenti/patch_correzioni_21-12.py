#!/usr/bin/env python3
"""Riallinea l'app Forme Selvatiche ai libri Animali v2.5.3 e Parassitiche v2.5.3 (21/12/2026)
e mette Pilotare imbarcazioni su Saggezza. Uso: python3 -I patch_correzioni_21-12.py <www/index.html>"""
import sys
P = sys.argv[1]
s = open(P, encoding="utf-8").read()
def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, f"trovato {n} volte (attese {count}): {old[:70]!r}"
    s = s.replace(old, new)
rep("prova Professione marinaio del capitano", "prova di Pilotare imbarcazioni del capitano", 2)
rep("(CD Artigianato Armaiolo 15 + ore di lavoro)", "(Professione (fabbro) CD 15, 30 minuti di lavoro)")
rep("+4 Artigianato (strutture)", "+4 Professione (muratore)")
rep("+8 Fortitudine contro", "+8 ai TS su Tempra contro", 2)
rep('["Pilotare imbarcazioni","Des",0,0,1]', '["Pilotare imbarcazioni","Sag",0,0,1]')
open(P, "w", encoding="utf-8").write(s)
print("ok")
