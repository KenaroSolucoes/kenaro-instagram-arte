#!/usr/bin/env python3
"""Arte 1080x1350 (4:5) da Kenaro com Pillow.
Uso: python3 -I gerar_arte.py posts.json pasta_saida pasta_fontes [pasta_fundos]
Com pasta_fundos, o campo "fundo" do post (ex.: "fundo-01.jpeg") vira a imagem de fundo.
posts.json: date, pilar, lines (<span> = verde-agua, max 2), blocks (3 a 4), caption.
Gera AAAA-MM-DD.jpg e AAAA-MM-DD-story.jpg (1080x1920)."""
import json, os, re, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1350
TEAL = (32, 196, 158); WHITE = (255, 255, 255); BODY = (206, 214, 218); MUTED = (128, 140, 148)  # TEAL = verde do ponto do logo
G0, G1 = (24, 28, 32), (40, 46, 52)

def segs(line):
    for part in re.split(r'(<span>.*?</span>)', line):
        if part: yield (part[6:-7], TEAL) if part.startswith('<span>') else (part, WHITE)

def wrap(text, font, maxw):
    out, cur = [], ''
    for w in text.split(' '):
        t = (cur + ' ' + w).strip()
        if font.getlength(t) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w
    return out + ([cur] if cur else [])

FUNDOS = None

def com_fundo(path):
    im = Image.open(path).convert('RGB')
    s = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    l, t = (im.width - W) // 2, (im.height - H) // 2
    im = im.crop((l, t, l + W, t + H))
    # escurece em grafite: forte no topo (titulo) e no rodape, mais leve no meio-baixo
    ov = Image.new('L', (W, H)); d = ImageDraw.Draw(ov)
    pts = [(0, .90), (.55, .85), (.66, .40), (.80, .45), (.85, .85), (1, .92)]
    for y in range(H):
        r = y / (H - 1)
        for (x0, a0), (x1, a1) in zip(pts, pts[1:]):
            if x0 <= r <= x1: a = a0 + (a1 - a0) * (r - x0) / (x1 - x0); break
        d.line([(0, y), (W, y)], fill=round(255 * a))
    return Image.composite(Image.new('RGB', (W, H), G0), im, ov)

def render(p, fontes, out):
    F = lambda n, s: ImageFont.truetype(os.path.join(fontes, n), s)
    if p.get('fundo') and FUNDOS:
        img = com_fundo(os.path.join(FUNDOS, p['fundo'])); dr = ImageDraw.Draw(img)
    else:
        img = Image.new('RGB', (W, H)); dr = ImageDraw.Draw(img)
        for y in range(H):
            t = y / (H - 1); dr.line([(0, y), (W, y)], fill=tuple(round(G0[i] + (G1[i] - G0[i]) * t) for i in range(3)))
        # detalhe: grade de pontos discreta no canto direito
        for gx in range(760, 1040, 36):
            for gy in range(300, 1100, 36):
                dr.ellipse([gx, gy, gx + 3, gy + 3], fill=(52, 60, 66))
    # logo "kenaro." (arquivo oficial em ../logo; sem ele, texto)
    lp = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'logo', 'logo-branco-transparente.png')
    if os.path.exists(lp):
        lg = Image.open(lp).convert('RGBA'); h = 54
        lg = lg.resize((round(lg.width * h / lg.height), h), Image.LANCZOS)
        img.paste(lg, (90, 160 - h), lg)
    else:
        fl = F('Ubuntu-Bold.ttf', 62)
        dr.text((90, 160), 'kenaro', font=fl, fill=WHITE, anchor='ls')
        dr.text((90 + fl.getlength('kenaro'), 160), '.', font=fl, fill=TEAL, anchor='ls')
    # pilar
    fp = F('Roboto-Bold.ttf', 24)
    dr.text((W - 90, 160), p['pilar'].upper(), font=fp, fill=TEAL, anchor='rs')
    # titulo
    ft = F('Ubuntu-Bold.ttf', 76); y = 360; maxw = 0
    for line in p['lines']:
        x = 90
        for txt, col in segs(line):
            dr.text((x, y), txt, font=ft, fill=col, anchor='ls'); x += ft.getlength(txt)
        maxw = max(maxw, x - 90); y += 86
    # topicos
    fb = F('Roboto-Regular.ttf', 34); y += 40; lh = 48
    for b in p['blocks']:
        ls = wrap(b, fb, 860)
        dr.ellipse([90, y - 22, 104, y - 8], fill=TEAL)
        for j, l in enumerate(ls):
            dr.text((130, y + j * lh), l, font=fb, fill=BODY, anchor='ls')
        y += len(ls) * lh + 30
    fim_texto = y
    # rodape
    dr.rectangle([90, 1150, 154, 1155], fill=TEAL)
    ff = F('Roboto-Bold.ttf', 30)
    dr.text((90, 1210), 'SITES E SISTEMAS SOB MEDIDA.', font=ff, fill=WHITE, anchor='ls')
    dr.text((90, 1255), 'kenaro.com.br', font=F('Roboto-Regular.ttf', 24), fill=MUTED, anchor='ls')
    prob = []
    if len(p['lines']) > 2: prob.append('titulo com mais de 2 linhas')
    if maxw > 900: prob.append('titulo largo: %d px' % maxw)
    if fim_texto > 1110: prob.append('texto encosta no rodape')
    feed = os.path.join(out, p['date'] + '.jpg'); img.save(feed, quality=92)
    # story 9:16: arte inteira no meio, fundo = arte desfocada e escurecida
    bg = img.resize((1920 * W // H, 1920)).filter(ImageFilter.GaussianBlur(40))
    l = (bg.width - 1080) // 2; bg = bg.crop((l, 0, l + 1080, 1920))
    bg = Image.blend(bg, Image.new('RGB', bg.size, (0, 0, 0)), 0.45)
    bg.paste(img, (0, (1920 - H) // 2)); bg.save(os.path.join(out, p['date'] + '-story.jpg'), quality=90)
    return prob

if __name__ == '__main__':
    pj, out, fontes = sys.argv[1:4]; FUNDOS = sys.argv[4] if len(sys.argv) > 4 else None
    os.makedirs(out, exist_ok=True); probs = []
    for p in json.load(open(pj, encoding='utf-8')):
        probs += [(p['date'], x) for x in render(p, fontes, out)]
    print('PROBLEMAS:', probs or 'nenhum')
