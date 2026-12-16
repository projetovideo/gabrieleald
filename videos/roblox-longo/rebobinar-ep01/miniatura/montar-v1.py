# Miniatura 16:9 no padrão medido (texto em cima à esquerda, herói grande com contorno de adesivo, elenco com o efeito, objeto-símbolo, fundo desfocado com raios).
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", "..", "estilos", "roblox-longo", "kit")))
from longo import VideoLongo, S16, K
v = VideoLongo("miniatura", 1.0, [])
c = v.cena("m", 0, 1.0, S16.fachada(), zoom=0)
ADES = "filter:drop-shadow(0 0 0 #fff) drop-shadow(6px 0 0 #fff) drop-shadow(-6px 0 0 #fff) drop-shadow(0 6px 0 #fff) drop-shadow(0 -6px 0 #fff) drop-shadow(0 10px 18px rgba(0,0,0,.45));"
c.objeto('<div style="position:absolute;inset:0;backdrop-filter:blur(10px);background:repeating-conic-gradient(from 0deg at 62% 60%, rgba(255,255,255,.22) 0 7deg, rgba(25,194,194,.18) 7deg 15deg)"></div>', 0, 1, 960, 0, 1920, h=1080, entrada="corte")
for q, x, e in (("granny", 1330, "estrela"), ("mia", 1560, "feliz"), ("oops", 1790, "espanto")):
    c.objeto(f'<div style="width:100%;height:100%;{ADES}">{K.P.boneco(q, "m"+q, e)}</div>', 0, 1, x, 440, 330, h=460, entrada="corte")
c.objeto(f'<div style="width:100%;height:100%;{ADES}">{K.P.rosto("rewind", "mr", "grito", None, "tablet")}</div>', 0, 1, 900, 300, 820, h=960, entrada="corte")
c.objeto('<div style="width:100%;height:100%;background:rgba(25,224,224,.35);border-radius:50%;box-shadow:0 0 120px 60px rgba(25,224,224,.55)"></div>', 0, 1, 1660, 120, 300, h=300, entrada="corte")
c.objeto('<svg viewBox="0 0 200 100" style="width:100%;overflow:visible;filter:drop-shadow(0 0 20px rgba(25,224,224,.9))"><path d="M100 10 L10 50 L100 90 Z M190 10 L100 50 L190 90 Z" fill="#19E0E0" stroke="#2B2340" stroke-width="8" stroke-linejoin="round"/></svg>', 0, 1, 1660, 150, 360, entrada="corte")
TX = ("<div style='text-align:left;line-height:.95'>"
      "<div style='font:400 104px Luckiest Guy;color:#7FE3FF;-webkit-text-stroke:14px #1E2A5A;paint-order:stroke fill;text-shadow:0 8px 0 rgba(0,0,0,.35)'>REWIND</div>"
      "<div style='font:400 104px Luckiest Guy;color:#7FE3FF;-webkit-text-stroke:14px #1E2A5A;paint-order:stroke fill;text-shadow:0 8px 0 rgba(0,0,0,.35)'>REAL</div>"
      "<div style='font:400 210px Luckiest Guy;color:#FFD21F;-webkit-text-stroke:18px #6B3A12;paint-order:stroke fill;text-shadow:0 12px 0 rgba(0,0,0,.4)'>LIFE?!</div></div>")
c.objeto(TX, 0, 1, 380, 50, 700, entrada="corte")
v.gravar(".")
