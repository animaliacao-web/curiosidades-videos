# Rotina automática do Mapa Maluco

Autorizada pelo dono do canal em 27/12/2026: escolher a notícia, fazer o vídeo e postar sozinho, sem pedir permissão a cada passo. Ele pode parar ou cancelar quando quiser, e isso vale na hora.

## Limites
- **3 vídeos por dia**, às 12h, 18h e 21h (São Paulo), no YouTube (Shorts) e no TikTok (pedido de 28/12/2026). Assuntos diferentes. Só preencher horário vazio; nunca passar de 3.
- Gemini: 10 vozes por dia (3 por episódio, 9 no total: quase não sobra para regravar). Se der erro 429, não insistir. Nunca pagar nem usar outra conta.
- Na dúvida sobre um fato, trocar de assunto. Sem assunto seguro, **não postar** e avisar.

## Escolha do assunto
- Brasil primeiro, mundo depois. Atual, fácil de explicar em até 2 minutos, rende piada.
- **Só assunto com peso** (pedido de 30/12/2026): mexe com bolso, direitos ou vida de muita gente; envolve poder de verdade; tem conflito que dá vontade de saber o fim; ou ensina algo. Fora: vereador de cidade pequena, passageiro bêbado, xingamento, gafe, fofoca.
- Ouvir o fim de cada gravação: o Gemini às vezes inventa palavras depois da última fala.
- 2 ou mais fontes confiáveis para cada fato, com data conferida. Não repetir assunto já feito.
- Mesma régua para todos os lados. Investigado não é condenado: usar "segundo", "diz que", e dar a versão de quem é criticado.
- Fora: vítimas, tragédias, massacres, crianças, vida íntima, doença, e acusação sem apuração oficial.
- Não refazer sem ele pedir: Banco Master (ep. 8), simulador comunista × capitalista (ep. 9) e família no governo (ep. 12), que ele cancelou.

## Roteiro
- 6 partes, 1min30 a 2min. Gancho forte na primeira fala, com palavrão. Caramelo burro e gritão, Pombo seco com os fatos, Carimbo dá FATO, NEGADO, CALMA, DISCUTÍVEL ou APROVADO.
- Número por extenso nas falas. Tabela de checagem no fim do roteiro.
- Frase entre aspas só com as palavras exatas da fonte. Título com até 100 letras, sem prometer o que o vídeo não mostra.

## Montagem (base: último episódio pronto)
1. `gravar.py car|pom|cri`, `cortar.py`, `montar.py`, `ferramentas/ouvir.py <v.mp3>` para comparar com o roteiro.
2. `gerar.py`, `src/*.js`, quadros de controle (`ferramentas/ts.py` e `fv.py`), corrigir.
3. `capa.cjs`, `sons.cjs`, `som.py`, `descricao-youtube.txt` com fontes e aviso de voz de IA.
4. `ferramentas/fecha.sh`, olhar a grade inteira, duração, volume (perto de -15 dB) e a capa no final.
- Mapa sem moldura. Sem rosto real de político, sem imagem falsa realista de gente real, sem foto fictícia passada por verdadeira.

## Antes de postar
Só programar se: falas batem com o roteiro, todas as cenas foram vistas, fatos conferidos de novo no dia, vídeo com menos de 3 min. Depois: mandar o vídeo e o aviso para ele, com o horário.
