# Demo: gestos automáticos por expressão + cenários detalhados (kit longo).
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "estilos", "roblox-longo", "kit")))
from longo import VideoLongo, S16
PLANOS = [  # (cenário, [(quem, x, expr, entrada)])
    (S16.fachada(), [("rewind", 760, "normal", "esquerda"), ("mia", 1160, "feliz", "direita")]),
    (S16.cozinha(), [("mom", 700, "raiva", "corte"), ("rewind", 1200, "espanto", "corte")]),
    (S16.sala(), [("granny", 960, "estrela", "corte")]),
    (S16.refeitorio(), [("oops", 700, "triste", "corte"), ("mia", 1200, "gargalhada", "corte")]),
    (S16.quarto(True), [("rewind", 960, "susto", "corte")]),
    (S16.rua(), [("dad", 700, "confiante", "corte"), ("rewind", 1150, "feliz", "pop")]),
    (S16.sala_aula(), [("oops", 960, "normal", "esquerda")]),
    (S16.pizzaria(), [("rewind", 600, "estrela", "corte"), ("mia", 960, "estrela", "corte"), ("granny", 1320, "estrela", "corte")]),
]
DUR = 2.5
v = VideoLongo("demo", DUR * len(PLANOS), [])
for k, (fundo, elenco) in enumerate(PLANOS):
    a, b = k * DUR, (k + 1) * DUR
    c = v.cena(f"p{k}", a, b, fundo)
    for quem, x, expr, ent in elenco:
        c.boneco(quem, a, b, x=x, y=1010, h=720, expr=expr, entrada=ent)
v.gravar(".")
