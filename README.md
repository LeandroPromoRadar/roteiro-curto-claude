# Roteiro que soa como gente (amostra grátis para o Claude Code)

Duas peças pra escrever roteiro de vídeo curto em português que não pareça texto de robô:

- **Habilidade `roteiro-curto`**: o Claude pesquisa o tema, confere as fontes e escreve o roteiro com gancho, virada e final em loop.
- **`checar_fala.py`**: acusa muletas, rótulos de texto escrito, diminutivo demais, exclamação demais e frases todas do mesmo tamanho, antes de você gastar crédito de voz.

## Como usar

1. Baixe esta pasta (botão **Code → Download ZIP**) e extraia.
2. Abra a pasta na aba Code do app do Claude.
3. Peça:

```
/roteiro-curto por que o gelo boia
```

4. Para conferir um texto seu, salve num arquivo `.txt` e rode:

```powershell
python checar_fala.py meu_roteiro.txt
```

Só precisa do Python 3.10 ou mais novo, sem instalar nada.

## Quer a fábrica inteira?

Esta amostra é um pedaço do guia **Fábrica de Vídeos com Claude**, que monta o caminho completo: roteiro, voz, vídeo 3D com mascote, legenda, revisão e agendamento, com um kit pronto. Está em <https://zucocurioso.netlify.app>.
