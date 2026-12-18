"""Gera as imagens em pixel art do README.

Mesma paleta e mesmo personagem do site vcoutinho.dev (repositório curriculo).
Rodar com `python3 assets/gerar.py` depois de mudar qualquer desenho.
"""
from pathlib import Path

PASTA = Path(__file__).parent

# Cada letra é uma cor; ponto é transparente.
CORES = {
    'h': '#2a1c17', 's': '#ecc0a0', 'k': '#1b1b3a', 'g': '#1b1b3a', 'l': '#f4f8fa',
    'm': '#4a2f22', 'a': '#a8503f', 'w': '#ffffff', 'c': '#bcc6df', 'd': '#27305e',
    't': '#3a2a22', 'y': '#ffc531', 'o': '#d9822b', 'r': '#e8412c', 'b': '#6fc3ef',
    'v': '#46b978', 'n': '#4a4f8f', 'e': '#fff4d6',
}

CORPO = ['...hhhhhh...', '..hhhhhhhh..', '..hhsshhhh..', '..hssssssh..', '..gggssggg..',
         '..gllggllg..', '..glkssklg..', '..gggssggg..', '..ssssssss..', '..ssssssss..',
         '..sssaasss..', '...ssssss...', '....ssss....', '..wwcwwcww..', '.wwwwccwwww.',
         '.wcwwccwwcw.', '.scwwccwwcs.', '...wwccww...', '...dddddd...']
PERNAS = [
    ['...dd..dd...', '...dd..dd...', '...dd..dd...', '...tt..tt...'],
    ['...dd.dd....', '..dd...dd...', '.dd.....dd..', '.tt.....tt..'],
    ['....dddd....', '....dddd....', '....dd.d....', '....tt.t....'],
]
FATIA = ['..kkkkkkk..', '.kyyyyyyyk.', '.koooooook.', '..kyryyyk..', '..kyyyryk..',
         '...kyryk...', '...kyyyk...', '....kyk....', '.....k.....']
PRANCHETA = ['..kkkkkk..', '.kkyyyykk.', '.kekkkkek.', '.keeeeeek.', '.kerrreek.',
             '.keeeeeek.', '.kerrrrek.', '.keeeeeek.', '.kerreeek.', '.kkkkkkkk.']
BALAO = ['.kkkkkkkkkkkk.', 'kwwwwwwwwwwwwk', 'kwwwwwwwwwwwwk', 'kwwkwwkwwkwwwk',
         'kwwwwwwwwwwwwk', '.kkkwwkkkkkkk.', '...kwwk.......', '...kwk........', '...kk.........']
FAISCA = ['......kk......', '......ky......', '.....kyyk.....', '..kkkyyyykkk..',
          'kkyyyywwyyyykk', '..kkkyyyykkk..', '.....kyyk.....', '......ky......', '......kk......']

ICONES = {
    'prancheta': ['....kkkkkk....', '..kkkyyyykkk..', '..kcckkkkcck..', '..kcccccccck..',
                  '..kcrrrrccck..', '..kcccccccck..', '..kcrrrrrrck..', '..kcccccccck..',
                  '..kcrrrcccck..', '..kcccccccck..', '..kkkkkkkkkk..', '..............'],
    'pizza': ['..kkkkkkkkkk..', '.kyyyyyyyyyyk.', '.kooooooooook.', '..kyyryyyyyk..',
              '..kyyyyyryyk..', '...kyryyyyk...', '...kyyyyyyk...', '....kyyryk....',
              '....kyyyyk....', '.....kyyk.....', '.....kyyk.....', '......kk......'],
    'servidor': ['.kkkkkkkkkkkk.', '.knnnnnnnnvnk.', '.knwwwwnnnrnk.', '.kkkkkkkkkkkk.',
                 '.knnnnnnnnvnk.', '.knwwwwnnnvnk.', '.kkkkkkkkkkkk.', '.knnnnnnnnynk.',
                 '.knwwwwnnnvnk.', '.kkkkkkkkkkkk.', '...kk....kk...', '..kkkk..kkkk..'],
    'relogio': ['.kkkkkkkkkkkk.', 'kbbbbbbbbbbbbk', 'kbbyybbbbbbbbk', 'kbbyybbbbbbbbk',
                'kbbbbwwbwwbbbk', 'kbbbbwbbwbbbbk', 'kbbbbwwbwwbbbk', 'kbbbbbbbbbbbbk',
                'kvvvvvvvvvvvvk', '.kkkkkkkkkkkk.', '....kkkkkk....', '...kkkkkkkk...'],
    'chapeu': ['..............', '......kk......', '....kkddkk....', '..kkddddddkk..',
               'kkddddddddddkk', '..kkddddddkkyk', '....kkddkk..y.', '...kddddddk.y.',
               '...kddddddk.y.', '...kddddddkyy.', '...kkkkkkkk...', '..............'],
    'codigo': ['kkkkkkkkkkkkkk', 'knnnnnnnnnnnnk', 'kkkkkkkkkkkkkk', 'k............k',
               'k..v.........k', 'k...v...yyy..k', 'k....v.......k', 'k...v........k',
               'k..v.........k', 'k............k', 'kkkkkkkkkkkkkk', '..............'],
}


def rects(linhas, x=0, y=0):
    """Converte o desenho em retângulos, juntando pixels vizinhos da mesma cor."""
    saida = []
    for j, linha in enumerate(linhas):
        i = 0
        while i < len(linha):
            ch = linha[i]
            if ch == '.':
                i += 1
                continue
            fim = i
            while fim + 1 < len(linha) and linha[fim + 1] == ch:
                fim += 1
            saida.append(f'<rect x="{x + i}" y="{y + j}" width="{fim - i + 1}" height="1" fill="{CORES[ch]}"/>')
            i = fim + 1
    return ''.join(saida)


def r(x, y, w, h, cor, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}"{extra}/>'


def icone(nome):
    linhas = ICONES[nome]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 14 {len(linhas)}" '
            f'width="42" height="{len(linhas) * 3}" shape-rendering="crispEdges">'
            f'{rects(linhas)}</svg>\n')


# Cena: largura 240 x altura 72 em pixels lógicos; o SVG é escalado 4x no README.
W, H, CHAO = 240, 72, 54
CICLO = 14  # segundos
X_INICIO, X_FIM = 50, 182


def ponte():
    p = []
    # Céu em faixas, do topo da noite ao horizonte arroxeado.
    faixas = ['#0e1033', '#15173f', '#1b1d4d', '#20235a', '#2c2670', '#3a2f7d']
    altura = CHAO // len(faixas) + 1
    for n, cor in enumerate(faixas):
        p.append(r(0, n * altura, W, altura, cor))
    estrelas = [(14, 6), (37, 15), (60, 4), (83, 11), (104, 3), (126, 14), (141, 7),
                (163, 3), (176, 12), (199, 5), (219, 13), (231, 4), (92, 21), (150, 19)]
    for n, (x, y) in enumerate(estrelas):
        p.append(r(x, y, 1, 1, '#fff4d6', f' class="estrela" style="animation-delay:-{n * 0.37:.2f}s"'))
    p.append(rects(['..eee.', '.ee...', 'ee....', 'ee....', 'ee....', '.ee...', '..eee.'], 112, 6))  # lua

    # Cidade ao fundo.
    for x, w, h in [(0, 14, 10), (16, 10, 16), (60, 12, 8), (74, 8, 13), (120, 16, 9),
                    (150, 10, 14), (162, 12, 7), (226, 14, 12)]:
        p.append(r(x, CHAO - h, w, h, '#2b2d6b'))

    # Água sob a ponte, com reflexo que corre.
    p.append(r(0, CHAO, W, H - CHAO, '#20235a'))
    p.append('<g class="agua">')
    for x in range(-24, W + 24, 12):
        p.append(r(x, CHAO + 8, 5, 1, '#4a4f8f'))
        p.append(r(x + 6, CHAO + 13, 4, 1, '#4a4f8f'))
    p.append('</g>')

    # Margens: negócio à esquerda, tecnologia à direita.
    p.append(r(0, CHAO, 58, H - CHAO, '#3b3d5e') + r(0, CHAO, 58, 2, '#6f6d88'))
    p.append(r(180, CHAO, 60, H - CHAO, '#3b3d5e') + r(180, CHAO, 60, 2, '#6f6d88'))

    # Ponte de madeira com corrimão.
    p.append(r(56, CHAO, 126, 3, '#a8503f') + r(56, CHAO + 3, 126, 1, '#4a2f22'))
    for x in range(58, 182, 8):
        p.append(r(x, CHAO - 6, 1, 6, '#4a2f22'))
    p.append(r(56, CHAO - 6, 126, 1, '#a8503f'))
    for x in (66, 118, 170):
        p.append(r(x, CHAO + 4, 2, H - CHAO - 4, '#4a2f22'))

    # Negócio: a pizzaria, com toldo listrado e janelas acesas.
    bx, by = 6, CHAO - 30
    p.append(r(bx, by + 6, 40, 24, '#fff4d6'))
    for i in range(0, 40, 4):
        p.append(r(bx + i, by + 3, 4, 4, '#e8412c' if i % 8 == 0 else '#fff4d6'))
    p.append(r(bx - 1, by + 2, 42, 1, '#1b1b3a') + r(bx - 1, by + 7, 42, 1, '#1b1b3a'))
    p.append(r(bx + 4, by + 11, 9, 7, '#1b1b3a') + r(bx + 5, by + 12, 7, 5, '#ffc531'))
    p.append(r(bx + 27, by + 11, 9, 7, '#1b1b3a') + r(bx + 28, by + 12, 7, 5, '#ffc531'))
    p.append(r(bx + 16, by + 15, 8, 15, '#1b1b3a') + r(bx + 17, by + 16, 6, 14, '#a8503f'))
    p.append(r(bx + 21, by + 23, 1, 1, '#ffc531'))
    p.append(f'<g class="pedido">{rects(BALAO, bx + 20, by - 11)}</g>')

    # Tecnologia: rack de servidores com luzes piscando.
    sx, sy = 196, CHAO - 32
    p.append(r(sx, sy, 30, 32, '#1b1b3a'))
    for n in range(4):
        y = sy + 2 + n * 7
        p.append(r(sx + 2, y, 26, 6, '#4a4f8f') + r(sx + 4, y + 2, 10, 2, '#bcc6df'))
        for m, cor in enumerate(['#46b978', '#ffc531', '#46b978']):
            p.append(r(sx + 18 + m * 3, y + 2, 2, 2, cor,
                       f' class="led" style="animation-delay:-{(n * 3 + m) * 0.29:.2f}s"'))
    p.append(f'<g class="pronto">{rects(FAISCA, sx + 8, sy - 12)}</g>')

    # Personagem: anda até o servidor com o pedido e volta com a pizza.
    pernas_paradas = rects(PERNAS[0], 0, 19)
    passos = (f'<g class="passo-a">{rects(PERNAS[1], 0, 19)}</g>'
              f'<g class="passo-b">{rects(PERNAS[0], 0, 19)}</g>'
              f'<g class="passo-c">{rects(PERNAS[2], 0, 19)}</g>')
    p.append(f'<g transform="translate({X_INICIO} {CHAO - 23})"><g class="caminho"><g class="vira">'
             f'<rect x="2" y="23" width="8" height="1" fill="#1b1b3a" opacity=".35"/>'
             f'<g class="corpo">{rects(CORPO)}</g>'
             f'<g class="parado">{pernas_paradas}</g><g class="andando">{passos}</g>'
             f'<g class="leva-pedido">{rects(PRANCHETA, 1, -12)}</g>'
             f'<g class="leva-pizza">{rects(FATIA, 0, -11)}</g>'
             f'</g></g></g>')

    d = X_FIM - X_INICIO
    estilo = f'''
.estrela {{ animation: brilho 3.1s steps(1, end) infinite; }}
@keyframes brilho {{ 0%, 70% {{ opacity: 1; }} 71%, 85% {{ opacity: .25; }} 86% {{ opacity: 1; }} }}
.led {{ animation: pisca 1.7s steps(1, end) infinite; }}
@keyframes pisca {{ 0%, 60% {{ opacity: 1; }} 61% {{ opacity: .2; }} }}
.agua {{ animation: corre 4s linear infinite; }}
@keyframes corre {{ from {{ transform: translateX(0); }} to {{ transform: translateX(12px); }} }}
.caminho, .vira, .andando, .parado, .leva-pedido, .leva-pizza, .pedido, .pronto
  {{ animation-duration: {CICLO}s; animation-iteration-count: infinite; }}
.caminho {{ animation-name: caminho; animation-timing-function: linear; }}
@keyframes caminho {{
  0%, 12% {{ transform: translateX(0); }}
  48%, 62% {{ transform: translateX({d}px); }}
  96%, 100% {{ transform: translateX(0); }} }}
.vira {{ transform-box: fill-box; transform-origin: center; animation-name: vira; animation-timing-function: steps(1, end); }}
@keyframes vira {{ 0%, 54% {{ transform: scaleX(1); }} 55%, 99% {{ transform: scaleX(-1); }} 100% {{ transform: scaleX(1); }} }}
.andando {{ animation-name: andando; animation-timing-function: steps(1, end); }}
@keyframes andando {{ 0%, 12% {{ opacity: 0; }} 12.01%, 48% {{ opacity: 1; }} 48.01%, 62% {{ opacity: 0; }} 62.01%, 96% {{ opacity: 1; }} 96.01% {{ opacity: 0; }} }}
.parado {{ animation-name: parado; animation-timing-function: steps(1, end); }}
@keyframes parado {{ 0%, 12% {{ opacity: 1; }} 12.01%, 48% {{ opacity: 0; }} 48.01%, 62% {{ opacity: 1; }} 62.01%, 96% {{ opacity: 0; }} 96.01% {{ opacity: 1; }} }}
.passo-a, .passo-b, .passo-c {{ animation: .56s steps(1, end) infinite; }}
.passo-a {{ animation-name: passo-a; }} .passo-b {{ animation-name: passo-b; }} .passo-c {{ animation-name: passo-c; }}
@keyframes passo-a {{ 0% {{ opacity: 1; }} 25%, 100% {{ opacity: 0; }} }}
@keyframes passo-b {{ 0% {{ opacity: 0; }} 25% {{ opacity: 1; }} 50% {{ opacity: 0; }} 75% {{ opacity: 1; }} }}
@keyframes passo-c {{ 0%, 50% {{ opacity: 0; }} 50.01% {{ opacity: 1; }} 75% {{ opacity: 0; }} }}
.pedido {{ animation-name: pedido; animation-timing-function: steps(1, end); }}
@keyframes pedido {{ 0% {{ opacity: 0; }} 2%, 11% {{ opacity: 1; }} 11.01% {{ opacity: 0; }} }}
.leva-pedido {{ animation-name: leva-pedido; animation-timing-function: steps(1, end); }}
@keyframes leva-pedido {{ 0%, 10% {{ opacity: 0; }} 10.01%, 50% {{ opacity: 1; }} 50.01% {{ opacity: 0; }} }}
.pronto {{ animation-name: pronto; animation-timing-function: steps(1, end); }}
@keyframes pronto {{ 0%, 50% {{ opacity: 0; }} 50.01%, 53% {{ opacity: 1; }} 53.01%, 55% {{ opacity: 0; }} 55.01%, 60% {{ opacity: 1; }} 60.01% {{ opacity: 0; }} }}
.leva-pizza {{ animation-name: leva-pizza; animation-timing-function: steps(1, end); }}
@keyframes leva-pizza {{ 0%, 58% {{ opacity: 0; }} 58.01%, 97% {{ opacity: 1; }} 97.01% {{ opacity: 0; }} }}
@media (prefers-reduced-motion: reduce) {{
  * {{ animation: none !important; }}
  .andando, .leva-pizza, .pronto {{ opacity: 0; }}
}}
'''
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 4}" height="{H * 4}" '
            f'shape-rendering="crispEdges" role="img" aria-label="Vinicius atravessa uma ponte levando um pedido '
            f'da pizzaria até o servidor e volta com a pizza pronta">'
            f'<style>{estilo}</style>{"".join(p)}</svg>\n')


if __name__ == '__main__':
    (PASTA / 'ponte.svg').write_text(ponte())
    for nome in ICONES:
        (PASTA / f'{nome}.svg').write_text(icone(nome))
    print('ok:', sorted(f.name for f in PASTA.glob('*.svg')))
