"""Gera as imagens em pixel art do README.

Mesma paleta e mesmo personagem do site vcoutinho.dev (repositório curriculo).
Rodar com `python3 assets/gerar.py` depois de mudar qualquer desenho.
"""
from pathlib import Path

PASTA = Path(__file__).parent

# Cada letra é uma cor; ponto é transparente.
CORES = {
    'h': '#2a1c17', 's': '#ecc0a0', 'k': '#1b1b3a', 'l': '#f4f8fa',
    'm': '#4a2f22', 'a': '#a8503f', 'w': '#ffffff', 'c': '#bcc6df', 'd': '#27305e',
    't': '#3a2a22', 'y': '#ffc531', 'o': '#d9822b', 'r': '#e8412c', 'b': '#6fc3ef',
    'v': '#46b978', 'n': '#4a4f8f', 'e': '#fff4d6',
}

# Personagem de corpo inteiro: o busto é o avatar do app Financeiro e o corpo foi desenhado em
# alta resolução continuando a camisa; o conjunto foi reduzido de uma vez para pixel art (gerado
# fora deste repositório). Mesmos dados em curriculo/site.js; mudou aqui, mude lá.
PELE = {"a": "#2a1812", "b": "#2d2326", "c": "#2a1811", "d": "#21130d", "e": "#4b3932", "f": "#2a1710", "g": "#2e1b13", "h": "#3b2014", "i": "#42271b", "j": "#9d725c", "k": "#794832", "l": "#e4875c", "m": "#fdab7c", "n": "#e1a17d", "o": "#000000", "p": "#3c4570", "q": "#e5cebf", "r": "#f2b28a", "s": "#f1dbcc", "t": "#fcece0", "u": "#f4e1d4", "v": "#fae9dc", "w": "#fbecdf", "x": "#eddccf", "y": "#fbebde", "z": "#313552", "A": "#343e6d", "B": "#343e6e"}
CORPO = [
    '.............................................................',
    '...........................aaaaaaaa..........................',
    '..........................abbcdcbbba.........................',
    '.......................aaaefghiihgcbaa.......................',
    '......................addghiiiehhiicddaa.....................',
    '...................aaadgiiigiigiiihfiidbaaa..................',
    '..................adgdhihgcdgifdgiihdiifbbba.................',
    '..................agghfdfcffdghhddhigfidhdiaa................',
    '.................aacghgddhgggddcgddhhdidhihbca...............',
    '................abbgghhihhhffggfdddfgdgdhihgjea..............',
    '................adhhddfhhhhhiifffddddddfhhhgbha..............',
    '................adfghfdddfhhhiklljlkihdffgfgifa..............',
    '...............adhfffddkkkgijlllmmmljlidfghigcea.............',
    '...............adhffdgjljlllllmmmmmmlnkiidgggdjca............',
    '..............abgfghgklmmmmmmmmmmmmmnkkllifhhicea............',
    '..............abdghhijmmmmmmmmmmmmmmmmmmmjhdffda.............',
    '..............adhghfenmmmmmmmmmmmmmmmmmmmlkdfgda.............',
    '..............adfgffjmmkfgikjmmmmmmmmmmmmmjhgfda.............',
    '..............abdfdkmnegiiihfilmmmmmmmmmmmnidgba.............',
    '..............aeddgljkjjjkkkghjmmmmmnnmmmmlifha..............',
    '..............aedddkkjlllllljkjmmmnkgffhknmggfa..............',
    '..............ajniemjljkddiklliiejkihfhihkmdgda..............',
    '.............aelljkmjlkkkoddijkmlkklllljkhjddba..............',
    '.............aklllkmjllllljkkjkmmjkkkjjlljhdda...............',
    '.............akmlllmnklllllllklmmkeioeoejlkdda...............',
    '.............akmlnmmmlklmmmljjlmmkjjkiejelkoba...............',
    '.............akmllmmmmnjkkkkjllmmljlllllllejlea..............',
    '.............abmmlmmmmmmmmlllmmmmlklmmllllillea..............',
    '..............ajlkmmmmmmmlmlllmmmllkkjllljjllea..............',
    '...............ademmmmnkkjljjkllllllmljkjmklmba..............',
    '................aemmmmefiikkiikkikllmmmmmmjllpa..............',
    '................aemmmmkkdkjjjklkiijllmmmmnlmea...............',
    '................aemmmmlljjqqrllljkkiilmmmjjka................',
    '.................akmmmmmmllsttturlkhgimmmjba.................',
    '.................aenmmmmmmlllrqsqjijkkmmnea..................',
    '..................aemmmmmmmmllllllmmlmmmjea..................',
    '..................aekmmmmmmmllmmmmmmmmmnea...................',
    '...................abjmmmmmmljlmmmmmmmnea....................',
    '..................apdkkmmmmmmmmmmmmmmlba.....................',
    '.................apjjklikllnmmmmmmmnkda......................',
    '.................aeqjkmliekjlllllkkhjqba.....................',
    '................aaesjjmmlkihikkkhijkjqjbaa...................',
    '..............aabenvqjlmmllkkkiekllkjrqekbaa.................',
    '............aaokjjsvujjmmllllllllllkjqqnjjedaa...............',
    '...........abdqqvnuvvqelmmlllllllllknqqqjqnneea..............',
    '...........ajqvvqnwvvvqinmmllllllljjquqqnqqqqjba.............',
    '...........avuvsqnvvvvvqklmmlllllljqsvxqqqqqqsxea............',
    '...........auxsvvnvvvvvvnkjlllllljjsvvvuvjqqsssska...........',
    '........aaaasvvvvnvvvvqnqqkjlllllkqxnqwvvnqquvusqaaaa........',
    '.......acffjuvvwvnvwqnnnjvqjjmmmkqvqnnjxvqnuvvvuqccffa.......',
    '......afknquxuwvvqnnnqqrnnuxjlmjrvqnqqrnnnqvvvvqvuqnea.......',
    '......aixttvuquvvvsqqqqsqrjnxkjevqjqqqqqqsvvvvusvtttqia......',
    '.....acqtttwvssvvvwwvusvsqqqqjeqnnqqqssuvvwwvvquyttttnfa.....',
    '....afjttttvvsquvvvvwvvvvssqqjqjjqqssvvvvvtvvvqvvtttttjfa....',
    '....aevttttwvsqqvvvwtwttvvvxqnqnqsuuvvvvvvwvvsqvvtttttuea....',
    '...afntttttwvvqqvvvwyttttvvvqqqqxsvvvvvvvtvvvqqvvttttttjfa...',
    '...acqttttttvvsquvywtwtwtvvvqqqqusvvvvvvvvvvvsqvvttttttnca...',
    '...afqttttttvvuqqyvywtwvvvvvqqvvuqvvvvvvyvyvxqqvvttttttnfa...',
    '...acqtttsvuuvvqqyvvvvyyvyvvqqvvvqvvvvyvvvvvsqsvxtvstttqca...',
    '...afqttvsvuquvqqsvvyyyyvvuuqqvvvqvvvvvvvvvvsquustvsvttqfa...',
    '...afxttvsvuqqvqqqvvvyyvvvusqqvvvsvvvvvvvvvvsqvqqtvsvttqca...',
    '...afxttvstjjuvuuuttytttttvuuuuvvvtyyvyyyvxxsqxsjntsvttqfa...',
    '...actttvstjjtttttttttttttttttuvtttttttttusssssseqtsvttxfa...',
    '...agtttvstnktttttttttttttttttuvtttttttttusssssseqtsvttuca...',
    '...aitttvstqetttttttttttttttttuvtttttttttussssssgutsvtttca...',
    '...aitttustxhttttttttttttttttyvvtttttttttusssssqhttsutttga...',
    '...aetttusttguttttttttttttttttvvtttttttttusssssqettsutttia...',
    '...aetttustteqttttttttttttttttuvtttttttttusssssnkttsutttia...',
    '...aetttusttknttttttttttttttttuvtttttttttusssssjjttsutttea...',
    '...aeqqqqxttjnttttttttttttttttuvtttttttttusssssjjttsqqqqea...',
    '..aceeihcccigjttttttttttttttttvvtttttttttusssssjgiccchieefa..',
    '..acnssssqqkfjtttttttttttttttyvvtttttttttussssskfjqqssssjfa..',
    '..acjqqqsssjckttttttttttttttttuvtttttttttssssssecjsssqqqjfa..',
    '...afccccgihcettttttttttttttttuvtttttttttssssssifhigccccca...',
    '...afkkkkkkgagttttttttttttttttuvtttttttttsssssqfagkkkkkkfa...',
    '...aflmmmmliafxtttttttttttttttuvtttttttttsssssqfailmmmmjfa...',
    '...acjmmmmliafqtttttttttttttttvvtttttttttsssssncailmmmmjfa...',
    '...afjmmmmlgacnttttttttttttttyvvtttttttttsssssjcaglmmmmjfa...',
    '...afjmmmmlcafnvvvvvvvvvvvvvvvuuvvvvvvvvvsssssjfaflmmmmkfa...',
    '...acjmmmmlcafqsssssssssssssssssssssssssssssssncaflmmmmka....',
    '...afkmmmmlcaaqsssssssssssssssssssssssssssssssnaaflmmmmka....',
    '....akmmmmlcaaeeeeeeeeeeeeeehekkheeeeeeeeeeeeeiaaflmmmmka....',
    '....akmmmmlfaaciiiiiiiiiiiiigllliiiiiiiiiiiiiicaaflmmmmea....',
    '....aikggeja.aciiiiiiiiiiiiigllliiiiiiiiiiiiiicaacjecgkia....',
]
PERNAS = [
    [
        '....aijmmjifaafccccccccccccccieegcccccccccccccfaafilmmjha....',
        '...aclmmmmnga.agzzzzzzzzzzzzzcagzzzzzzzzzzzzzca.ahnmmmmlfa...',
        '...aemmmmmmka.abpAAAAAAAAAAAAbabpAAAAAAAAAAAAbaackmmmmmmea...',
        '...aemmmmmmka.abpAAAAAzAAAAAAbabpAAAAAzAAAAAAbaackmmmmmmea...',
        '...aclmmmmnga.abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba.ahnmmmmlfa...',
        '....aijmmjia..abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba.acilmmjha....',
        '.....afffca...abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..aacfcca.....',
        '......aaaa....abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba....aaaa......',
        '..............abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..............',
        '..............abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..............',
        '..............abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..............',
        '..............abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..............',
        '..............abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..............',
        '..............abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..............',
        '..............abpAAAAAzAAAAAAbabpAAAAAzAAAAAAba..............',
        '.............aabpAAAAAzAAAAAAbabpAAAAAzAAAAAAbaa.............',
        '............acfcbbbbbbbbbbbbbcacbbbbbbbbbbbbbcfca............',
        '...........agiiiiiiiiiiiiiiiigffiiiiiiiiiiiiiiihca...........',
        '..........achiiiiiiiiiiiiiiiihcciiiiiiiiiiiiiiiiga...........',
        '..........acghhhhhhhhhhhhhhhhhcchhhhhhhhhhhhhhhhga...........',
        '...........achhhhhhhhhhhhhhhhgfchhhhhhhhhhhhhhhhca...........',
        '............acccccccccccccccccaafccccccccccccccfa............',
        '.............aaaaaaaaaaaaaaaaa..aaaaaaaaaaaaaaaa.............',
        '.............................................................',
    ],
    [
        '....aijmmjifaafccccccccccccccieegccccccccccccccaafilmmjha....',
        '...aclmmmmngaafbzzzzzzzzzzzzbfafbzzzzzzzzzzzzbfaahnmmmmlfa...',
        '...aemmmmmmkaagppAAAAAAAAAAAca.apBAAAAAAAAAAAAcackmmmmmmea...',
        '...aemmmmmmkafzpAAAAAAzAAAAbfa.azpAAAAzAAAAAAAzcckmmmmmmea...',
        '...aclmmmmngcbpBAAAAAzAAAAzca...azpAAAAzAAAAAAAbfhnmmmmlfa...',
        '....aijmmjifcApAAAAAzAAAAAba....acpBAAAAzAAAAAAzffilmmjha....',
        '.....afffcacbpAAAAAAzAAAAzca.....abpAAAAzAAAAAAAbaacfcca.....',
        '......aaaaacpBAAAAAzAAAAAba.......azpAAAAzAAAAAAzcaaaaa......',
        '.........afzpAAAAAzAAAAAzca.......acpBAAAAzAAAAAAbfa.........',
        '.........abpAAAAAzAAAAAAca.........abpAAAAzAAAAAAzca.........',
        '........acpBAAAAAzAAAAAzfa.........afzpAAAAzAAAAAAbfa........',
        '........azpAAAAAzAAAAAAca...........acpBAAAAzAAAAAAca........',
        '.......abpAAAAAzAAAAAAbca...........aczpAAAAAAAAAAAzca.......',
        '.......apBAAAAAzAAAAAzca.............acApAAAAzAAAAAAga.......',
        '......aApAAAAAzAAAAAAbfa.............afbppAAAAzAAAAAzfa......',
        '.....aczAAAAAzAAAAAAzca...............afzpAAAAAzAAAAAbaaa....',
        '.....afgbbbbbbbbbbbbca.................acbbbbbbbbbbbbcffca...',
        '....aciiiiiiiiiiiiiicfa................afiiiiiiiiiiiiiiiica..',
        '....aciiiiiiiiiiiiiihca................aciiiiiiiiiiiiiiiigca.',
        '....achhhhhhhhhhhhhhhca................achhhhhhhhhhhhhhhhgfa.',
        '....achhhhhhhhhhhhhhgfa................afghhhhhhhhhhhhhhhca..',
        '.....accccccccccccccfa..................afcccccccccccccccfa..',
        '......aaaaaaaaaaaaaaa....................aaaaaaaaaaaaaaaaa...',
        '.............................................................',
    ],
    [
        '....aijmmjifaafccccccccccccccieegccccccccccccccaafilmmjha....',
        '...aclmmmmnga.afbzzzzzzzzzzzzbfbzzzzzzzzzzzzbfa.ahnmmmmlfa...',
        '...aemmmmmmka.acpAAAAAAAAAAAAzczpAAAAAAAAAAAzfaackmmmmmmea...',
        '...aemmmmmmka.acpBAAAAzAAAAAAzcApAAAAAzAAAAAzcaackmmmmmmea...',
        '...aclmmmmnga..azpAAAAzAAAAAAAcpBAAAAAzAAAAAba..ahnmmmmlfa...',
        '....aijmmjia...abpAAAAAzAAAAAzbpAAAAAzAAAAAAga..acilmmjha....',
        '.....afffca....acpAAAAAzAAAAAzzpAAAAAzAAAAAAca...aacfcca.....',
        '......aaaa.....afpBAAAAzAAAAAbzpAAAAAzAAAAAzfa.....aaaa......',
        '...............afzpAAAAzAAAAAgpBAAAAAzAAAAAzfa...............',
        '...............afzpAAAAAzAAAAcpAAAAAzAAAAAAba................',
        '................abpAAAAAzAAAzbpAAAAAzAAAAAAga................',
        '................acpBAAAAzAAAzzpAAAAAzAAAAAAca................',
        '................afApAAAAzAAAbABAAAAAzAAAAAzfa................',
        '................afzpAAAAAzAAbpAAAAAzAAAAAAzfa................',
        '................afbpAAAAAzAAbpAAAAAzAAAAAAba.................',
        '.................abpAAAAAzAzbBAAAAAzAAAAAAga.................',
        '.................acbbbbbbbbgcbbbbbbbbbbbbbcfaa...............',
        '.................ahiiiiiiiiigiiiiiiiiiiiiiiihca..............',
        '................achiiiiiiiihhiiiiiiiiiiiiiiihca..............',
        '................achhhhhhhhhgghhhhhhhhhhhhhhhhca..............',
        '................afghhhhhhhhgchhhhhhhhhhhhhhhhca..............',
        '.................afcccccccccccccccccccccccccca...............',
        '..................aaaaaaaaaaaaaaaaaaaaaaaaaaa................',
        '.............................................................',
    ],
]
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


def rects(linhas, x=0, y=0, cores=CORES, z=1):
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
            saida.append(f'<rect x="{x + i * z}" y="{y + j * z}" width="{(fim - i + 1) * z}" height="{z}" '
                         f'fill="{cores[ch]}"/>')
            i = fim + 1
    return ''.join(saida)


def r(x, y, w, h, cor, extra=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{cor}"{extra}/>'


def icone(nome):
    linhas = ICONES[nome]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 14 {len(linhas)}" '
            f'width="42" height="{len(linhas) * 3}" shape-rendering="crispEdges">'
            f'{rects(linhas)}</svg>\n')


# Cena: 480 x 144 pixels; o SVG é exibido com 2 pixels de tela por pixel.
W, H, CHAO = 480, 144, 108
CICLO = 14  # segundos
X_INICIO, X_FIM = 98, 362


def lua(cx, cy, raio, sombra):
    """Lua crescente: um disco menos outro deslocado."""
    out = []
    for y in range(-raio, raio + 1):
        for x in range(-raio, raio + 1):
            dentro = x * x + y * y <= raio * raio
            coberto = (x - sombra) ** 2 + (y + 1) ** 2 <= raio * raio
            if dentro and not coberto:
                out.append(r(cx + x, cy + y, 1, 1, '#fff4d6'))
    return ''.join(out)


def ponte():
    p = []
    # Céu em faixas, do topo da noite ao horizonte arroxeado.
    faixas = ['#0b0d2c', '#0e1033', '#121439', '#15173f', '#181a46', '#1b1d4d',
              '#1e2054', '#20235a', '#262566', '#2c2670', '#332a77', '#3a2f7d']
    altura = CHAO // len(faixas) + 1
    for n, cor in enumerate(faixas):
        p.append(r(0, n * altura, W, altura, cor))
    estrelas = [(28, 12), (74, 30), (120, 8), (166, 22), (208, 6), (252, 28), (282, 14),
                (326, 6), (352, 24), (398, 10), (438, 26), (462, 8), (184, 42), (300, 38),
                (52, 44), (418, 46), (140, 52), (240, 50)]
    for n, (x, y) in enumerate(estrelas):
        estilo = f' class="estrela" style="animation-delay:-{n * 0.37:.2f}s"'
        if n % 4 == 0:  # estrelas maiores, em cruz
            p.append(f'<g{estilo}>' + r(x, y - 1, 1, 3, '#fff4d6') + r(x - 1, y, 3, 1, '#fff4d6') + '</g>')
        else:
            p.append(r(x, y, 1, 1, '#fff4d6', estilo))
    p.append(lua(232, 20, 9, 5))

    # Cidade ao fundo, com algumas janelas acesas.
    predios = [(0, 28, 20), (30, 20, 34), (120, 24, 16), (148, 16, 28), (240, 32, 18),
               (276, 14, 36), (300, 20, 28), (322, 24, 14), (452, 28, 24)]
    for n, (x, w, h) in enumerate(predios):
        p.append(r(x, CHAO - h, w, h, '#2b2d6b'))
        for jy in range(CHAO - h + 4, CHAO - 4, 6):
            for jx in range(x + 3, x + w - 3, 5):
                if (jx * 7 + jy * 3 + n) % 5 == 0:
                    p.append(r(jx, jy, 2, 2, '#5b5a9a'))

    # Água sob a ponte, com reflexo que corre.
    p.append(r(0, CHAO, W, H - CHAO, '#20235a'))
    p.append('<g class="agua">')
    for x in range(-48, W + 48, 24):
        p.append(r(x, CHAO + 14, 10, 1, '#4a4f8f') + r(x + 2, CHAO + 15, 6, 1, '#363a7a'))
        p.append(r(x + 12, CHAO + 24, 8, 1, '#4a4f8f'))
        p.append(r(x + 6, CHAO + 31, 6, 1, '#363a7a'))
    p.append('</g>')

    # Margens: negócio à esquerda, tecnologia à direita.
    for x0, w in ((0, 116), (360, 120)):
        p.append(r(x0, CHAO, w, H - CHAO, '#3b3d5e') + r(x0, CHAO, w, 4, '#6f6d88')
                 + r(x0, CHAO + 4, w, 1, '#55536f'))
        for x in range(x0 + 4, x0 + w - 4, 14):
            p.append(r(x, CHAO + 10 + (x % 3) * 6, 6, 1, '#33354f'))

    # Ponte de madeira: tábuas, corrimão e pilares.
    p.append(r(112, CHAO, 252, 6, '#a8503f') + r(112, CHAO + 6, 252, 2, '#4a2f22'))
    for x in range(112, 364, 7):
        p.append(r(x, CHAO, 1, 6, '#8a3f30'))
    p.append(r(112, CHAO - 13, 252, 2, '#a8503f') + r(112, CHAO - 11, 252, 1, '#4a2f22'))
    for x in range(116, 364, 16):
        p.append(r(x, CHAO - 13, 2, 13, '#4a2f22') + r(x - 1, CHAO - 15, 4, 2, '#a8503f'))
    for x in (132, 236, 340):
        p.append(r(x, CHAO + 8, 4, H - CHAO - 8, '#4a2f22') + r(x + 3, CHAO + 8, 1, H - CHAO - 8, '#3a2418'))

    # Negócio: a pizzaria, com toldo listrado, placa e janelas acesas.
    bx, by = 12, CHAO - 60
    p.append(r(bx, by + 12, 80, 48, '#fff4d6'))
    for y in range(by + 20, CHAO, 6):  # tijolos discretos
        for x in range(bx + (y // 6 % 2) * 6, bx + 80, 12):
            p.append(r(x, y, min(7, bx + 80 - x), 1, '#f1e2bd'))
    p.append(r(bx + 22, by - 2, 36, 12, '#1b1b3a') + r(bx + 23, by - 1, 34, 10, '#e8412c'))
    p.append(rects(ICONES['pizza'], bx + 33, by - 2))
    for n in range(13):  # 13 listras de 6px: vermelhas nas duas pontas
        cor = '#e8412c' if n % 2 == 0 else '#fff4d6'
        p.append(r(bx + 1 + n * 6, by + 12, 6, 8, cor) + r(bx + 2 + n * 6, by + 20, 4, 2, cor))
    p.append(r(bx + 1, by + 11, 78, 1, '#1b1b3a'))
    for wx in (bx + 7, bx + 55):
        p.append(r(wx, by + 27, 18, 14, '#1b1b3a') + r(wx + 2, by + 29, 14, 10, '#ffc531')
                 + r(wx + 8, by + 29, 2, 10, '#1b1b3a') + r(wx + 2, by + 33, 14, 1, '#1b1b3a')
                 + r(wx + 3, by + 30, 3, 2, '#fff4d6'))
    p.append(r(bx + 31, by + 30, 18, 30, '#1b1b3a') + r(bx + 33, by + 32, 14, 28, '#a8503f')
             + r(bx + 35, by + 34, 10, 10, '#8a3f30') + r(bx + 42, by + 46, 2, 2, '#ffc531'))
    p.append(f'<g class="pedido">{rects(BALAO, bx + 44, by - 26, z=2)}</g>')

    # Tecnologia: rack de servidores com luzes piscando.
    sx, sy = 392, CHAO - 66
    p.append(r(sx, sy, 60, 66, '#1b1b3a') + r(sx + 2, sy + 2, 56, 1, '#2f3366'))
    for n in range(4):
        y = sy + 5 + n * 15
        p.append(r(sx + 4, y, 52, 12, '#4a4f8f') + r(sx + 4, y, 52, 1, '#6a6fb0')
                 + r(sx + 8, y + 4, 22, 4, '#bcc6df'))
        for vx in range(sx + 9, sx + 29, 3):
            p.append(r(vx, y + 5, 1, 2, '#8a93b8'))
        for m, cor in enumerate(['#46b978', '#ffc531', '#46b978']):
            p.append(r(sx + 36 + m * 6, y + 4, 4, 4, cor,
                       f' class="led" style="animation-delay:-{(n * 3 + m) * 0.29:.2f}s"'))
    p.append(r(sx + 6, CHAO - 1, 8, 1, '#0b0d2c') + r(sx + 46, CHAO - 1, 8, 1, '#0b0d2c'))
    p.append(f'<g class="pronto">{rects(FAISCA, sx + 16, sy - 24, z=2)}</g>')

    # Personagem: anda até o servidor com o pedido e volta com a pizza.
    z = 0.5  # cada pixel do personagem vale meio pixel da cena (um pixel de tela)
    alto = len(CORPO) * z
    largura = len(CORPO[0]) * z
    def pernas(n):
        return rects(PERNAS[n], 0, alto, PELE, z)
    passos = (f'<g class="passo-a">{pernas(1)}</g><g class="passo-b">{pernas(0)}</g>'
              f'<g class="passo-c">{pernas(2)}</g>')
    total = alto + len(PERNAS[0]) * z
    meio = largura / 2 - 7
    p.append(f'<g transform="translate({X_INICIO} {CHAO - total})"><g class="caminho"><g class="vira">'
             f'<rect x="{meio - 2}" y="{total - 1}" width="18" height="2" fill="#0b0d2c" opacity=".45"/>'
             f'{rects(CORPO, 0, 0, PELE, z)}'
             f'<g class="parado">{pernas(0)}</g><g class="andando">{passos}</g>'
             f'<g class="leva-pedido">{rects(ICONES["prancheta"], meio, -14)}</g>'
             f'<g class="leva-pizza">{rects(ICONES["pizza"], meio, -14)}</g>'
             f'</g></g></g>')

    d = X_FIM - X_INICIO
    estilo = f'''
.estrela {{ animation: brilho 3.1s steps(1, end) infinite; }}
@keyframes brilho {{ 0%, 70% {{ opacity: 1; }} 71%, 85% {{ opacity: .25; }} 86% {{ opacity: 1; }} }}
.led {{ animation: pisca 1.7s steps(1, end) infinite; }}
@keyframes pisca {{ 0%, 60% {{ opacity: 1; }} 61% {{ opacity: .2; }} }}
.agua {{ animation: corre 4s linear infinite; }}
@keyframes corre {{ from {{ transform: translateX(0); }} to {{ transform: translateX(24px); }} }}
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
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W * 2}" height="{H * 2}" '
            f'shape-rendering="crispEdges" role="img" aria-label="Vinicius atravessa uma ponte levando um pedido '
            f'da pizzaria até o servidor e volta com a pizza pronta">'
            f'<style>{estilo}</style>{"".join(p)}</svg>\n')


if __name__ == '__main__':
    (PASTA / 'ponte.svg').write_text(ponte())
    for nome in ICONES:
        (PASTA / f'{nome}.svg').write_text(icone(nome))
    print('ok:', sorted(f.name for f in PASTA.glob('*.svg')))
