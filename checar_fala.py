"""Confere se o texto de um roteiro soa como gente falando.

Uso: python checar_fala.py roteiro.txt

É só um alerta: quem decide é você.
"""
import re
import statistics
import sys
from pathlib import Path

# Muletas: (regex, máximo aceitável, nome)
MULETAS = [
    (r"\bgente\b", 0, '"gente" solto'),
    (r"\bolha s[óo]\b", 1, '"olha só"'),
    (r"\bs[ée]rio mesmo\b|\bs[ée]rio\?|\bs[ée]rio!", 1, '"sério?"'),
    (r"\bimagina\b", 1, '"imagina"'),
    (r"\bt[áa]\?", 1, '"tá?"'),
    (r"\bsabe\?", 1, '"sabe?"'),
    (r"\bn[ée]\?", 1, '"né?"'),
]
# Rótulos de texto escrito que ninguém fala
ROTULOS = [r"\bou seja:", r"\bresultado\?", r"\bagora,? a [a-zçãõé]+:", r"\bmoral da hist[óo]ria:", r"\bsimples assim\b", r"\bfato:", r"\bresumindo:"]
DIMINUTIVO = re.compile(r"\b[a-zçãõáéíóúâêô]{4,}(?:zinh[oa]s?|inh[oa]s?|zito|zita)\b", re.I)
NAO_DIMINUTIVO = {"caminho", "vizinho", "vizinha", "carinho", "moinho", "linha", "rainha", "cozinha", "galinha", "sozinho",
                  "sozinha", "minha", "vinho", "pinho", "ninho", "marinha"}


def avisos_de(texto: str) -> list[str]:
    avisos = []
    palavras = len(texto.split())
    if re.match(r"\s*(voc[êe] sabia|neste v[íi]deo|hoje eu vou|oi\b|fala\b|e a[íi],? (pessoal|galera))", texto, re.I):
        avisos.append("abertura fraca: comece direto no fato, sem saudação nem \"você sabia que\"")
    for padrao, maximo, nome in MULETAS:
        n = len(re.findall(padrao, texto, re.I))
        if n > maximo:
            avisos.append(f"muleta: {nome} aparece {n}x (máximo {maximo})")
    for padrao in ROTULOS:
        for m in re.finditer(padrao, texto, re.I):
            avisos.append(f'rótulo de texto escrito: "{m.group(0).strip()}" (troque por "aí", "só que", "então")')
    dim = [m.group(0) for m in DIMINUTIVO.finditer(texto) if m.group(0).lower() not in NAO_DIMINUTIVO]
    if len(dim) > 3:
        avisos.append(f"diminutivos demais ({len(dim)}): {', '.join(dim[:8])}")
    if texto.count("!") > max(3, palavras // 30):
        avisos.append(f"exclamações demais ({texto.count('!')})")
    frases = [f for f in re.split(r"(?<=[.!?…])\s+", texto.strip()) if f]
    tamanhos = [len(f.split()) for f in frases]
    if tamanhos:
        curtas = sum(1 for t in tamanhos if t <= 4)
        if curtas / len(tamanhos) > 0.30:
            avisos.append(f"{curtas} de {len(tamanhos)} frases têm até 4 palavras (ritmo de metralhadora)")
        if len(tamanhos) >= 8 and statistics.pstdev(tamanhos) < 3.0:
            avisos.append("frases todas do mesmo tamanho; misture curtas e longas")
        perguntas = sum(1 for f in frases if f.endswith("?"))
        if perguntas > 4:
            avisos.append(f"{perguntas} perguntas no vídeo; deixe no máximo 3")
    return avisos


def main() -> int:
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_file():
        print("Uso: python checar_fala.py roteiro.txt")
        return 2
    texto = Path(sys.argv[1]).read_text(encoding="utf-8-sig")
    avisos = avisos_de(texto)
    print(f"{len(texto.split())} palavras")
    if not avisos:
        print("fala natural: nenhum aviso")
    else:
        print(f"{len(avisos)} aviso(s):")
        for a in avisos:
            print("  -", a)
    return 0


if __name__ == "__main__":
    sys.exit(main())
