"""Gera o site da biblioteca (index.html) a partir de biblioteca-prompts-provador.md.

Uso: python gerar_site.py
Rode de novo sempre que a biblioteca .md mudar. Os vídeos de exemplo ficam em videos/.
"""
import html
import json
import pathlib
import re

import markdown

AQUI = pathlib.Path(__file__).resolve().parent
MD = AQUI.parent / "biblioteca-prompts-provador.md"
SAIDA = AQUI / "index.html"

# Produto de exemplo -> (nome, prompt, foco do vídeo)
PRODUTOS = {
    1: ("Macaquinho", "B8", "Peça única inteira, do decote à barra, com giro de lado."),
    2: ("Jaqueta com zíper", "B1", "Zíper, gola e mangas, com aproximação no tronco."),
    3: ("Regata cropped", "B1", "Cava e caimento, com a mão no cós da calça."),
    4: ("Camiseta cropped", "B1", "Manga curta e barra acima do umbigo."),
    5: ("Legging lisa", "B4", "Cós alto e tecido, com close na cintura e no quadril."),
    6: ("Short de academia", "B5", "Cós, comprimento e caimento, com close e giro."),
    7: ("Legging canelada", "B10", "Textura canelada e cós."),
    8: ("Calça pantalona", "B3", "Cós, pregas e caimento até os pés."),
    9: ("Legging flare", "B10", "Abertura na barra e cós alto."),
    10: ("Blusa de poá", "B1", "Decote ombro a ombro e estampa de poá."),
    11: ("Cinta modeladora", "B9", "Colchetes, altura na cintura e fechamento."),
    12: ("Legging com bolso", "B10", "Bolso lateral e cós alto."),
    13: ("Bermuda jeans", "B10", "Lavagem, puídos e comprimento no joelho."),
    14: ("Saia envelope", "B7", "Fenda e transpasse, com a regata por cima."),
    15: ("Blusa de alcinha", "B2", "Alças finas, decote e barra, sem manga."),
}
# UGC de produto (mão segurando): videos/ugc-01..11. No site, o número é 100 + posição.
FOCO_UGC = "Mão segurando o produto: gira, mostra de perto e volta ao rótulo."
for i, nome in enumerate([
    "Gel de limpeza Principia", "Creme hidratante Principia", "Protetor solar Principia",
    "Sérum vitamina C Principia", "Creme Pele de Porcelana", "Bastão Adeus Olheiras",
    "Creme gel Chuva de Ozônio", "Creme para olhos Olhos de Gueixa",
    "Creme Pele de Porcelana (tampa)", "Sérum Pele de Porcelana", "Gelatina facial de colágeno"], 1):
    PRODUTOS[100 + i] = (nome, "C1", FOCO_UGC)

# Reserva curta de cada prompt longo, e de onde ela herda os exemplos.
RESERVA = {"B1": "B12", "B2": "B11", "B3": "B10", "B4": "B10", "B5": "B10"}
HERDA = {"B12": "B1", "B11": "B2"}
# Imagens base cujo resultado aparece num vídeo de produto.
EXTRA = {"A5": [13], "A6": [1]}

CATEGORIAS = [
    ("cima", "Vídeo: peças de cima", "Blusa, top, regata, jaqueta"),
    ("baixo", "Vídeo: peças de baixo", "Calça, legging, short, saia"),
    ("unica", "Vídeo: conjuntos e peças únicas", "Conjunto, macaquinho, cinta"),
    ("base", "Imagem base", "Vestir a modelo e trocar a cor antes do vídeo"),
    ("produto", "Vídeo de produto", "Sem modelo: POV e flat lay"),
]


def categoria(pid):
    if pid.startswith("A"):
        return "base"
    if pid.startswith("C"):
        return "produto"
    if pid in ("B1", "B2", "B11", "B12"):
        return "cima"
    if pid in ("B3", "B4", "B5", "B10"):
        return "baixo"
    return "unica"


STATUS = {"✅": "ok", "🟡": "mid", "⚪": "new"}
STATUS_TXT = {"ok": "Validado", "mid": "Com ressalvas", "new": "Sem teste"}


def listas(md_text):
    """Linha em branco antes de listas coladas num parágrafo."""
    out, dentro, ant = [], False, ""
    item = re.compile(r"^(\s*)([-*]|\d+\.)\s")
    for ln in md_text.split("\n"):
        if ln.startswith("```"):
            dentro = not dentro
        elif (not dentro and item.match(ln) and ant.strip() and not item.match(ant)
              and not ant.lstrip().startswith(("|", ">"))):
            out.append("")
        out.append(ln)
        ant = ln
    return "\n".join(out)


def render(md_text):
    h = markdown.markdown(listas(md_text), extensions=["tables", "fenced_code", "sane_lists"])
    h = h.replace("⚠️", "").replace("⚠", "")
    for k, v in STATUS.items():
        h = h.replace(k, f'<span class="st {v}">{STATUS_TXT[v]}</span>')
    h = h.replace("<table>", '<div class="scroll"><table>').replace("</table>", "</table></div>")
    return h


def sem_status(t):
    for k in STATUS:
        t = t.replace(k, "")
    return t.strip()


def status_de(t):
    for k, v in STATUS.items():
        if k in t:
            return v
    return "new"


def secoes(src):
    linhas = src.split("\n")
    out, atual = {}, None
    for ln in linhas[1:]:
        m = re.match(r"^## (\d+)\.\s*(.*)", ln)
        if m:
            atual = int(m.group(1))
            out[atual] = {"titulo": m.group(2).strip(), "linhas": []}
        elif atual is not None:
            out[atual]["linhas"].append(ln)
    return out


def itens(linhas):
    """Divide uma seção em (cabeçalho ###, linhas) e devolve também o texto de abertura."""
    abertura, lista, cab, buf = [], [], None, []
    for ln in linhas:
        m = re.match(r"^### (.*)", ln)
        if m:
            if cab is None:
                abertura = buf
            else:
                lista.append((cab, buf))
            cab, buf = m.group(1).strip(), []
        else:
            buf.append(ln)
    if cab is None:
        abertura = buf
    else:
        lista.append((cab, buf))
    return "\n".join(abertura).strip().strip("-").strip(), lista


def separa(linhas):
    """Tira os blocos de código do texto e dá um nome a cada um."""
    blocos, texto, dentro, cod, rotulo = [], [], False, [], None
    sub = None
    for ln in linhas:
        if ln.startswith("```"):
            if dentro:
                blocos.append({"label": rotulo or "Prompt", "code": "\n".join(cod).strip("\n")})
                dentro, cod = False, []
            else:
                dentro = True
                ant = next((x.strip() for x in reversed(texto) if x.strip()), "")
                rotulo = None
                if ant.startswith("####"):
                    rotulo = sem_status(ant.lstrip("# "))
                    rotulo = re.sub(r"^B\d+(\.\d+)?\.\s*", "", rotulo)
                elif ant.startswith("**") and ant.endswith("**") and ant.count("**") == 2:
                    rotulo = ant.strip("*").strip()
                elif re.match(r"\*\*(.+?)\*\*\s*\S", ant):
                    cand = re.match(r"\*\*(.+?)\*\*", ant).group(1).strip().rstrip(".:")
                    if not re.match(r"(Serve para|Ferramenta|Entradas|Status|Ressalvas|Qual usar)", cand):
                        rotulo = cand
                    ant = None  # a linha tem instruções: fica no texto
                elif ant.endswith(":") and len(ant) < 90:
                    rotulo = ant.rstrip(":").strip("* ")
                elif sub:
                    rotulo = sub
                if rotulo and rotulo.startswith(("**", "#")):
                    rotulo = None
                if rotulo and ant:
                    rotulo = re.sub(r"\*\*|`", "", rotulo).strip()
                    # Remove a linha usada como rótulo do texto.
                    for i in range(len(texto) - 1, -1, -1):
                        if texto[i].strip():
                            if texto[i].strip() == ant and not ant.startswith("####"):
                                texto.pop(i)
                            break
            continue
        if dentro:
            cod.append(ln)
        else:
            m = re.match(r"^#### (.*)", ln)
            if m:
                sub = re.sub(r"^B\d+(\.\d+)?\.\s*", "", sem_status(m.group(1)))
            texto.append(ln)
    t = "\n".join(texto).strip().strip("-").strip()
    t = re.sub(r"\n#### ", "\n### ", "\n" + t).strip()
    return t, blocos


def campo(texto, nome):
    m = re.search(r"\*\*" + nome + r":\*\*\s*(.+)", texto)
    return re.sub(r"\*\*|`", "", m.group(1)).strip() if m else ""


def main():
    src = MD.read_text(encoding="utf-8").replace("\r\n", "\n")
    sec = secoes(src)

    # Índice da seção 2: ferramenta e "serve para" de cada prompt.
    indice = {}
    for ln in sec[2]["linhas"]:
        cel = [c.strip() for c in ln.strip().strip("|").split("|")]
        if len(cel) == 5 and re.match(r"^[ABC]\d+$", cel[0]):
            indice[cel[0]] = {"serve": cel[2], "tool": re.sub(r"\*\*", "", cel[3]), "st": cel[4]}

    exemplos = {}
    for n, (_, pid, _) in PRODUTOS.items():
        exemplos.setdefault(pid, []).append(n)

    prompts = []
    for num in (4, 5, 6):
        _, lista = itens(sec[num]["linhas"])
        for cab, linhas in lista:
            m = re.match(r"(A\d+|B\d+|C\d+)\.\s*(.*)", cab)
            if not m:
                continue
            pid, nome = m.group(1), sem_status(m.group(2))
            nome = re.sub(r"^(Vídeo|Imagem base|Recolor|Troca só de cor|Ajuste pequeno):\s*", "", nome)
            nome = nome[0].upper() + nome[1:]
            texto, blocos = separa(linhas)
            if not blocos:
                continue
            idx = indice.get(pid, {})
            vids = exemplos.get(pid) or exemplos.get(HERDA.get(pid, ""), []) or EXTRA.get(pid, [])
            if sum(b["label"] == "Prompt" for b in blocos) > 1:
                k = 0
                for b in blocos:
                    if b["label"] == "Prompt":
                        k += 1
                        b["label"] = f"Prompt {k}"
            prompts.append({
                "id": pid, "nome": nome, "status": status_de(cab if any(k in cab for k in STATUS) else idx.get("st", "")), "cat": categoria(pid),
                "serve": idx.get("serve") or campo(texto, "Serve para"),
                "tool": idx.get("tool") or campo(texto, "Ferramenta") or "—",
                "html": render(texto), "blocos": blocos, "videos": vids,
                "herda": HERDA.get(pid), "reserva": RESERVA.get(pid),
                "longo": len(blocos[0]["code"]) > 2000,
            })

    # Guia: fluxo, lições, blocos.
    lic_ab, lic = itens(sec[3]["linhas"])
    licoes = [{"t": re.sub(r"^\d+(\.\d+)*\.\s*", "", c), "html": render("\n".join(l).strip().strip("-"))}
              for c, l in lic]
    blo_ab, blo = itens(sec[7]["linhas"])
    blocos = []
    for c, l in blo:
        t, b = separa(l)
        nome, _, desc = c.partition(": ")
        blocos.append({"nome": nome.strip(), "desc": desc.strip(), "html": render(t),
                       "code": b[0]["code"] if b else ""})

    dados = {
        "prompts": prompts, "produtos": {n: {"nome": v[0], "pid": v[1], "foco": v[2]} for n, v in PRODUTOS.items()},
        "cats": [{"id": a, "nome": b, "desc": c} for a, b, c in CATEGORIAS], "licoes": licoes, "blocos": blocos,
    }
    js = json.dumps(dados, ensure_ascii=False).replace("</", "<\\/")

    fluxo = render("\n".join(sec[1]["linhas"]).strip().strip("-"))
    diag = render("\n".join(sec[8]["linhas"]).strip().strip("-")).replace('<div class="scroll"><table>',
                                                                       '<div class="scroll"><table class="stack">')
    ordem = ""
    m = re.search(r"\*\*Ordem de uso\*\*\n(.*?)\n\n", "\n".join(sec[5]["linhas"]), re.S)
    if m:
        ordem = render(m.group(1))

    pagina = (TEMPLATE.replace("%%DADOS%%", js).replace("%%FLUXO%%", fluxo).replace("%%DIAG%%", diag)
              .replace("%%LICAB%%", render(lic_ab))
              .replace("%%BLOAB%%", render(blo_ab)).replace("%%ORDEM%%", ordem)
              .replace("%%TOTAL%%", str(len(prompts))))
    SAIDA.write_text(pagina, encoding="utf-8")
    print("ok", SAIDA, len(pagina), "bytes,", len(prompts), "prompts")


TEMPLATE = r"""<!DOCTYPE html>
<html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Biblioteca de provadores</title>
<meta name="claude:search" content="App de biblioteca de prompts para vídeos de provador e imagens base de roupas com IA. Catálogo em cards com vídeo de exemplo, filtros por categoria, status e ferramenta, e uma tela de detalhe com botão de copiar e contagem de caracteres. Tem guia de boas práticas e diagnóstico de erros.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f6f6f4,#0e1013);--panel:light-dark(#ffffff,#16191d);--soft:light-dark(#f1f0ed,#1c2025);--line:light-dark(#e6e3de,#272b31);--ink:light-dark(#15171a,#ecebe8);--mute:light-dark(#62666d,#9fa4ab);--acc:light-dark(#c2410c,#fb8a4c);--acc2:light-dark(#fff0e6,#2b1b12);--code:light-dark(#fafaf8,#0b0d10);--ok:light-dark(#0f7a4a,#5fd39a);--okb:light-dark(#e5f5ec,#11271d);--mid:light-dark(#8a5a00,#f0c25a);--midb:light-dark(#fcf2da,#2a2210);--new:light-dark(#4b5058,#b6bac1);--newb:light-dark(#eceef0,#23272d);--sh:0 1px 2px rgba(0,0,0,.05),0 8px 24px -12px rgba(0,0,0,.12)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 Manrope,system-ui,sans-serif;overflow-x:clip}
a{color:var(--acc)}img,video{max-width:100%}
pre,.scroll{overflow-x:auto}code{overflow-wrap:anywhere;font-size:.92em}
button{font:inherit;cursor:pointer;color:inherit}
*:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.shell{display:grid;grid-template-columns:232px minmax(0,1fr);min-height:100%}
aside.nav{position:sticky;top:0;height:100vh;padding:18px 14px;border-right:1px solid var(--line);background:var(--panel);display:flex;flex-direction:column;gap:4px}
.brand{display:flex;gap:10px;align-items:center;font-weight:800;padding:4px 8px 18px;font-size:15px;line-height:1.2}
.brand i{flex:none;width:30px;height:30px;border-radius:9px;background:var(--acc);display:grid;place-items:center}
.brand i::after{content:"";width:10px;height:16px;border:2px solid #fff;border-radius:3px}
.nav a{display:flex;align-items:center;gap:10px;padding:10px 12px;border-radius:10px;color:var(--ink);text-decoration:none;font-weight:600;min-height:44px}
.nav a:hover{background:var(--soft)}
.nav a.on{background:var(--acc2);color:var(--acc)}
.nav a b{margin-left:auto;font-size:12px;color:var(--mute);font-weight:700}
.nav svg{width:18px;height:18px;flex:none}
.nav .foot{margin-top:auto;font-size:12.5px;color:var(--mute);padding:10px 8px;line-height:1.45}
main{padding:28px clamp(16px,3vw,40px) 80px;max-width:1320px;width:100%}
.view{display:none}.view.on{display:block}
.head{display:flex;flex-wrap:wrap;gap:16px;align-items:flex-end;justify-content:space-between;margin-bottom:20px}
h1{font-size:clamp(28px,3.2vw,40px);line-height:1.08;margin:0;letter-spacing:-.02em}
.sub{color:var(--mute);margin:6px 0 0;max-width:62ch}
.searchbox{position:relative;flex:1 1 300px;max-width:440px}
.searchbox input{width:100%;font:inherit;font-size:16px;padding:11px 14px 11px 40px;border-radius:12px;border:1px solid var(--line);background:var(--panel);color:var(--ink);box-shadow:var(--sh)}
.searchbox svg{position:absolute;left:13px;top:50%;width:17px;height:17px;transform:translateY(-50%);color:var(--mute)}
.steps{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;margin:0 0 22px}
.step{background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:14px 16px;display:flex;gap:12px;align-items:flex-start}
.step span{flex:none;width:28px;height:28px;border-radius:8px;background:var(--acc2);color:var(--acc);display:grid;place-items:center;font-weight:800;font-size:14px}
.step b{display:block;font-size:14.5px}.step p{margin:2px 0 0;color:var(--mute);font-size:13.5px;line-height:1.4}
.filters{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-bottom:10px}
.chip{border:1px solid var(--line);background:var(--panel);border-radius:999px;padding:7px 14px;min-height:38px;font-weight:600;font-size:14px;color:var(--ink)}
.chip:hover{border-color:var(--mute)}
.chip.on{background:var(--ink);color:var(--bg);border-color:var(--ink)}
.chip i{font-style:normal;opacity:.6;margin-left:4px;font-size:12.5px}
.sel{display:flex;gap:8px;flex-wrap:wrap;margin-left:auto}
select{font:inherit;font-size:14px;padding:8px 12px;border-radius:10px;border:1px solid var(--line);background:var(--panel);color:var(--ink);min-height:38px}
.count{color:var(--mute);font-size:13.5px;margin:6px 0 14px}
.grp{margin-bottom:30px}
.grp h2{font-size:18px;margin:0 0 2px}.grp>p{margin:0 0 12px;color:var(--mute);font-size:13.5px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(232px,1fr));gap:14px}
.card{all:unset;box-sizing:border-box;cursor:pointer;display:flex;flex-direction:column;background:var(--panel);border:1px solid var(--line);border-radius:16px;overflow:hidden;box-shadow:var(--sh);transition:transform .15s,border-color .15s}
.card:hover{transform:translateY(-2px);border-color:var(--mute)}
.card:focus-visible{outline:2px solid var(--acc);outline-offset:2px}
.thumb{position:relative;aspect-ratio:4/3;background:var(--soft);overflow:hidden}
.thumb img,.thumb video{width:100%;height:100%;object-fit:cover;object-position:50% 22%;display:block}
.thumb.noimg{aspect-ratio:auto;height:92px}
.thumb .ph{position:absolute;inset:0;display:grid;place-items:center;background:linear-gradient(135deg,var(--acc2),var(--soft))}
.thumb .ph b{font-size:44px;font-weight:800;color:var(--acc);letter-spacing:-.03em}
.thumb .more{position:absolute;right:8px;bottom:8px;background:rgba(0,0,0,.6);color:#fff;font-size:12px;font-weight:700;padding:3px 8px;border-radius:999px}
.thumb .play{position:absolute;left:8px;bottom:8px;width:26px;height:26px;border-radius:50%;background:rgba(0,0,0,.55);display:grid;place-items:center}
.thumb .play::after{content:"";border-left:8px solid #fff;border-top:5px solid transparent;border-bottom:5px solid transparent;margin-left:2px}
.cb{padding:12px 14px 14px;display:flex;flex-direction:column;gap:6px;flex:1}
.row{display:flex;gap:6px;align-items:center;flex-wrap:wrap}
.id{font-weight:800;font-size:12.5px;padding:2px 8px;border-radius:7px;background:var(--acc2);color:var(--acc)}
.st{font-size:12px;font-weight:700;padding:2px 9px;border-radius:999px;white-space:nowrap}
.st.ok{background:var(--okb);color:var(--ok)}.st.mid{background:var(--midb);color:var(--mid)}.st.new{background:var(--newb);color:var(--new)}
.card h3{margin:0;font-size:15.5px;line-height:1.3}
.card .serve{margin:0;color:var(--mute);font-size:13.5px;line-height:1.4;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.meta{margin-top:auto;padding-top:6px;display:flex;justify-content:space-between;gap:8px;font-size:12.5px;color:var(--mute)}
.meta .long{color:var(--mid);font-weight:700}
.empty{padding:50px 0;text-align:center;color:var(--mute)}
/* detalhe */
.ov{position:fixed;inset:0;background:rgba(10,12,15,.45);z-index:20;display:none}
.ov.on{display:block}
.drawer{position:fixed;top:0;right:0;bottom:0;width:min(1080px,100%);background:var(--bg);z-index:21;display:none;flex-direction:column;box-shadow:-20px 0 60px -20px rgba(0,0,0,.35)}
.drawer.on{display:flex}
.dh{display:flex;gap:12px;align-items:center;padding:14px 20px;border-bottom:1px solid var(--line);background:var(--panel)}
.dh h2{margin:0;font-size:19px;line-height:1.25;flex:1}
.ib{min-width:44px;min-height:44px;border-radius:10px;border:1px solid var(--line);background:var(--panel);display:grid;place-items:center;font-size:18px}
.db{flex:1;overflow:auto;display:grid;grid-template-columns:280px minmax(0,1fr);gap:24px;padding:20px}
.media{display:flex;flex-direction:column;gap:14px}
.media.many{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));align-content:start;gap:8px}.media.many .noex{grid-column:1/-1}.media.many figcaption{padding:6px 8px;font-size:12px}.media.many figcaption span{display:none}
.vid{margin:0;background:var(--panel);border:1px solid var(--line);border-radius:14px;overflow:hidden}
.vid video{width:100%;aspect-ratio:9/16;object-fit:cover;display:block;background:#000}
.vid figcaption{padding:10px 12px;font-size:13px;line-height:1.4}
.vid figcaption span{display:block;color:var(--mute)}
.noex{border:1px dashed var(--line);border-radius:14px;padding:18px;color:var(--mute);font-size:13.5px;text-align:center}
.facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:10px;margin-bottom:16px}
.fact{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:10px 12px}
.fact small{display:block;color:var(--mute);font-size:12px;font-weight:600}
.fact b{font-size:14px}
.alert{display:flex;gap:10px;align-items:center;flex-wrap:wrap;background:var(--midb);border-radius:12px;padding:10px 14px;margin-bottom:14px;font-size:14px}
.alert button{margin-left:auto;border:0;background:var(--ink);color:var(--bg);border-radius:9px;padding:8px 12px;font-weight:700;min-height:38px}
.tabs{display:flex;gap:4px;border-bottom:1px solid var(--line);margin-bottom:14px;overflow-x:auto}
.tab{border:0;background:none;padding:10px 14px;font-weight:700;color:var(--mute);border-bottom:2px solid transparent;margin-bottom:-1px;white-space:nowrap;min-height:44px}
.tab.on{color:var(--ink);border-color:var(--acc)}
.pane{display:none}.pane.on{display:block}
.code{border:1px solid var(--line);border-radius:14px;background:var(--code);overflow:hidden;margin-bottom:14px}
.cbar{display:flex;align-items:center;gap:10px;padding:8px 8px 8px 14px;border-bottom:1px solid var(--line);background:var(--panel)}
.cbar b{font-size:14px;flex:1}.cbar small{color:var(--mute);font-size:12.5px;white-space:nowrap}.cbar small.warn{color:var(--mid);font-weight:700}
.copy{min-height:38px;padding:0 16px;border-radius:9px;border:0;background:var(--acc);color:#fff;font-weight:700}
.copy.done{background:var(--ok)}
.code pre{margin:0;padding:14px 16px;max-height:52vh;font-size:13px;line-height:1.55;white-space:pre-wrap}
.doc{max-width:78ch}
.doc h3{font-size:16px;margin:18px 0 6px}
.doc p,.doc li{font-size:14.5px}
table{border-collapse:collapse;width:100%;font-size:14px;margin:10px 0;background:var(--panel)}
th,td{border-bottom:1px solid var(--line);padding:9px 12px;text-align:left;vertical-align:top}
th{color:var(--mute);font-weight:700;background:var(--soft)}
blockquote{margin:10px 0;padding:10px 14px;border-radius:10px;background:var(--midb)}blockquote p{margin:0}
/* guia */
.gsec{background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:6px 22px 16px;margin-bottom:16px}
.gsec h2{font-size:19px;margin:16px 0 4px}
details{border-top:1px solid var(--line)}
summary{cursor:pointer;padding:13px 0;font-weight:700;list-style:none;display:flex;gap:10px;align-items:center;min-height:44px}
summary::-webkit-details-marker{display:none}
summary::before{content:"+";flex:none;width:22px;height:22px;border-radius:6px;background:var(--soft);display:grid;place-items:center;font-weight:800;color:var(--acc)}
details[open] summary::before{content:"−"}
details>div{padding:0 0 12px 32px}
.blk{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:12px;margin:10px 0}
.blk .code{margin:0}
.blk p{margin:0;padding:8px 14px 0;font-size:13.5px;color:var(--mute)}
.mtabs{display:none}
@media(max-width:1000px){.db{grid-template-columns:minmax(0,1fr)}.media,.media.many{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr))}.steps{grid-template-columns:minmax(0,1fr)}}
@media(max-width:820px){.shell{grid-template-columns:minmax(0,1fr)}aside.nav{position:sticky;top:0;z-index:10;height:auto;flex-direction:row;align-items:center;padding:8px 12px;border-right:0;border-bottom:1px solid var(--line);overflow-x:auto}.brand{padding:0 8px 0 0}.brand span,.nav .foot,.nav a b{display:none}.nav a{padding:8px 12px}main{padding-top:20px}.sel{margin-left:0}}
@media(max-width:600px){table{font-size:13px}.stack thead{display:none}.stack tr{display:grid;padding-block:10px;border-bottom:1px solid var(--line)}.stack td{display:flow-root;border:0;padding:3px 0;padding-inline-start:8em;text-align:start}.stack td::before{content:attr(data-l);float:inline-start;width:7.5em;margin-inline-start:-8em;white-space:normal;color:var(--mute);font-weight:700}.stack td:empty{display:none}.dh{padding:10px 12px}.db{padding:14px}}
@media(prefers-reduced-motion:reduce){.card{transition:none}.card:hover{transform:none}}
</style>
<script>new MutationObserver(()=>{for(const c of document.querySelectorAll('.stack td:not([data-l])')){let i=0,p=c;while(p=p.previousElementSibling)i+=p.colSpan;c.dataset.l=c.closest('table').rows[0].cells[i]?.textContent||''}}).observe(document,{childList:true,subtree:true})</script>
</head><body>
<div class="shell">
<aside class="nav" aria-label="Navegação">
<div class="brand"><i></i><span>Biblioteca de provadores</span></div>
<a href="#prompts" data-v="prompts"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/></svg>Prompts<b>%%TOTAL%%</b></a>
<a href="#guia" data-v="guia"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/></svg>Guia</a>
<a href="#diagnostico" data-v="diagnostico"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>Diagnóstico</a>
<div class="foot">Os prompts estão em inglês e já trazem o negativo no fim, como <code>Avoid:</code>.</div>
</aside>
<main>
<section class="view" id="v-prompts">
<div class="head">
<div><h1>Prompts de provador</h1><p class="sub">Escolha o tipo de peça, abra o prompt e copie. Cada prompt mostra o status do teste, as ressalvas e um vídeo de exemplo.</p></div>
<label class="searchbox"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="q" type="search" placeholder="Buscar: legging, manga, celular…" aria-label="Buscar prompts"></label>
</div>
<div class="steps">
<div class="step"><span>1</span><div><b>Imagem base</b><p>Vista a modelo com a peça e gere as cores.</p></div></div>
<div class="step"><span>2</span><div><b>Vídeo de provador</b><p>Use a imagem aprovada como primeiro quadro.</p></div></div>
<div class="step"><span>3</span><div><b>Se for recusado</b><p>Gere de novo. Recusou outra vez: use a reserva curta.</p></div></div>
</div>
<div class="filters" id="cats"></div>
<div class="filters">
<div class="sel">
<select id="fst" aria-label="Status"><option value="">Todos os status</option><option value="ok">Validado</option><option value="mid">Com ressalvas</option><option value="new">Sem teste</option></select>
<select id="ftl" aria-label="Ferramenta"><option value="">Todas as ferramentas</option><option value="grok">Grok</option><option value="kling">Kling</option><option value="veo">Veo</option><option value="nano">Nano Banana</option></select>
</div>
</div>
<p class="count" id="count"></p>
<div id="list"></div>
<p class="empty" id="empty" hidden>Nenhum prompt encontrado. Tente outra palavra ou limpe os filtros.</p>
</section>

<section class="view" id="v-guia">
<div class="head"><div><h1>Guia</h1><p class="sub">Como trabalhar, o que aprendemos nos testes e blocos prontos para montar prompts novos.</p></div></div>
<div class="gsec"><h2>Fluxo de trabalho</h2>%%FLUXO%%<h3>Ordem de uso nos vídeos</h3>%%ORDEM%%</div>
<div class="gsec"><h2>Lições aprendidas</h2>%%LICAB%%<div id="licoes"></div></div>
<div class="gsec"><h2>Blocos reutilizáveis</h2>%%BLOAB%%<div class="blk" id="blocos"></div></div>
</section>

<section class="view" id="v-diagnostico">
<div class="head"><div><h1>Diagnóstico</h1><p class="sub">Encontre o erro que apareceu no vídeo e veja a causa provável e o que fazer.</p></div>
<label class="searchbox"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg><input id="qd" type="search" placeholder="Buscar sintoma: manga, perna, cor…" aria-label="Buscar sintoma"></label></div>
<div class="gsec" id="diag">%%DIAG%%</div>
</section>
</main>
</div>

<div class="ov" id="ov"></div>
<div class="drawer" id="dr" role="dialog" aria-modal="true" aria-labelledby="dt">
<div class="dh"><span class="id" id="did"></span><h2 id="dt"></h2><span id="dst"></span>
<button class="ib" id="dprev" type="button" aria-label="Prompt anterior">‹</button><button class="ib" id="dnext" type="button" aria-label="Próximo prompt">›</button><button class="ib" id="dclose" type="button" aria-label="Fechar">✕</button></div>
<div class="db"><div class="media" id="dmedia"></div><div id="dmain"></div></div>
</div>

<script type="application/json" id="data">%%DADOS%%</script>
<script>
{
const D=JSON.parse(document.getElementById('data').textContent);
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const ST={ok:'Validado',mid:'Com ressalvas',new:'Sem teste'};
const P=D.prompts,byId=Object.fromEntries(P.map(p=>[p.id,p]));
const toolKey=t=>{t=t.toLowerCase();return ['grok','kling','veo','nano'].filter(k=>t.includes(k==='nano'?'nano':k))};
const vurl=n=>n>100?'videos/ugc-'+String(n-100).padStart(2,'0'):'videos/produto-'+String(n).padStart(2,'0');
const vnome=n=>n>100?'UGC '+(n-100):'Produto '+n;
let cat='',view='prompts',cur=null;
const vio=new IntersectionObserver(es=>es.forEach(e=>{e.isIntersecting?e.target.play().catch(()=>{}):e.target.pause()}),{threshold:.25});

$('#cats').innerHTML=[{id:'',nome:'Todos'}].concat(D.cats).map(c=>`<button type="button" class="chip" data-c="${c.id}">${esc(c.nome)}<i>${c.id?P.filter(p=>p.cat===c.id).length:P.length}</i></button>`).join('');

function card(p){
  const v=p.videos[0];
  const th=v?`<img loading="lazy" src="${vurl(v)}.jpg" alt=""><span class="play"></span>${p.videos.length>1?`<span class="more">+${p.videos.length-1}</span>`:''}`:`<div class="ph"><b>${esc(p.id)}</b></div>`;
  return `<button type="button" class="card" data-id="${esc(p.id)}"><div class="thumb${v?'':' noimg'}">${th}</div><div class="cb"><div class="row"><span class="id">${esc(p.id)}</span><span class="st ${p.status}">${ST[p.status]}</span></div><h3>${esc(p.nome)}</h3><p class="serve">${esc(p.serve)}</p><div class="meta"><span>${esc(p.tool)}</span>${p.longo?'<span class="long">+2.000 car.</span>':'<span>curto</span>'}</div></div></button>`;
}
function draw(){
  const q=$('#q').value.trim().toLowerCase(),st=$('#fst').value,tl=$('#ftl').value;
  const ok=p=>(!cat||p.cat===cat)&&(!st||p.status===st)&&(!tl||toolKey(p.tool).includes(tl))&&(!q||(p.id+' '+p.nome+' '+p.serve+' '+p.tool+' '+p.html+' '+p.blocos.map(b=>b.code).join(' ')+' '+p.videos.map(n=>D.produtos[n].nome).join(' ')).toLowerCase().includes(q));
  const vis=P.filter(ok);
  $$('#cats .chip').forEach(b=>b.classList.toggle('on',b.dataset.c===cat));
  $('#count').textContent=vis.length+(vis.length===1?' prompt':' prompts');
  $('#list').innerHTML=D.cats.filter(c=>!cat||c.id===cat).map(c=>{const l=vis.filter(p=>p.cat===c.id);return l.length?`<div class="grp"><h2>${esc(c.nome)}</h2><p>${esc(c.desc)}</p><div class="grid">${l.map(card).join('')}</div></div>`:''}).join('');
  $('#empty').hidden=vis.length>0;
}
function codeBox(label,code,big){
  const n=code.length,w=big&&n>2000;
  return `<div class="code"><div class="cbar"><b>${esc(label)}</b><small class="${w?'warn':''}">${n.toLocaleString('pt-BR')} caracteres</small><button type="button" class="copy">Copiar</button></div><pre><code>${esc(code)}</code></pre></div>`;
}
function open(id,push=true){
  const p=byId[id];if(!p)return;cur=p;
  $('#did').textContent=p.id;$('#dt').textContent=p.nome;$('#dst').innerHTML=`<span class="st ${p.status}">${ST[p.status]}</span>`;
  $('#dmedia').innerHTML=p.videos.length?p.videos.map(n=>{const x=D.produtos[n];return `<figure class="vid"><video src="${vurl(n)}.mp4" poster="${vurl(n)}.jpg" muted loop playsinline preload="none"></video><figcaption><b>${vnome(n)} · ${esc(x.nome)}</b><span>${esc(x.foco)}</span></figcaption></figure>`}).join('')+(p.herda?`<p class="noex">Mesmos exemplos do ${esc(p.herda)}.</p>`:'')+'<p class="noex">O vídeo mostra a peça e o foco esperado. Ele pode não ter sido gerado com o texto exato deste prompt.</p>':'<div class="noex">Ainda não há vídeo de exemplo para este prompt.</div>';
  const res=p.reserva&&byId[p.reserva]?`<div class="alert"><span>Prompt longo: pode ser recusado. Gere de novo e, se recusar outra vez, use a reserva curta.</span><button type="button" data-go="${esc(p.reserva)}">Abrir ${esc(p.reserva)}</button></div>`:'';
  const multi=p.blocos.length>1;
  $('#dmain').innerHTML=`<div class="facts"><div class="fact"><small>Serve para</small><b>${esc(p.serve)}</b></div><div class="fact"><small>Ferramenta</small><b>${esc(p.tool)}</b></div><div class="fact"><small>Tamanho</small><b>${p.blocos[0].code.length.toLocaleString('pt-BR')} caracteres${multi?' (1º bloco)':''}</b></div></div>${res}
  <div class="tabs" role="tablist"><button type="button" class="tab on" data-t="p">${multi?'Prompts ('+p.blocos.length+')':'Prompt'}</button><button type="button" class="tab" data-t="u">Como usar e ressalvas</button></div>
  <div class="pane on" data-p="p">${p.blocos.map(b=>codeBox(b.label,b.code,true)).join('')}</div>
  <div class="pane doc" data-p="u">${p.html}</div>`;
  $('#dmedia').classList.toggle('many',p.videos.length>4);
  $('#ov').classList.add('on');$('#dr').classList.add('on');
  vio.disconnect();$$('#dmedia video').forEach(v=>vio.observe(v));document.body.style.overflow='hidden';
  $('#dmain').parentElement.scrollTop=0;
  if(push)history.replaceState(null,'','#prompt-'+p.id.toLowerCase().replace('.','-'));
  $('#dclose').focus();
}
function close(){ $$('#dmedia video').forEach(v=>v.pause());$('#ov').classList.remove('on');$('#dr').classList.remove('on');document.body.style.overflow='';cur=null;history.replaceState(null,'','#prompts');}
function step(d){if(!cur)return;const vis=$$('#list .card').map(c=>c.dataset.id);const l=vis.length?vis:P.map(p=>p.id);const i=l.indexOf(cur.id);open(l[(i+d+l.length)%l.length]);}
function show(v){
  view=v;$$('.view').forEach(s=>s.classList.toggle('on',s.id==='v-'+v));$$('.nav a').forEach(a=>a.classList.toggle('on',a.dataset.v===v));
}
function route(){
  const h=location.hash.slice(1);
  if(h.startsWith('prompt-')){show('prompts');const id=h.slice(7).toUpperCase().replace('-','.');open(id,false);return}
  if(cur)close();
  show(['guia','diagnostico'].includes(h)?h:'prompts');
}

$('#licoes').innerHTML=D.licoes.map(l=>`<details><summary>${esc(l.t)}</summary><div class="doc">${l.html}</div></details>`).join('');
$('#blocos').innerHTML=D.blocos.map(b=>`<div><div class="code"><div class="cbar"><b>${esc(b.nome)}</b><button type="button" class="copy">Copiar</button></div>${b.desc?`<p>${esc(b.desc)}</p>`:''}<pre><code>${esc(b.code)}</code></pre></div></div>`).join('');

document.addEventListener('click',async e=>{
  const c=e.target.closest('.card');if(c){open(c.dataset.id);return}
  const ch=e.target.closest('#cats .chip');if(ch){cat=ch.dataset.c;draw();return}
  const g=e.target.closest('[data-go]');if(g){open(g.dataset.go);return}
  const t=e.target.closest('.tab');if(t){$$('.tab').forEach(x=>x.classList.toggle('on',x===t));$$('.pane').forEach(x=>x.classList.toggle('on',x.dataset.p===t.dataset.t));return}
  const b=e.target.closest('.copy');if(b){const code=b.closest('.code').querySelector('code');
    try{await navigator.clipboard.writeText(code.textContent)}catch(err){const r=document.createRange();r.selectNodeContents(code);const s=getSelection();s.removeAllRanges();s.addRange(r);try{document.execCommand('copy')}catch(x){}}
    b.textContent='Copiado';b.classList.add('done');setTimeout(()=>{b.textContent='Copiar';b.classList.remove('done')},1600)}
});
$('#ov').onclick=close;$('#dclose').onclick=close;$('#dprev').onclick=()=>step(-1);$('#dnext').onclick=()=>step(1);
document.addEventListener('keydown',e=>{if(!cur)return;if(e.key==='Escape')close();if(e.key==='ArrowRight'&&!e.target.closest('input,select'))step(1);if(e.key==='ArrowLeft'&&!e.target.closest('input,select'))step(-1)});
['#q','#fst','#ftl'].forEach(s=>$(s).addEventListener('input',draw));
$('#qd').addEventListener('input',()=>{const q=$('#qd').value.trim().toLowerCase();$$('#diag tbody tr').forEach(r=>r.hidden=!!q&&!r.textContent.toLowerCase().includes(q))});
const hov=matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches;
if(hov){document.addEventListener('mouseover',e=>{const c=e.target.closest('.card');if(!c||c.dataset.v)return;const p=byId[c.dataset.id];if(!p.videos.length)return;c.dataset.v=1;const th=c.querySelector('.thumb'),img=th.querySelector('img');const v=document.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.src=vurl(p.videos[0])+'.mp4';v.poster=img.src;img.replaceWith(v);v.play().catch(()=>{})});
document.addEventListener('mouseout',e=>{const c=e.target.closest('.card');if(c&&!c.contains(e.relatedTarget)){const v=c.querySelector('video');if(v)v.pause()}else if(c){const v=c.querySelector('video');if(v&&v.paused)v.play().catch(()=>{})}})}
addEventListener('hashchange',route);
draw();route();
addEventListener('claude:export',e=>e.detail.setRows('#list',P.map(p=>({ID:p.id,Prompt:p.nome,Status:ST[p.status],'Serve para':p.serve,Ferramenta:p.tool,Texto:p.blocos.map(b=>b.label+': '+b.code).join('\n\n')}))));
}
</script>
</body></html>
"""

if __name__ == "__main__":
    main()
