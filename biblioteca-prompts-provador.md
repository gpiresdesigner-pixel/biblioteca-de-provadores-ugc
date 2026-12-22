# Biblioteca de Prompts: Provador TikTok

Biblioteca dos prompts usados, testados e corrigidos na criação de imagens base e vídeos de provador (e de produto) para a loja de roupas. Tudo é feito por prompt, em ferramentas externas (Grok Imagine, Kling, Veo, Nano Banana).

**Idioma:** os prompts estão em inglês (as ferramentas respondem melhor) e já têm o negativo embutido no fim como `Avoid:`. Os trechos entre `[COLCHETES]` são para você preencher.

**Legenda de status**

| Ícone | Significado |
|---|---|
| ✅ | Validado: você confirmou que funcionou |
| 🟡 | Usado e funcionou com ressalvas (veja a seção "Ressalvas" de cada item) |
| ⚪ | Entregue, mas sem retorno seu ainda. Teste antes de usar em lote |

---

## 1. Fluxo de trabalho (visão geral)

1. **Imagem base:** pegue a foto fixa da modelo (selfie de espelho no provador, rosto atrás do celular) e troque só a roupa pela peça da loja (seção 4).
2. **Cores:** para cada cor da peça, repita a imagem base trocando só a cor (A2, A6, A7).
3. **Vídeo de provador de 10s:** use a imagem base aprovada como primeiro quadro e cole o prompt de vídeo do tipo de peça (seção 5).
4. **Vídeos de produto sem modelo:** POV de mão com produto e flat lay (seção 6).
5. **Antes de postar:** compare com a foto real da peça. Cor, textura e comprimento têm que ser os do produto (isso pesa no TikTok Shop).

**Regra de ouro:** a imagem base manda. Se o primeiro quadro já está errado, o vídeo herda o erro. Corrija a imagem antes.

---

## 2. Índice rápido: qual prompt usar

| ID | Prompt | Serve para | Ferramenta | Status |
|---|---|---|---|---|
| A1 | Imagem base: conjunto blusa + short (modo inpainting) | Vestir a modelo fixa num conjunto de duas peças mantendo o corpo | Nano Banana / editor de imagem | ✅ |
| A2 | Troca só de cor: conjunto blusa + short | Gerar as outras cores a partir da imagem aprovada | Nano Banana / editor de imagem | 🟡 |
| A3 | Imagem base: blusa de alcinha + saia envelope (do zero) | Peça com duas cores diferentes (blusa em primeiro plano) | Nano Banana / editor de imagem | ⚪ |
| A4 | Ajuste pequeno: blusa preta por cima da saia | Corrigir um resultado "tom sobre tom" que parece vestido | Nano Banana / editor de imagem | ⚪ |
| A5 | Imagem base: look com short jeans longo + corset + salto | Short jeans (evita encurtar) e troca de sapato | Nano Banana, Grok | ✅ |
| A6 | Recolor: macacão de peça única | Trocar a cor de uma peça única (base vinho) | Nano Banana / editor de imagem | 🟡 |
| A7 | Recolor genérico (por nome da cor ou pela foto) | Qualquer peça, quando só a cor muda | Nano Banana / editor de imagem | 🟡 |
| B1 | Vídeo: peças de cima | Blusa, top, camiseta, jaqueta, colete | Kling / Veo | 🟡 |
| B2 | Vídeo: blusa de alcinha (sem manga) | Top/regata de alça fina | Kling / Veo / Grok | ⚪ |
| B3 | Vídeo: peças de baixo (versão Kling/Veo) | Calça, saia, short, legging | Kling / Veo | 🟡 |
| B4 | Vídeo: peça de baixo no Grok (versão aprovada na legging) | Legging, calça justa, short | **Grok** | ✅ |
| B5 | Vídeo: short no Grok (adaptação do B4) | Short | **Grok** | 🟡 |
| B6 | Vídeo: conjunto blusa + short (10s) | Conjunto de duas peças, as duas visíveis | Kling / Veo | ⚪ |
| B7 | Vídeo: blusa de alcinha + saia (foco na blusa) | Blusa é o produto, a saia é complemento | Kling / Veo | ⚪ |
| B8 | Vídeo: peça única (macacão, macaquinho, vestido, body) | Evita que a peça vire "duas peças" ou vestido | Kling / Veo | ⚪ |
| B9 | Vídeo: cinta modeladora | Ênfase na cintura, sem afinar a cintura | Kling / Veo | 🟡 |
| B10 | Vídeo: peças de baixo por categoria, até 2.000 caracteres (base, jeans, legging, short de academia) | Peças de baixo | **Grok** | 🟡 base / ⚪ categorias |
| B11 | Vídeo curto: blusa de alcinha (reserva do B2) | Se o B2 for recusado | **Grok** | ⚪ |
| B12 | Vídeo curto: peças de cima (reserva do B1) | Se o B1 for recusado | **Grok** | ⚪ |
| C1 | Vídeo POV: mão segurando o produto (+ imagem base) | Cosmético, frasco, qualquer produto de mão | Kling / Veo | ⚪ |
| C2 | Vídeo flat lay: peças dobradas + mão (+ imagem base) | Peças dobradas em cima do sofá, vista de cima | Kling 2.5 | ⚪ |

---

## 3. Lições aprendidas (o que explica os erros)

Leia antes de adaptar qualquer prompt.

### 3.1. A IA inventa o que o prompt cita

- Se o prompt cita um detalhe que a peça **não tem** (manga, bolso, zíper, gola, botão), a IA tende a **adicionar**. Foi isso que gerou manga em blusa de alcinha (a palavra "sleeves" aparecia 5 vezes).
- **Correção:** usar regra genérica: `Only the elements that are visible in the reference image exist` e nomear só o que a peça tem (alça, decote, barra).

### 3.2. Quanto mais o prompt pede para mudar, mais a IA redesenha o corpo

- Prompts que regeneram a imagem inteira diminuem coxa, glúteo e busto, ou viram a modelo de frente.
- **Correção:** o modo "inpainting" (A1): `only the pixels of her clothes are replaced`, com `BODY LOCK: THE BODY ALWAYS WINS`. E, se possível, editar uma imagem já aprovada (edição pequena) em vez de partir da foto base.
- Colocar a mudança principal (a cor, a peça) **no começo** do prompt. Se ficar atrás de muitas travas, a IA ignora.

### 3.3. A "terceira perna"

- Um defeito comum: sombra de coxa duplicada na frente do quadril.
- **Correção:** o bloco `LEG LOCK` (seção 7) e `third leg, extra leg, extra thigh, ghost leg` no Avoid.

### 3.4. Duas peças parecem um vestido (ou o contrário)

- **Conjunto blusa + short:** sem diferença visível, a IA lê uma peça única. A solução é a **sobreposição**: a barra da blusa cai uns 2 cm **por cima** do cós do short, com uma sombra suave, e o cós continua visível embaixo.
- **Blusa + saia:** tom sobre tom (as duas da mesma cor) vira vestido. A solução é **duas cores diferentes** e o mesmo truque da barra por cima do cós.
- **Peça única (macacão):** o prompt de conjunto ("top and bottom piece", "natural fabric movement") faz a IA inventar uma saia. Use o B8, com `silhouette lock`: o que é justo continua justo.

### 3.5. Textura: só o que a foto tem

- Na peça lisa, não escreva `ribbed`: a IA desenha as linhas. Escreva `completely smooth, matte` e proíba `ribs, ridges, lines`.
- Na peça canelada, o contrário: cite `ribbed` e proíba `smoothing the texture`.
- Confira sempre o produto real (foto e vídeo do fornecedor) antes de descrever o tecido.

### 3.5.1. A dobra do tecido não é costura

- Uma dobra sob o busto pode ser lida como costura e ficar mais marcada a cada geração. **Antes de "limpar" a imagem, confirme com o vídeo do produto.** No caso do conjunto, a linha era a barra real da blusa sobre o short, e a limpeza teria estragado a peça.

### 3.6. Começar o vídeo no mesmo enquadramento da foto

- Close nos primeiros segundos faz a IA inventar detalhes que ela não viu (a cinta saiu baixa e com um fecho só).
- **Correção:** os 2 primeiros segundos ficam no enquadramento da foto de referência, e só depois a câmera se aproxima.

### 3.7. Duração

- **Kling 2.5:** 10 s. **Veo:** 8 s (comprima os tempos). Os prompts somam 10 s.

### 3.8. Grok: recusas

O Grok recusa por conteúdo e a mensagem não diz se o gatilho é o texto ou a imagem. O que se confirmou nos testes:

- **Regra de trabalho: menos é mais.** Com **as mesmas imagens** que davam erro, trocar só o texto por uma versão curta (B10) fez o Grok aceitar. Ordem de uso: prompt longo primeiro; se for recusado duas vezes, o curto de reserva (seção 5). Nos curtos, evite acrescentar texto sem necessidade.
- **A imagem também pode influenciar.** Em testes anteriores, o mesmo prompt longo passou com uma foto (short marrom) e foi recusado com outra (short preto). Antes de trocar a foto, tente encurtar o texto.
- **Palavras de corpo no texto** aumentam a recusa: `bust, hips, thighs, glutes, skin tone, height, silhouette, proportions, plastic skin, retouched`. Fale do **produto**: cós, tecido, costura, barra, comprimento.
- **Gestos:** tocar o cós, a alça, o decote e a costura lateral passa. Passar a mão no quadril ou na coxa, e beliscar o tecido na perna, não passa.
- **Câmera:** close no corpo e giro para as costas aumentam a recusa. Aproximar por **um passo da modelo em direção ao espelho** passou.
- **Contexto comercial ajuda um pouco.** O bloco `PURPOSE` (seção 7) deixa claro que é demonstração de produto de loja.
- **A recusa tem parte aleatória.** Gere duas vezes antes de mudar o texto.
- **Resultado posterior (B10):** um prompt curto, mesmo com descrição do corpo e mão passando no quadril e na coxa, passou na segunda geração e depois em leggings. Os pontos acima são indícios, não regras fixas. As imagens eram as mesmas que davam erro; só o texto mudou. A explicação mais provável é o texto mais curto, mas o teste não separa o tamanho das palavras retiradas.
- **Se a imagem for o problema:** gere a imagem base de novo com a modelo mais de frente, com enquadramento mais aberto, ou use outra ferramenta (Kling, Veo). Para o corte de aproximação, use zoom digital na edição (120% a 150%).

### 3.9. Mão do celular

- A IA às vezes usa a mão que segura o celular para passar na roupa. Use o `HAND LOCK`: a mão do celular só segura; a mão livre faz todos os gestos (seção 7).
- Em mirror selfie, a "câmera" é o celular na mão da modelo. A aproximação tem que ser física (a modelo dá um passo), e não um zoom independente. Câmera "voando" faz o celular sumir da mão.

### 3.10. Prompts longos demais

- Quanto maior o prompt, maior a chance de a IA ignorar partes. Quando a IA piora, **tire** linhas em vez de acrescentar.
- No Grok, textos longos também coincidiram com mais recusas. Ver a seção 3.8.
- Cada ferramenta (Grok, Kling, Veo) reage de um jeito.

---

## 4. Imagens base (troca de roupa e de cor)

**Como usar em todos:** envie imagem 1 (modelo fixa) e imagem 2 (peça/cor de referência) na ferramenta de edição de imagem. Mantenha o formato 9:16.

### A1. Imagem base: conjunto blusa + short (modo inpainting) ✅

**Serve para:** vestir a modelo fixa num conjunto de duas peças (blusa longa tipo halter + short de cintura alta), mantendo corpo, pose e cenário.
**Entradas:** imagem 1 = foto base da modelo; imagem 2 = foto do conjunto na cor desejada.
**Resultado esperado:** modelo idêntica, blusa por cima do short com sombra, cor da imagem 2.

**Ressalvas**
- Trocar a descrição da peça (`TOP`) e do `SHORTS` se for outro modelo de conjunto.
- A descrição dos itens da imagem 1 (`white top and the brown shorts`) refere-se à foto base atual. Se mudar a foto base, atualize.
- Pode gerar a terceira perna: já há `LEG LOCK`. Se ainda ocorrer, repita a geração.
- O tecido é liso: se o produto for canelado, troque o bloco `FABRIC TEXTURE`.

```
Output a vertical 9:16 image with exactly the same framing, composition and crop as image 1, the full body visible from the head to the sneakers, with the same camera distance, the same scale and the same position of her head, hips and feet in the frame, with no zoom and no extra crop.

Use image 1 as the base photo and image 2 as the clothing and color reference. This is a clothing-only edit in inpainting mode: image 1 is a locked photograph of a real woman, and ONLY the pixels of her clothes (the white top and the brown shorts) are replaced. Every pixel of her skin and body stays exactly as it is in image 1: her face area, neck, shoulders, arms, hands, bust, waist, hips, glutes, thighs, knees, calves and feet. The woman is not regenerated, not redrawn and not retouched.

BODY LOCK, THE MOST IMPORTANT RULE, THE BODY ALWAYS WINS: her physical pattern in image 1 is the reference and must be identical in the result: the same full bust volume and projection, the same narrow, curved waist, the same wide hips, the same large, full, rounded and projected glutes seen in profile, the same thick muscular thighs, the same strong legs and calves with the same length and proportions, the same muscular arms, the same skin tone and the same body height in the frame. If the new clothes conflict with her body, the clothes must adapt to her body, never the body to the clothes: the tight stretch fabric hugs and follows her existing volumes exactly. Do not slim, flatten, shrink, lengthen, smooth or reshape any part of her body. Her silhouette in the result must overlap the silhouette in image 1.

LEG LOCK: she has exactly two legs, as in image 1: one leg in front and one leg behind, each appearing once, with the same position and shape as in image 1. There is no third leg, no extra thigh, no duplicated or ghost leg shape and no extra limb, especially in front of her hip and thigh. The front of her hip and upper thigh is one clean, smooth, rounded contour.

POSE LOCK: keep exactly the same pose and angle as image 1: the same three-quarter side view, her torso slightly turned, her hips and glutes projecting toward the right side of the frame, her chest turned toward the camera at three-quarter angle, the same feet position with the sneakers staggered, the same free arm along her hip, and the same arm holding the phone in front of her face. Do NOT turn her more toward the camera.

COLOR RULE: the set is exactly the color of the set in image 2, whatever it is: the same hue, shade, brightness and saturation, as bright and vivid as in image 2, never darker or a different shade. Both pieces are the same color.

FABRIC TEXTURE: both pieces are made of a completely smooth, matte stretch fabric, with a clean and even surface. There is NO ribbing, NO ribs, NO ridges, NO lines, NO grain, NO waffle and NO pattern anywhere on the fabric. Copy the smooth surface exactly as in image 2.

SHORTS: do not change the outline. The shorts keep exactly the same shape, the same outline, the same fit, the same tightness, the same high waistband and the same length at the upper thigh, covering exactly the same area of her body as the brown shorts in image 1, so her glutes and thighs keep exactly the same volume and shape. Only their color and fabric change. The shorts have a wide waistband at the top, partly covered by the hem of the top.

TOP, THE ONLY SHAPE CHANGE: replace the white cropped sports top with the long top from image 2: a sleeveless halter-neck tank top, with a round scoop neckline, the straps rising to the back of the neck, bare shoulders and an open back. The top is LONG: it covers the chest, ribs, stomach, navel and waist, and falls to the hips. It follows exactly the same bust outline and volume and the same narrow, curved waist as in image 1. No bare skin between the top and the shorts, no bare belly, no navel. The front has NO seam, band or line under the bust. The only line on the torso is the hem of the top.

OVERLAP, MOST IMPORTANT FOR THE LOOK: the hem of the top falls slightly OVER the waistband of the shorts. The hem is a clear straight horizontal edge at the hip line, not tucked in, that hangs a little over the upper edge of the shorts' waistband, covering about two centimeters of it, lying close to her body, and it casts a soft natural shadow onto the waistband below. The lower part of the waistband remains visible below the hem as a separate band. Because of this overlap and the soft shadow, the outfit clearly reads as a top worn over a pair of shorts, two separate pieces, and never as a dress or a romper.

Everything else stays identical to image 1: the same woman, the same hair, the same necklace and bracelet, the same white sneakers, the same fitting room, the same curtain, the same floor, the same lighting and the same camera angle. Her face stays hidden behind the phone.

Use image 2 ONLY for the color and the shape of the top. Do not copy the other woman's face, hair, body, pose or the background from image 2.

FINAL CHECK: the result must look like image 1 with only the clothes changed: the same woman with the same full bust, the same narrow waist, the same large round glutes, the same thick muscular thighs and the same strong legs.

Photorealistic, same image quality and lighting as image 1.

Avoid: regenerating the woman, redrawing the body, retouching the body, changing the body, changing the silhouette, smaller glutes, flatter glutes, less projected glutes, thinner hips, thinner thighs, thinner legs, slimmer legs, longer legs, smaller bust, flatter bust, straighter waist, thinner waist, slimmer body, athletic slim body, different proportions, turning the body toward the camera, changing the pose, changing the framing, zoom, square image, horizontal image, cropping the feet, third leg, extra leg, extra thigh, ghost leg, duplicated leg, extra limb, ribbed texture, ribs, ridges, lines on the fabric, grain, waffle texture, fabric pattern, romper look, one-piece look, dress look, bodycon dress, a single continuous surface, hidden hem, invisible waistband, top tucked into the shorts, hem exactly aligned with no overlap, redrawing the shape of the shorts, loose shorts, longer shorts, darker shade, wrong color, crop top, sports bra, bare belly, visible navel, exposed midriff, skin visible between the top and the shorts, short top, seam under the bust, band under the bust, fold line under the bust, copying the other woman, copying the background, changing the shoes, changing the background, face visible, extra fingers, distorted hands, text, watermark, cartoon, blurry.
```

**Dica de conferência:** sobreponha o resultado e a base num editor com 50% de transparência. Se o contorno do glúteo e da coxa coincidir, o corpo foi preservado.

---

### A2. Troca só de cor: conjunto blusa + short 🟡

**Serve para:** gerar as outras cores do conjunto a partir da imagem **já aprovada** (A1). Só a cor muda.
**Entradas:** imagem 1 = a imagem aprovada (sempre a mesma, nunca uma já recolorida, para o erro não acumular); imagem 2 = foto do conjunto na cor desejada, nítida e sem filtro.

**Ressalvas**
- Se a base é verde, o texto cita `the old green`. Se a base for outra cor, troque as menções.
- **Cores claras** (amarelo, rosa-claro, branco) saem mais escuras e acinzentadas: acrescente `the color is as light and bright as in image 2, with no gray tone`.
- **Cores escuras** (preto, vinho, marinho): a cor antiga pode vazar nas sombras: acrescente `no green tint anywhere, not even in the shadows`.
- Se a IA mudar o corpo, volte ao A1.

```
Output a vertical 9:16 image with exactly the same framing, composition and crop as image 1, the full body visible from the head to the sneakers, with no zoom and no change of the camera distance.

Use image 1 as the base photo and image 2 as the color reference. This is a COLOR-ONLY edit: image 1 is a locked photograph and the ONLY thing that changes is the color of the two-piece set she is wearing.

COLOR CHANGE, THE MAIN AND ONLY EDIT: first identify the exact color of the set in image 2. Then recolor both pieces of the set in image 1, the long top and the shorts, so that they become exactly that color: the same hue, shade, brightness and saturation as the set in image 2, as bright and vivid as in image 2. The set must clearly and fully change color: the whole top and the whole shorts are now the color of image 2, in every part of each piece, with no trace of the old green left anywhere. Never keep the old color, never use a different shade, never mix colors. Both pieces are the same color.

Keep the garment exactly as it is in image 1, only recolored: the same smooth matte stretch fabric with no ribs, no lines and no texture, the same shadows, highlights and folds, the same halter-neck top with the round scoop neckline and the straps, the same long top that covers the stomach and falls to the hips, the same straight hem that falls slightly over the waistband of the shorts with its soft shadow, the same visible waistband below the hem, the same fitted shorts with the same outline and the same length. The outfit keeps reading as a top worn over a pair of shorts, two separate pieces, never as a dress or a romper.

BODY LOCK: her body is not edited at all and every pixel of skin stays exactly as in image 1: the same full bust, the same narrow curved waist, the same wide hips, the same large, full, rounded and projected glutes, the same thick muscular thighs, the same legs and calves with the same length, the same arms, the same skin tone. She has exactly two legs, with no third leg and no extra thigh. Do not slim, flatten or reshape anything. Her silhouette overlaps the silhouette in image 1 exactly.

Everything else stays identical to image 1: the same pose and angle, the same arm holding the phone in front of her face, the same free arm and hand, the same hair, the same necklace and bracelet, the same white sneakers, the same fitting room, the same curtain, the same floor, the same lighting and the same camera angle. Her face stays hidden behind the phone. No color spill on her skin, the curtain or the walls.

Use image 2 ONLY for the color. Do not copy the other woman's face, hair, body, pose, the shape of the clothes or the background from image 2.

Photorealistic, same image quality and lighting as image 1. The new color looks like real dyed fabric under the lighting of the fitting room.

Avoid: keeping the green color, green still visible on any piece, partial color change, only one piece recolored, same color as before, wrong shade, darker shade, faded color, mixing colors, color spill on the skin, color spill on the curtain or the walls, changing the body, changing the silhouette, smaller glutes, thinner thighs, thinner legs, longer legs, smaller bust, thinner waist, third leg, extra leg, changing the pose, turning the body toward the camera, changing the framing, zoom, square image, horizontal image, cropping the feet, ribbed texture, lines on the fabric, changing the shape of the clothes, removing the overlap of the hem, tucked top, romper look, dress look, a single continuous surface, hidden hem, bare belly, visible navel, changing the shoes, changing the background, face visible, extra fingers, distorted hands, text, watermark, cartoon, blurry.
```

---

### A3. Imagem base: blusa de alcinha + saia envelope (do zero) ⚪

**Serve para:** produto em que a **blusa de alcinha** é a peça vendida e a saia é só complemento. Força **duas cores diferentes** e a blusa por cima do cós, para o vídeo não ler como vestido.
**Entradas:** imagem 1 = foto base da modelo; imagem 2 = foto da peça (aqui: blusa preta + saia azul-marinho, fundo branco).

**Ressalvas**
- O **comprimento da saia** não aparece na foto de referência. O prompt assume abaixo do joelho: ajuste conforme o produto real.
- A pose da foto base precisa mostrar a saia de frente para a dobra diagonal (envelope) aparecer. Se a pose for de lado, prefira o A4 sobre um resultado já com a saia certa.
- Troque as cores (`black` / `navy blue`) conforme a peça.
- Se a IA gerar as duas da mesma cor, confira se a imagem 2 mostra as duas cores nítidas.

```
Output a vertical 9:16 image with exactly the same framing, composition and crop as image 1, the full body visible from the head to the sneakers, with the same camera distance, the same scale and the same position of her head, hips and feet in the frame, with no zoom and no extra crop.

Use image 1 as the base photo and image 2 as the clothing and color reference. This is a clothing-only edit in inpainting mode: image 1 is a locked photograph of a real woman, and ONLY the pixels of her clothes are replaced. Every pixel of her skin and body stays exactly as in image 1: her neck, shoulders, arms, hands, bust, waist, hips, glutes, thighs, knees, calves and feet. The woman is not regenerated, not redrawn and not retouched.

BODY LOCK, THE MOST IMPORTANT RULE, THE BODY ALWAYS WINS: her physical pattern in image 1 is the reference and must be identical in the result: the same full bust volume and projection, the same narrow, curved waist, the same wide hips, the same large, full, rounded glutes, the same thick muscular thighs, the same strong legs and calves with the same length and proportions, the same muscular arms, the same skin tone and the same body height in the frame. If the new clothes conflict with her body, the clothes adapt to her body, never the body to the clothes. Do not slim, flatten, shrink, lengthen, smooth or reshape any part of her body. Her silhouette in the result must overlap the silhouette in image 1.

LEG LOCK: she has exactly two legs, one in front and one behind, each appearing once, as in image 1, with no third leg, no extra thigh and no ghost limb.

POSE LOCK: keep exactly the same pose and angle as image 1, the same feet position, the same free arm and hand, and the same arm holding the phone in front of her face. Do NOT turn her toward or away from the camera.

THE OUTFIT IS TWO SEPARATE PIECES WITH TWO DIFFERENT COLORS, copied from image 2. It is never a dress and never a one-piece.

1. THE MAIN PRODUCT, the top: a thin-strapped camisole top, in black, exactly as in image 2: very thin spaghetti straps, a scoop neckline, a fitted, smooth, matte knit fabric that hugs her bust and waist, with bare shoulders and arms, and a straight hem at the waist. The top is the star of the photo: it is sharp, well-lit and clearly visible. Its color is the true black of the top in image 2, clearly darker than the skirt.
2. The skirt, only a complement: a dark navy blue wrap-style midi skirt, exactly as in image 2: a wide, flat, smooth waistband at the waist, soft draped folds gathered at the hip, a diagonal wrap overlap in the front, and a hem ending below the knee. Its color is the true navy blue of the skirt in image 2, clearly different from the black top. It hugs her hips and glutes following her existing volume.

COLOR RULE: copy each color from the matching piece in image 2: the top is black and the skirt is navy blue. The two colors must be clearly different and visible side by side. NEVER make the top and the skirt the same color, never a tone-on-tone outfit, never a single-color dress. Do not use any color from image 1's old clothes.

TOP IN FRONT OF THE SKIRT: the camisole is worn on the outside, in front of the skirt. Its straight hem lies close to her body and falls slightly OVER the top edge of the skirt's wide waistband, covering about two centimeters of it, never tucked inside the skirt, with a thin soft natural shadow onto the waistband below. The wide waistband of the skirt stays visible below the hem as its own separate band in navy blue. Because of the black top, its straight hem, the shadow and the navy waistband below it, the outfit clearly reads as a black strappy top worn over a navy skirt, two separate pieces.

Everything else stays identical to image 1: the same woman, the same hair, the same necklace and bracelets, the same white sneakers, the same fitting room, the same curtain, the same floor, the same lighting and the same camera angle. Her face stays hidden behind the phone.

Use image 2 ONLY for the clothes and their colors. Do not copy the other woman's face, hair, body, pose, jewelry or the white background from image 2.

FINAL CHECK: the result must look like image 1 with only the clothes changed: the same woman with the same full bust, the same narrow waist, the same large round glutes and the same thick muscular thighs, wearing a black camisole top over a navy skirt.

Photorealistic, same image quality and lighting as image 1, real fabric textures.

Avoid: dress, one-piece look, jumpsuit look, tone-on-tone outfit, same color top and skirt, navy top, black skirt, the top and the skirt merging into one surface, hidden hem, no visible waistband, top tucked into the skirt, hem aligned with no overlap, thick straps, tank top, halter, sleeves, changing the top shape, changing the skirt shape, a skirt with no wrap, a skirt shorter than the knee, regenerating the woman, redrawing the body, retouching the body, changing the silhouette, smaller glutes, flatter glutes, thinner hips, thinner thighs, thinner legs, longer legs, smaller bust, flatter bust, thinner waist, slimmer body, third leg, extra leg, extra thigh, ghost leg, changing the pose, changing the framing, zoom, square image, horizontal image, cropping the feet, copying the other woman, copying the white background, changing the shoes, changing the background, face visible, extra fingers, distorted hands, text, watermark, cartoon, blurry.
```

---

### A4. Ajuste pequeno: blusa preta por cima da saia ⚪

**Serve para:** corrigir um resultado em que a blusa e a saia saíram **da mesma cor** (parecendo vestido). Edição pequena: só a blusa muda de cor e passa por cima do cós.
**Entradas:** imagem 1 = o **resultado anterior** (já com o corpo e a saia corretos, mesmo que tudo azul-marinho); imagem 2 = a foto da peça na cor certa (blusa preta + saia azul-marinho).
**Por que partir do resultado anterior:** o corpo já está certo e a saia já tem o envelope. A IA tem pouco motivo para redesenhar o corpo. Partir da foto base original obrigaria a refazer a pose.

**Ressalvas**
- Se a blusa sair preta mas continuar parecendo vestido, confira se a barra aparece **por cima do cós**, com a sombra e a faixa azul embaixo.
- Troque as cores se a peça for outra.

```
Output a vertical 9:16 image with exactly the same framing, composition and crop as image 1, the full body visible from the head to the sneakers, with no zoom and no change of the camera distance.

Use image 1 as the base photo and image 2 as the color reference. This is a small edit: image 1 is a locked photograph and only the top changes. The skirt, her body, her pose and everything else stay exactly as they are.

EDIT 1, THE TOP BECOMES BLACK: the thin-strapped camisole top she wears must be recolored to the true black of the top in image 2, clearly darker than the skirt. It keeps exactly the same shape as now: the very thin spaghetti straps, the scoop neckline, the fitted smooth matte fabric hugging her bust and waist, the bare shoulders and arms. The top is the main product of the photo: it stays sharp and well-lit. Fully black, with no trace of navy blue left on it.

EDIT 2, THE TOP IS IN FRONT OF THE SKIRT: the straight hem of the top lies close to her body and falls slightly OVER the top edge of the skirt's wide waistband, covering about two centimeters of it, never tucked inside the skirt, with a thin soft natural shadow onto the waistband below. The wide, flat waistband of the skirt stays visible below the hem as its own separate band, in navy blue. The outfit must clearly read as a black strappy top worn over a navy skirt, two separate pieces with two different colors, never a dress and never a tone-on-tone outfit.

THE SKIRT DOES NOT CHANGE: it stays dark navy blue, with the same wide waistband, the same draped folds at the hip, the same diagonal wrap overlap in front and the same hem. Do not recolor the skirt.

BODY LOCK: her body is not edited at all and every pixel of skin stays exactly as in image 1: the same full bust, the same narrow curved waist, the same wide hips, the same large, full, rounded glutes, the same thick muscular thighs, the same legs and calves, the same arms, the same skin tone. She has exactly two legs, with no third leg and no extra thigh. Do not slim, flatten or reshape anything. Her silhouette overlaps the silhouette in image 1 exactly.

Everything else stays identical to image 1: the same pose and angle, the same arm holding the phone in front of her face, the same free arm and hand, the same hair, the same necklace and bracelets, the same white sneakers, the same fitting room, the same curtain, the same floor, the same lighting and the same camera angle. Her face stays hidden behind the phone. No color spill on her skin, the curtain or the walls.

Use image 2 ONLY for the color of the top and the skirt. Do not copy the other woman's face, hair, body, pose, jewelry or the white background from image 2.

Photorealistic, same image quality and lighting as image 1.

Avoid: dress look, one-piece look, tone-on-tone outfit, navy top, black skirt, the top and the skirt merging into one surface, hidden hem, no visible waistband, top tucked into the skirt, hem aligned with no overlap, changing the skirt, recoloring the skirt, thick straps, changing the shape of the top, changing the body, changing the silhouette, smaller glutes, thinner thighs, thinner legs, smaller bust, thinner waist, third leg, extra leg, extra thigh, changing the pose, changing the framing, zoom, square image, horizontal image, cropping the feet, copying the other woman, copying the white background, changing the shoes, changing the background, face visible, extra fingers, distorted hands, text, watermark, cartoon, blurry.
```

---

### A5. Imagem base: look com short jeans longo + corset + salto ✅

**Serve para:** colocar a modelo em um look novo (aqui: corset de vinil preto + short Bermuda jeans claro + sandália preta de salto). Evita o Nano Banana **encurtar** o short jeans e evita a recusa do Grok (fala do corpo só como "mesmo corpo", sem volumes).
**Entradas:** imagem 1 = foto base da modelo; imagem 2 = foto do look.

**Ressalvas**
- O `LENGTH LOCK` (`hem just above the knees`) é a trava que impediu o short de encurtar. Mantenha em qualquer peça em que o comprimento seja característico.
- O texto descreve a pose da foto base (três quartos, tênis, etc.). Adapte se mudar a foto base.
- Para trocar a cor ou o modelo do sapato, altere só a linha `3. Shoes`.
- Se o salto sair torto (pé estranho), faça em dois passos: primeiro a roupa, depois outra edição só com `replace only the shoes with black high-heel sandals, keep everything else unchanged`.

```
Use image 1 as the base photo and image 2 as the clothing reference. Edit image 1 so that the woman is wearing the exact outfit from image 2, replacing her current white sports top, brown shorts and white sneakers completely.

POSE LOCK: keep the exact same body position and outline as in image 1. She stands in a three-quarter side pose: her torso turned slightly to the side, her hips and back facing the right side of the frame, her chest turned toward the camera at a three-quarter angle, one leg slightly forward and the other slightly behind with her feet staggered, her free arm hanging down along her hip on the left side of the frame, and her other arm holding the phone in front of her face, with the phone covering her face. Do NOT turn her to face the camera and do NOT make the pose frontal or symmetrical. Do not rotate or re-pose her. Only the clothing and the shoes change.

KEEP IDENTICAL FROM IMAGE 1: the same woman, the same body, the same build and proportions, the same body volume in the hips and legs, the same skin tone, the same hair, the same necklace and bracelet, the same fitting room, the same curtain, the same floor, the same lighting and the same camera angle. Do not change her body in any way.

CHANGE ONLY THE CLOTHING AND THE SHOES:
1. Top: a black, glossy patent vinyl strapless corset top, with a sweetheart neckline, vertical seam lines along the panels, and a structured, close fit that ends at the waist, exactly as in image 2.
2. Bottom: light-blue washed denim Bermuda shorts with a relaxed, straight, loose fit. The waistband sits at the natural waist with the front button closure, with front pockets, with the same distressed worn patches and the same raw hem as in image 2. LENGTH LOCK: the hem ends just above the knees, covering most of the thigh, exactly as long as in image 2. The shorts must NOT be shortened, cropped, rolled up or turned into mini shorts. They keep their own loose fit and are seen from the same three-quarter side angle as her body.
3. Shoes: black high-heel sandals with thin ankle straps and slim stiletto heels, worn on both feet, keeping her feet staggered as in image 1. Her legs and feet look natural in the heels, with the heels touching the floor and the same body proportions.

Do not copy the other model's face, hair, pose, hand-in-pocket gesture, bracelets or the sofa background from image 2. Use image 2 only for the clothes.

Photorealistic, natural fitting-room mirror selfie look, same image quality and lighting as image 1, real fabric textures: the shine of the vinyl and the weave of the denim visible.

Avoid: white sneakers, flat shoes, frontal pose, symmetrical pose, facing the camera, rotating the body, changing the pose, changing the camera angle, thinner legs, thinner hips, changing the body, shortening the shorts, mini shorts, rolled hem, tight shorts, changing the denim wash, changing the distressed patches, changing the corset, adding straps, adding other garments, changing the background, face visible, extra fingers, distorted hands, deformed feet, text, watermark, cartoon, blurry.
```

---

### A6. Recolor: macacão de peça única (base vinho) 🟡

**Serve para:** trocar a cor de um **macacão/macaquinho de peça única** a partir de uma única foto base (aqui, base vinho). A IA identifica a cor pela imagem 2, sem você escrever o nome.
**Entradas:** imagem 1 = modelo de macacão vinho; imagem 2 = a peça na cor nova. **Só a imagem 2 muda a cada cor.**

**Ressalvas**
- A cortina laranja do fundo pode pegar tom da cor nova (`color spill`). Confira.
- Se a IA devolver o macacão ainda vinho, é cor atual e nova parecidas, ou a imagem 2 está com a cor pouco nítida. Nesse caso, use o A7 com o nome da cor.
- Se a base for outra cor, troque `wine red` pela cor atual.
- A "linha sob o busto" que aparecia na imagem **não era erro**: era uma dobra do tecido ou, no caso do conjunto, a barra real da blusa. Não "limpe" a base sem conferir com o vídeo do produto (seção 3.5.1).

```
Use image 1 as the base photo and image 2 as the color reference.

First, identify the exact color of the garment in image 2. Then recolor the one-piece romper that the woman wears in image 1, which is currently wine red, so that it becomes exactly that color. The romper must clearly change color: the whole garment, the top part with the straps and the short part, must now be fully and visibly the color seen in image 2, in every part of the piece, with no trace of the wine red left. This is the main and only change in image 1. Copy the exact shade, tone and saturation of the color from image 2.

Make the new color look like real dyed fabric: keep the same fabric texture, the same soft sheen, the same shadows, highlights, folds and seams of the romper in image 1, only with the new color, adapted naturally to the lighting of image 1.

The romper stays one single piece with exactly the same shape: the same racerback straps, the same neckline, the same fitted cut, the same short length and the same tight fit on the body. It does not become a dress, a skirt or a two-piece set.

Everything else in image 1 stays exactly the same: the same woman, the same body, the same pose, the same hair, the same skin tone, the same necklace and bracelet, the same white sneakers, the same fitting room, the same curtain, the same floor, the same lighting and the same camera angle.

Use image 2 ONLY for the color. Do not copy the model, the pose, the background, the shape or any detail from image 2.

Avoid: keeping the wine red color, wine red still visible on the garment, partial color change, same color as before, wrong shade, copying the pose or the body from image 2, changing the pose, changing the body, changing the garment shape, turning into a dress, adding a skirt, changing the straps, changing the length, recoloring the shoes or the accessories, color spill on the skin, color spill on the curtain or the walls, face visible, extra fingers, text, watermark, blurry.
```

---

### A7. Recolor genérico (qualquer peça) 🟡

**Serve para:** trocar só a cor de **qualquer peça** em qualquer foto base. Duas versões: **A** (pelo nome ou código da cor) e **B** (pela foto da peça na cor nova, mais fiel).
**Qual usar:** prefira o **B** com a foto real da peça. O A depende da IA interpretar o nome da cor.

**Ressalvas**
- **A cor tem que ser a real.** No TikTok Shop, vídeo com cor diferente da entregue pode gerar reclamação. No A, mande também o código hexadecimal (`vinho` e `bordô` mudam de IA para IA).
- **O primeiro teste da troca de cor não mudava nada** (saía a mesma cor): o prompt precisa abrir com a mudança de cor como instrução principal, e não como uma frase solta atrás das travas. O B resolveu isso ao mandar a IA identificar a cor da imagem 2.
- Trocar preto por bege (e o contrário) é onde a IA mais perde textura e brilho.
- **Estampa:** troque só a cor dominante e acrescente `keep the print pattern exactly as it is`.

**A) Pela cor (nome ou código).** Troque `[PEÇA]` (por exemplo, `the top`, `the shorts`, `the whole outfit`) e `[COR]` (por exemplo, `burgundy red, hex #7B1E2B`).

```
Edit the photo: change ONLY the color of [PEÇA] to [COR]. Keep everything else in the photo exactly the same: the same woman, the same body, the same pose, the same hair, the same skin tone, the same accessories, the same shoes, the same fitting room, the same background, the same lighting and the same camera angle.

COLOR CHANGE ONLY: recolor the garment while keeping its original fabric texture, knit or weave, sheen, transparency, shadows, highlights, folds, wrinkles, seams, stitching, cut, length, fit and every detail exactly as they are. The new color must look like the real dyed fabric, with the same light and shade variation as the original, not a flat paint or filter. The new color must be the true, accurate shade of [COR], not lighter, darker, more saturated or more faded. No color spill or reflection on the skin, the background or other clothes.

Do not change the garment type, the shape, the length or any detail. Do not change the body. Do not recolor any other piece of clothing, the skin, the hair, the shoes, the jewelry or the background.

Photorealistic, same image quality, resolution and lighting as the original photo.

Avoid: changing the pose, changing the body, changing the garment shape, changing the length, changing the fabric texture, flat paint look, wrong color shade, oversaturated color, color spill on the skin, recoloring other items, changing the background, changing the shoes, changing the accessories, face visible, extra fingers, distorted hands, text, watermark, cartoon, blurry.
```

**B) Pela foto da peça na cor nova.** Imagem 1 = foto base; imagem 2 = peça na cor nova. Troque `[PEÇA]`.

```
Use image 1 as the base photo and image 2 as the color reference. Edit image 1: change ONLY the color of [PEÇA] to match exactly the color of the same garment in image 2. Keep everything else in image 1 exactly the same: the same woman, the same body, the same pose, the same hair, the same skin tone, the same accessories, the same shoes, the same fitting room, the same background, the same lighting and the same camera angle.

COLOR CHANGE ONLY: copy the exact shade, tone and saturation of the garment color from image 2, adapting it naturally to the lighting of image 1. Keep the garment's original fabric texture, knit or weave, sheen, transparency, shadows, highlights, folds, wrinkles, seams, stitching, cut, length, fit and every detail from image 1 exactly as they are. The new color must look like real dyed fabric, with the same light and shade variation as the original, not a flat paint or filter. No color spill or reflection on the skin, the background or other clothes.

Do not copy anything else from image 2: not the model, the pose, the background or the shape of the garment. Use image 2 only for the color. Do not change the garment type, the shape or the length. Do not recolor any other piece of clothing, the skin, the hair, the shoes, the jewelry or the background.

Photorealistic, same image quality, resolution and lighting as image 1.

Avoid: changing the pose, changing the body, changing the garment shape, changing the length, changing the fabric texture, flat paint look, wrong color shade, oversaturated color, color spill on the skin, recoloring other items, changing the background, changing the shoes, changing the accessories, face visible, extra fingers, distorted hands, text, watermark, cartoon, blurry.
```

---

## 5. Vídeos de provador (10 s, mirror selfie)

**Ordem de uso**
1. Use o **prompt longo** (B1 a B9), que é o principal.
2. Se for recusado, gere mais uma vez sem mudar nada.
3. Se recusar de novo, use o **curto de reserva**, com até 2.000 caracteres.

| Prompt longo | Reserva curta |
|---|---|
| B1 (peças de cima) | B12 |
| B2 (blusa de alcinha) | B11 |
| B3, B4, B5 (peças de baixo) | B10 |
| B6, B7, B8, B9 (conjunto, blusa + saia, peça única, cinta) | ainda não existe |

**Como usar em todos:** modo imagem para vídeo, com a **imagem base aprovada** como primeiro quadro. O mesmo prompt serve para todas as cores. Confira no resultado: as duas pernas, a cor igual à referência, a roupa sem mudar de forma e o rosto sempre atrás do celular.

### B1. Peças de cima (blusa, top, camiseta, jaqueta, colete) 🟡

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. Se recusar de novo, use o **B12** (curto, peças de cima).

**Serve para:** foco na parte de cima do look (decote, ombros, busto, cintura, barra).
**Ferramenta:** Kling / Veo.

**Ressalvas**
- O prompt não cita detalhes específicos (manga, bolso, zíper) de propósito: a regra `Only the elements that are visible in the reference image exist` cobre isso. **Não acrescente** nomes de detalhes que a peça não tem.
- Versão original (com a palavra "sleeves" no foco e no giro) **gerava manga em blusa de alcinha**. Para alcinha, use o B2.
- Se a mão do celular passar na roupa, acrescente o bloco `HAND LOCK` (seção 7).
- Se a IA insistir em mudar um detalhe, **reduza o movimento** (tire o giro para as costas) antes de aumentar o prompt.
- No Grok, esta versão não foi testada. Use as regras da seção 3.8.

```
Vertical 9:16 handheld smartphone video, mirror selfie in a fitting room, the woman's face is always hidden behind the phone she holds. Use the reference image as the first frame and keep EXACTLY the same woman, the same hair, the same outfit and the same fitting room throughout the whole video. Single continuous take, natural handheld camera with slight shake.

BODY LOCK: the woman's body must stay identical to the reference image in every frame: same height, same proportions, same bust, waist, hips and thighs, same skin tone, same hands and nails. Do not slim, enlarge, reshape, smooth or retouch the body in any way.

GARMENT FIDELITY LOCK: the clothing must be an exact copy of the reference image in every frame, as if it were the real product photo: same garment type, cut, color, shade, fabric texture, knit or weave, sheen, transparency, seams, stitching, print or pattern, neckline, shoulder and arm coverage, hem, length and fit. Only the elements that are visible in the reference image exist: the shoulders and arms must look exactly like the reference image in every frame, bare skin where it is bare, fabric or straps only where they are visible in the reference. Never add any element that is not in the reference image, such as sleeves, extra straps, collars, buttons, pockets, ruffles or layers. Do not redesign, simplify, smooth, recolor, add or remove any detail, texture or line of the garment. Do not change, replace, extend, shorten or restyle any piece of clothing, and do not add any garment.

The main focus of the video is the upper part of the outfit: the neckline, shoulders, bust, waist and the hem of the top, which stay the sharpest and best-lit part of the frame.

0-2s: the same framing as the reference image, she holds the pose with the phone in one hand.
2-4.5s: the camera slowly moves closer to the upper part, from the neck to the waist, she slowly runs her free hand along the neckline and the shoulder line, then smooths the fabric down over the bust and waist to show the fit and the texture of the top.
4.5-6.5s: the camera stays close and shows the upper part from a slight side angle, she lightly adjusts the neckline with one hand and then the hem, showing how the piece sits on the body.
6.5-8.5s: the camera pulls out to a framing from the chest to the hips, she turns to the side and slightly to the back showing the shoulders, the back of the top and the way it falls over the waist.
8.5-10s: she turns back to face the mirror, and the camera settles on the upper part of the outfit, steady, while she stands still.

Realistic UGC style, natural lighting from the reference image, natural fabric movement, authentic influencer try-on haul feel. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, subtitles, watermark, logo, distorted hands, extra fingers, body changing, body reshaping, slimmer or bigger body, different proportions, different skin tone, different person, different hair, outfit changing, clothing morphing, changing garment type, changing color, changing fabric texture, smoothing the texture, added sleeves, added straps, added collar, added details, missing details, changing neckline, changing shoulder coverage, changing length, different clothes, added clothing, mirror reflection duplicate, cartoon, CGI look, plastic skin, blurry, jump cut.
```

---

### B2. Blusa de alcinha (sem manga) ⚪

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. Se recusar de novo, use o **B11** (curto, blusa de alcinha).

**Serve para:** top/regata de **alça fina**. Corrige a manga inventada no giro.
**Ferramenta:** Kling / Veo (e Grok, trocando as palavras de corpo, veja as ressalvas).

**Ressalvas**
- **O que mudou em relação ao B1:** todas as menções a "sleeve" saíram; os gestos são na **alça, decote e barra**; os ombros e braços ficam nus em todos os frames; o giro é de **um quarto de volta para o lado, nunca para as costas** (as mangas aparecem quando a IA tem que inventar as costas); o `HAND LOCK` impede a mão do celular de tocar a roupa.
- No **Grok**, tire do `BODY LOCK` as palavras `bust, hips, thighs, skin tone`; o resto passa melhor.
- Troque a descrição da peça no `GARMENT FIDELITY LOCK` se não for camisole de alça fina.

```
Vertical 9:16 handheld smartphone video, mirror selfie in a fitting room, shot from the neck down, the woman's face is always hidden behind the phone she holds. Use the reference image as the first frame and keep EXACTLY the same woman, the same hair, the same outfit and the same fitting room throughout the whole video. Single continuous take, natural handheld camera with slight shake.

HAND LOCK, VERY IMPORTANT: she has two hands with two separate jobs for the whole video. Her PHONE HAND holds the phone in front of her face in every single frame, from the first second to the last, with the same grip, and it never lets go, never lowers, never moves to the clothes and never touches the garment. Her FREE HAND is the only hand that does every gesture in this video: touching the strap, the neckline, the fabric and the hem. Never swap the roles of the hands. She always has exactly two arms and two hands, never a third hand, never a duplicated hand, and the phone never floats or disappears from her hand.

BODY LOCK: the woman's body must stay identical to the reference image in every frame: same height, same proportions, same bust, waist, hips and thighs, same skin tone, same hands and nails. Do not slim, enlarge, reshape, smooth or retouch the body in any way.

GARMENT FIDELITY LOCK: the top is a strappy camisole held only by thin straps over the bare shoulders, exactly as in the reference image, and it is an exact copy of the reference image in every frame, as if it were the real product photo: same cut, color, shade, fabric texture, seams, neckline, thin straps, hem, length and fit. Her shoulders and both arms stay completely bare in every frame, from the first frame to the last, with no fabric on her arms and no cover over her shoulders. Only the elements visible in the reference image exist: nothing is added, nothing is removed, nothing is redrawn, recolored or restyled, and no new piece of clothing appears.

The main focus of the video is the strappy top: the thin straps, the neckline, the bust, the waist and the hem of the top, which stay the sharpest and best-lit part of the frame.

0-3s: close framing from the neck to the waist, the phone hand keeps holding the phone in front of her face, and with her FREE hand only she lightly touches one thin strap at the shoulder, then slowly runs her fingers along the neckline, then smooths the fabric down over the bust and waist to show the fit and the texture of the top.
3-5s: the camera stays close and shows the upper part from a slight side angle, the phone hand stays still holding the phone, and with her FREE hand only she lightly adjusts one thin strap and then touches the hem, showing how the piece sits on the body, with the shoulders and arms bare.
5-7.5s: she steps back and the camera pulls out to a framing from the chest to the hips, the phone hand still holding the phone in front of her face, then she makes a gentle quarter turn to the side, never to the back, showing the thin straps on the bare shoulder and the way the top falls over the waist from the side, with her free hand resting naturally at her side or lightly on her hip.
7.5-10s: she turns back to face the mirror, the phone hand still holding the phone, and the camera settles on the upper part of the outfit, steady, while she stands still with the free hand relaxed.

Realistic UGC style, natural lighting from the reference image, natural fabric movement, authentic influencer try-on haul feel. Audio: soft fitting room ambience only, no speech, no music.

Avoid: fabric on the arms, covered arms, covered shoulders, thick straps, wide straps, new pieces of clothing, a jacket or a cover-up appearing, the phone hand touching the clothes, the phone hand leaving the phone, putting the phone down, dropping the phone, lowering the phone, switching the phone to the other hand, both hands touching the garment, the phone floating, the phone disappearing, a third hand, extra arm, duplicated hand, face visible, text, captions, subtitles, watermark, logo, distorted hands, extra fingers, body changing, body reshaping, slimmer or bigger body, different proportions, different skin tone, different person, different hair, outfit changing, clothing morphing, changing garment type, changing color, changing fabric texture, smoothing the texture, missing or added stitching, seams, print or details, changing neckline, changing length, different clothes, added clothing, turning fully to the back, mirror reflection duplicate, cartoon, CGI look, plastic skin, blurry, jump cut.
```

---

### B3. Peças de baixo (versão Kling / Veo) 🟡

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. Se recusar de novo, use o **B10** (curto, peças de baixo, por categoria).

**Serve para:** foco na parte de baixo (calça, saia, short, legging): cós, quadril, coxa, comprimento, barra.
**Ferramenta:** Kling / Veo.

**Ressalvas**
- **No Grok este prompt é recusado** (descreve quadril e coxa, giro para as costas, close). Para o Grok, use o **B4**.
- O prompt não cita bolsos, passantes ou zíperes de propósito (a IA adiciona o que é citado).
- Se a peça for justa e a IA inventar saia balançando, use o B8 (peça única) ou tire o passo final.

```
Vertical 9:16 handheld smartphone video, mirror selfie in a fitting room, the woman's face is always hidden behind the phone she holds. Use the reference image as the first frame and keep EXACTLY the same woman, the same hair, the same outfit and the same fitting room throughout the whole video. Single continuous take, natural handheld camera with slight shake.

BODY LOCK: the woman's body must stay identical to the reference image in every frame: same height, same proportions, same waist, hips, thighs and legs, same skin tone, same hands and nails. Do not slim, enlarge, reshape, smooth or retouch the body in any way.

GARMENT FIDELITY LOCK: the clothing must be an exact copy of the reference image in every frame, as if it were the real product photo: same garment type, cut, color, shade, fabric texture, knit or weave, sheen, transparency, seams, stitching, print or pattern, waistband, hem, length and fit. Only the elements that are visible in the reference image exist. Never add any element that is not in the reference image, such as pockets, belt loops, buttons, zippers, slits, ruffles or layers. Do not redesign, simplify, smooth, recolor, add or remove any detail, texture or line of the garment. Do not change, replace, extend, shorten or restyle any piece of clothing, and do not add any garment.

The main focus of the video is the lower part of the outfit: the pants, skirt or shorts, the waistband, the hips, the thighs, the legs and the hem, which stay the sharpest and best-lit part of the frame.

0-2s: the same framing as the reference image, she holds the pose with the phone in one hand.
2-4.5s: the camera slowly moves closer and low, to a framing from the waist to the knees, she slowly runs her free hand along the waistband and then smooths it down over the hips and thighs to show the fit and the fabric of the bottom piece.
4.5-6.5s: the camera stays low and close and shows the lower part from a slight side angle, she lightly adjusts the waistband with one hand, showing how the piece sits on the hips and holds its shape.
6.5-8.5s: the camera pulls out to a full-length shot from the waist to the feet, the lower part still the clear focus, she turns to the side and slightly to the back showing the profile of the hips, thighs and the way the piece falls down to the hem.
8.5-10s: she turns back to face the mirror, takes one small step so the piece moves naturally, then the camera settles on the lower part of the outfit, steady, and she stands still.

Realistic UGC style, natural lighting from the reference image, natural fabric movement, authentic influencer try-on haul feel. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, subtitles, watermark, logo, distorted hands, extra fingers, body changing, body reshaping, slimmer or bigger body, different proportions, different skin tone, different person, different hair, outfit changing, clothing morphing, changing garment type, changing color, changing fabric texture, smoothing the texture, added pockets, added belt loops, added details, missing details, changing waistband, changing hem, shortening or lengthening the piece, different clothes, added clothing, mirror reflection duplicate, cartoon, CGI look, plastic skin, blurry, jump cut.
```

---

### B4. Peça de baixo no Grok (versão aprovada na legging) ✅

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. Se recusar de novo, use o **B10** (curto, peças de baixo, por categoria).

**Serve para:** legging e peças justas **no Grok**, com a peça inteira (cós ao tornozelo), um passo de aproximação do espelho para mostrar textura e giro de frente.
**Ferramenta:** Grok Imagine (imagem para vídeo).
**Entradas:** a imagem base aprovada da modelo.

**Histórico (por que é assim):** o prompt recusado falava de quadril e coxa. O que passou foi tratar o prompt como demonstração de produto (bloco `PURPOSE`), falar só de cós, tecido, costura e barra, manter a câmera em corpo inteiro e aproximar por **um passo físico da modelo** em direção ao espelho. O `PHONE LOCK` e o passo foram testados separadamente e passaram.

**Ressalvas**
- **A imagem pode ser recusada mesmo com o texto certo** (legging escura e justa, pose de lado). Veja a seção 3.8.
- A descrição no `OUTFIT LOCK` (white top, dark brown leggings, ribbed) é a da peça testada. **Troque pela sua peça.**
- Se ela ficar de lado o vídeo todo (a foto de referência é de lado), reforce o giro: `with both shoulders and both feet pointing directly at the mirror` e segure a pose de frente por cerca de 2 segundos.
- **Se a IA focar só na coxa**, a causa é a câmera entrando no meio da peça ou o gesto perto do joelho. Mantenha o enquadramento com a legging até perto dos tênis, como está.
- **Variação leve (se a recusa persistir):** tire o passo grande e o giro de frente. Troque o trecho de 4-6.5s por `she takes one small step toward the mirror, so the reflection gets a little closer, but the leggings and the sneakers stay in the frame, and then she steps back to the first position`, e o de 6.5-8.5s por `she gently shifts her weight from one foot to the other, so the fabric of the whole leggings moves naturally down to the hem at the ankle`. Essa versão leve foi a que passou nos testes de bissecção.

```
PURPOSE: this is a clothing store product demonstration video for an online store and a TikTok Shop listing, showing how a garment looks and fits in a fitting room. It is standard fashion e-commerce content with a fully clothed model, filmed in a regular store fitting room, and it is only used to present the clothing product to customers.

Vertical 9:16 handheld smartphone video, 10 seconds, mirror selfie in a fitting room. Use the reference image as the first frame and keep EXACTLY the same woman, the same hair, the same outfit, the same sneakers, the same fitting room and the same framing. The full outfit stays visible from the head to the sneakers at the start and at the end of the video, and the framing changes only because she steps closer to the mirror or steps back. Single continuous take, natural handheld camera with a very slight shake, no cuts. Her face is always hidden behind the phone.

HAND LOCK: her phone hand holds the phone in front of her face in every frame, with the same grip, and never lets go and never touches the clothes. Her other hand is the only hand that does the gestures. She always has exactly two arms and two hands, never a third hand, and the phone never floats or disappears.

PHONE LOCK: in every frame the phone is clearly visible in her phone hand, held in front of her face with the same grip, exactly as in the reference image. The phone never leaves the frame and never lowers.

OUTFIT LOCK: the outfit is an exact copy of the reference image in every frame, as if it were the real product photo: the same white top, the same long dark brown leggings with the same ribbed fabric texture, the same high waistband, the same side seams, the same length down to the ankles, the same colors and the same fit. Nothing is changed, recolored, added, removed or restyled.

THE PRODUCT BEING PRESENTED IS THE LEGGINGS, SHOWN AS A WHOLE GARMENT: the video shows the entire leggings from the waistband down to the hem at the ankle. The attention is spread evenly along the whole piece, never concentrated on one area. Their color, their ribbed fabric texture, their waistband, their side seams, their length and their hem stay sharp, well-lit and clearly visible. The top stays in the frame but is not the focus.

0-2s: she stays still in the same pose and the same full-body framing as the reference image, the entire leggings visible from the waistband to the hem.
2-4s: with her free hand only she lightly touches the high waistband and then lets her hand rest, showing the waistband and the ribbed fabric.
4-6.5s: she takes a larger step toward the mirror, so the reflection gets noticeably closer and the framing tightens, and she holds there for about two seconds so the ribbed texture, the color and the seams of the leggings are clearly visible up close, with the phone still in front of her face. The waistband stays in the frame, and the framing is wide enough to include the leggings down toward the sneakers, not only the upper part of the legs. Then she steps back.
6.5-8.5s: she slowly turns her body to face the mirror straight on, so the front of the leggings is clearly visible from the waistband to the hem, the phone hand still holding the phone in front of her face, and the hem and the sneakers are clearly visible.
8.5-10s: she slowly turns back to the first side pose, the camera settles, steady, and she stands still with her free hand relaxed, the entire leggings clearly visible from the waistband to the hem.

Realistic UGC style, natural lighting from the reference image, authentic clothing store try-on video. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, watermark, logo, the phone hand touching the clothes, the phone hand leaving the phone, dropping the phone, a third hand, distorted hands, extra fingers, changing the outfit, clothing morphing, changing the color, changing the fabric texture, smoothing the ribbed texture, changing the waistband, changing the length of the leggings, different clothes, added clothing, digital zoom, framing only the upper legs, framing only the thighs, cropping the waistband, mirror reflection duplicate, cartoon, blurry, jump cut.
```

---

### B5. Short no Grok (adaptação do B4) 🟡

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. Se recusar de novo, use o **B10** (jeans: B10.1; short de academia: B10.3).

**Serve para:** short no Grok, com a peça inteira (cós à barra).
**Resultado dos testes:** **o short marrom passou; o short preto foi recusado** com o mesmo texto. O motivo mais provável é a **imagem** (short escuro e justo, mais pele aparecendo), não o texto.

**Ressalvas**
- Preencha os colchetes com a descrição da sua peça.
- Se for recusado, gere uma segunda vez; depois, troque a imagem base (modelo mais de frente, enquadramento mais aberto, peça por cima na parte de cima) ou use Kling/Veo.
- Versão mais leve: tire o passo de aproximação e o giro de frente (veja a variação leve do B4).
- O comprimento é travado (`never get longer or shorter`) porque o short mudava de tamanho.

```
PURPOSE: this is a clothing store product demonstration video for an online store and a TikTok Shop listing, showing how a garment looks and fits in a fitting room. It is standard fashion e-commerce content with a fully clothed model, filmed in a regular store fitting room, and it is only used to present the clothing product to customers.

Vertical 9:16 handheld smartphone video, 10 seconds, mirror selfie in a fitting room. Use the reference image as the first frame and keep EXACTLY the same woman, the same hair, the same outfit, the same sneakers, the same fitting room and the same framing. The full outfit stays visible from the head to the sneakers at the start and at the end of the video, and the framing changes only because she steps closer to the mirror or steps back. Single continuous take, natural handheld camera with a very slight shake, no cuts. Her face is always hidden behind the phone.

HAND LOCK: her phone hand holds the phone in front of her face in every frame, with the same grip, and never lets go and never touches the clothes. Her other hand is the only hand that does the gestures. She always has exactly two arms and two hands, never a third hand, and the phone never floats or disappears.

PHONE LOCK: in every frame the phone is clearly visible in her phone hand, held in front of her face with the same grip, exactly as in the reference image. The phone never leaves the frame and never lowers.

OUTFIT LOCK: the outfit is an exact copy of the reference image in every frame, as if it were the real product photo: the same [COR E TIPO DA BLUSA], the same [COR] [TECIDO: liso, canelado, jeans...] shorts, the same [cós alto / cós baixo] waistband, the same hem length exactly as in the reference image, the same colors and the same fit. Nothing is changed, recolored, added, removed or restyled, and the shorts never get longer or shorter.

THE PRODUCT BEING PRESENTED IS THE SHORTS, SHOWN AS A WHOLE GARMENT: the video shows the entire shorts from the waistband down to the hem. The attention is spread evenly along the whole piece, never concentrated on one area. Their color, their fabric texture, their waistband, their seams, their length and their hem stay sharp, well-lit and clearly visible. The top stays in the frame but is not the focus.

0-2s: she stays still in the same pose and the same full-body framing as the reference image, the entire shorts visible from the waistband to the hem.
2-4s: with her free hand only she lightly touches the waistband of the shorts and then lets her hand rest, showing the waistband and the fabric.
4-6.5s: she takes a larger step toward the mirror, so the reflection gets noticeably closer and the framing tightens, and she holds there for about two seconds so the fabric texture, the color and the seams of the shorts are clearly visible up close, with the phone still in front of her face. The waistband stays in the frame, and the framing is wide enough to include the shorts down to the hem and the sneakers, not only the upper part. Then she steps back.
6.5-8.5s: she slowly turns her whole body to face the mirror straight on, with both shoulders and both feet pointing directly at the mirror, so the front of the shorts is clearly visible from the waistband to the hem, the phone hand still holding the phone in front of her face, and the sneakers are clearly visible.
8.5-10s: she slowly turns back to the first pose, the camera settles, steady, and she stands still with her free hand relaxed, the entire shorts clearly visible from the waistband to the hem.

Realistic UGC style, natural lighting from the reference image, authentic clothing store try-on video. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, watermark, logo, the phone hand touching the clothes, the phone hand leaving the phone, dropping the phone, a third hand, distorted hands, extra fingers, changing the outfit, clothing morphing, changing the color, changing the fabric texture, changing the waistband, changing the length of the shorts, longer shorts, shorter shorts, different clothes, added clothing, digital zoom, framing only the upper part, cropping the waistband, mirror reflection duplicate, cartoon, blurry, jump cut.
```

---

### B6. Conjunto blusa + short (10 s) ⚪

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. **Ainda não existe versão curta deste prompt**; ela precisa ser criada.

**Serve para:** mostrar que é um **conjunto de duas peças** (blusa longa por cima do short), as duas visíveis e nítidas, corpo inteiro.
**Ferramenta:** Kling / Veo. Mesmo prompt para todas as cores.

**Ressalvas**
- O "puxar a barra" é pequeno de propósito. Se a IA levantar a blusa demais ou deformar o tecido, troque `pinches the hem and gently pulls` por `lightly lifts the hem with two fingers`.
- O giro vai só até o perfil: as costas da peça não aparecem na foto, e a IA as inventaria. Se tiver foto das costas, dá para fazer a versão com giro completo.
- Tecido **liso e fosco**. Se o produto for canelado, troque as menções.
- O prompt cita quadril e glúteo no `BODY LOCK` e no giro: **não use no Grok** sem trocar para as palavras neutras (seção 3.8).

```
Vertical 9:16 handheld smartphone video, 10 seconds, mirror selfie in a fitting room, full body visible from the head to the sneakers during the whole video. The woman's face is always hidden behind the phone she holds. Use the reference image as the first frame and keep EXACTLY the same woman, the same body, the same hair, the same outfit, the same sneakers and the same fitting room throughout the whole video. Single continuous take, natural handheld camera with slight shake, no cuts.

BODY LOCK: her body stays identical to the reference image in every frame: the same full bust, the same narrow curved waist, the same wide hips, the same large, full, rounded glutes, the same thick muscular thighs, the same strong legs, the same arms, the same skin tone and the same height. Do not slim, flatten, shrink, lengthen or reshape her body in any way. She has exactly two legs, with no third leg, no extra thigh and no ghost limb.

OUTFIT LOCK: the outfit is an exact copy of the reference image in every frame: the same color, the same smooth matte stretch fabric with no ribs and no texture, the same two separate pieces. The first piece is a long sleeveless halter-neck top that covers her stomach and falls to her hips. The second piece is a pair of high-waisted fitted shorts, with the hem of the top falling slightly over the waistband of the shorts. Nothing is added, removed, redrawn, recolored, tucked in or restyled. The top never turns into a dress, the shorts never change length or tightness, and the outfit never looks like a romper or a one-piece.

The goal of the video is to clearly show that this outfit is TWO pieces, a top and a pair of shorts, both visible and sharp in the full-body shot.

0-1.5s: she stays still in the same pose and the same framing as the reference image, the full outfit visible.
1.5-4s: with her free hand she pinches the hem of the top and gently pulls it slightly outward and up, only a few centimeters, so the waistband of the shorts under it becomes visible, showing that the top is a separate blouse worn over the shorts, then she lets the hem fall back softly over the waistband. No bare skin or navel is visible, because the high waistband stays in place.
4-6.5s: she runs her free hand down over her hip and thigh, smoothing the fabric of the shorts, showing the fit, the waistband and the length of the shorts at the upper thigh, while the camera stays at a full-body distance and moves in only very slightly.
6.5-8.5s: she turns slowly to show her profile, never fully to the back, so the shape of the top and the fit of the shorts over her hips and glutes are visible from the side, her face always behind the phone, the outfit exactly as in the reference.
8.5-10s: she turns back to the mirror in the same pose as the first frame, the camera settles on the full body, steady, and she stands still.

Realistic UGC style, natural lighting from the reference image, natural fabric movement, authentic influencer try-on haul feel. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, subtitles, watermark, logo, distorted hands, extra fingers, third leg, extra leg, extra thigh, ghost limb, changing the body, slimmer body, thinner thighs, thinner legs, smaller glutes, smaller bust, thinner waist, changing the outfit, clothing morphing, the top turning into a dress, the outfit looking like a romper or one-piece, top tucked into the shorts, lifting the top high, bare belly, visible navel, exposed skin between the top and the shorts, changing the color, changing the fabric texture, ribbed texture, changing the length of the shorts, loose shorts, fully turning the back, cropping the feet, close-up framing, zoom, different person, different hair, mirror reflection duplicate, cartoon, CGI look, plastic skin, blurry, jump cut.
```

---

### B7. Blusa de alcinha + saia (foco na blusa) ⚪

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. **Ainda não existe versão curta deste prompt**; ela precisa ser criada.

**Serve para:** quando a **blusa de alcinha é o produto** e a saia é só complemento. Mostra a blusa em primeiro plano e a barra por cima do cós da saia (para não parecer vestido).
**Ferramenta:** Kling / Veo.
**Pré-requisito:** a imagem base precisa ter **duas cores diferentes** (A3 ou A4). Se a imagem sair tom sobre tom, corrija a imagem antes: o vídeo herda o erro.

**Ressalvas**
- O giro vai só até o perfil, pelos mesmos motivos do B6.
- O prompt cita quadril, coxa e glúteo no `BODY LOCK`: **no Grok, troque por palavras neutras** (seção 3.8).
- Troque as cores (`black`, `navy blue`) conforme a peça.
- Se a mão do celular passar na roupa, acrescente o `HAND LOCK` (seção 7).

```
Vertical 9:16 handheld smartphone video, 10 seconds, mirror selfie in a fitting room, full body visible from the head to the sneakers during the whole video. The woman's face is always hidden behind the phone she holds. Use the reference image as the first frame and keep EXACTLY the same woman, the same body, the same hair, the same outfit, the same sneakers and the same fitting room throughout the whole video. Single continuous take, natural handheld camera with slight shake, no cuts.

THE STAR OF THE VIDEO IS THE TOP: the black strappy camisole top is the product being sold, so it must be the sharpest, best-lit and most noticeable element in every frame. The skirt is only a complement and stays in the background of the attention.

BODY LOCK: her body stays identical to the reference image in every frame: the same full bust, the same narrow curved waist, the same wide hips, the same large, full, rounded glutes, the same thick muscular thighs, the same strong legs, the same arms, the same skin tone and the same height. Do not slim, flatten, shrink, lengthen or reshape her body in any way. She has exactly two legs, with no third leg, no extra thigh and no ghost limb.

OUTFIT LOCK: the outfit is an exact copy of the reference image in every frame, with the same colors, the same fabrics and the same two separate pieces. The first piece is the black camisole top with very thin spaghetti straps, fitted to her bust and waist, smooth matte fabric, bare shoulders and arms. The second piece is the navy blue skirt with its wide waistband. The straight hem of the top falls slightly over the waistband of the skirt, so the top is clearly in front. The top stays black and the skirt stays navy blue in every frame, never the same color, never merging into one surface. Nothing is added, removed, redrawn, recolored, tucked in or restyled. The outfit never turns into a dress or a one-piece, the straps never get thicker, and the top never gains sleeves or any new detail.

The goal of the video is to clearly show that the top is a separate strappy blouse worn over the skirt, with the top as the focus.

0-1.5s: she stays still in the same pose and the same framing as the reference image, the full outfit visible, the black top clearly in front of the navy skirt.
1.5-4s: with her free hand she lightly touches one thin strap at her shoulder and then gently runs her fingers along the neckline of the top, showing the strappy top and its fabric, then she pinches the hem of the top and lifts it only a few centimeters, so the waistband of the skirt under it is briefly visible, proving the top is a separate blouse over the skirt, then she lets the hem fall back softly over the waistband.
4-6.5s: she runs her free hand down her bust and waist over the fabric of the top, smoothing it, showing how it fits and hugs her body, while the camera stays at a full-body distance and moves in only very slightly.
6.5-8.5s: she turns slowly to show her profile, never fully to the back, so the shape of the top and its straps are visible from the side, with her face always behind the phone and the outfit exactly as in the reference.
8.5-10s: she turns back to the mirror in the same pose as the first frame, the camera settles on the full body, steady, and she stands still, the black top clearly visible over the navy skirt.

Realistic UGC style, natural lighting from the reference image, natural fabric movement, authentic influencer try-on haul feel. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, subtitles, watermark, logo, distorted hands, extra fingers, third leg, extra leg, extra thigh, ghost limb, changing the body, slimmer body, thinner thighs, thinner legs, smaller glutes, smaller bust, thinner waist, changing the outfit, clothing morphing, the outfit looking like a dress or one-piece, the top and skirt in the same color, tone-on-tone outfit, the top turning navy, the skirt turning black, top tucked into the skirt, hem aligned with no overlap, hidden waistband, thick straps, adding sleeves, adding new details to the top, lifting the top high, bare belly, visible navel, focusing on the skirt, close-up on the skirt, changing the color, changing the fabric texture, changing the length of the skirt, fully turning the back, cropping the feet, close-up framing, zoom, different person, different hair, mirror reflection duplicate, cartoon, CGI look, plastic skin, blurry, jump cut.
```

---

### B8. Peça única (macacão, macaquinho, vestido, body, jardineira) ⚪

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. **Ainda não existe versão curta deste prompt**; ela precisa ser criada.

**Serve para:** roupas de **peça única**. Evita a IA dividir a peça em "blusa + saia" ou transformar um macacão curto em vestido rodado.
**Ferramenta:** Kling / Veo.
**Quando NÃO usar:** conjuntos de duas peças de verdade (use o B6).

**Ressalvas**
- A trava de silhueta (`the parts that fit tightly stay tight, the parts that are loose stay loose`) funciona para qualquer peça, sem descrevê-la.
- Se for um vestido de verdade (saia solta), a trava funciona do mesmo jeito: o que é solto fica solto, na mesma altura.
- Sem passo final e sem a frase "natural fabric movement": os dois davam à IA o motivo para criar uma saia.

```
Vertical 9:16 handheld smartphone video, mirror selfie in a fitting room, the woman's face is always hidden behind the phone she holds. Use the reference image as the first frame and keep EXACTLY the same woman, the same hair, the same outfit, the same shoes and the same fitting room throughout the whole video. Single continuous take, natural handheld camera with slight shake.

BODY LOCK: the woman's body must stay identical to the reference image in every frame: same height, same proportions, same bust, waist, hips, thighs and legs, same skin tone, same hands and nails. Do not slim, enlarge, reshape, smooth or retouch the body in any way.

GARMENT FIDELITY LOCK: the outfit is ONE SINGLE continuous piece of clothing, exactly as in the reference image, and it must stay one single piece in every frame. Never split it into a top and a bottom, never add a waist seam, a waistband, a skirt, a ruffle, a flare, a belt or any other piece. The silhouette must stay exactly the same as in the reference image in every frame: the parts that fit the body tightly stay tight against the body, and the parts that are loose stay loose, with the same length, the same leg or hem opening and the same fit. It never flares, widens, gathers, lengthens, shortens or turns into a different type of garment. Same color, shade, fabric texture, knit or weave, sheen, transparency, seams, stitching, neckline, straps, shoulder and arm coverage as in the reference image. Only the elements that are visible in the reference image exist. Never add any element that is not in the reference image. Do not redesign, simplify, smooth, recolor, add or remove any detail, texture or line of the garment. Do not add any other garment.

The main focus of the video is the complete outfit as one single piece, sharp and well-lit, with its fit on the body always clear.

0-2s: the same framing as the reference image, she holds the pose with the phone in one hand.
2-4.5s: the camera slowly moves closer to a framing from the chest to the knees, she slowly runs her free hand along the neckline and the strap, then down the torso, the waist and the hips in one continuous movement, showing the fabric and the fit of the garment.
4.5-6.5s: the camera shows the garment from a slight side angle, she lightly smooths the fabric over the hips with one hand, showing how the piece hugs the body and keeps its shape.
6.5-8.5s: the camera pulls out to a full-length shot, the whole outfit in view, she turns slowly to the side and slightly to the back showing the profile and the back of the garment and the way it fits.
8.5-10s: she turns back to face the mirror, the camera settles on the full outfit, steady, and she stands still.

Realistic UGC style, natural lighting from the reference image, authentic influencer try-on haul feel. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, subtitles, watermark, logo, distorted hands, extra fingers, body changing, body reshaping, slimmer or bigger body, different proportions, different skin tone, different person, different hair, outfit changing, clothing morphing, changing garment type, turning into a dress, adding a skirt, flared skirt, ruffle, pleats, two-piece set, splitting the outfit into top and bottom, added waist seam, added waistband, changing the silhouette, loosening the fit, changing the hem or leg opening, changing length, changing color, changing fabric texture, added details, missing details, different clothes, added clothing, different shoes, mirror reflection duplicate, cartoon, CGI look, plastic skin, blurry, jump cut.
```

---

### B9. Cinta modeladora 🟡

> ⚠️ **Prompt longo (mais de 2.000 caracteres): pode ser recusado.** Se for recusado, gere mais uma vez. **Ainda não existe versão curta deste prompt**; ela precisa ser criada.

**Serve para:** cinta que afina a cintura, com ênfase na cintura e sem exagerar o efeito.
**Ferramenta:** Kling / Veo.

**Ressalvas**
- **A IA trocou a cinta uma vez** (fez uma peça mais baixa, mais curta, com fecho de uma coluna só e painéis inventados). A correção foi: o vídeo começa 2 s **no mesmo enquadramento da foto**, e a `SHAPING GARMENT LOCK` trava altura, largura, colunas de ganchos e painéis.
- **`do not make the waist thinner`:** a IA afina a cintura sozinha, e isso vira promessa de resultado que a peça não entrega (risco no TikTok Shop). A cintura do vídeo tem que ser a da foto.
- A mão só repousa na peça (não puxa nem levanta a borda: a IA deforma quando a mão mexe na borda).
- O giro para o perfil mostra o lado da cinta. As costas só aparecem se a peça tiver fecho que **apareça na foto de referência**.
- Use foto de corpo inteiro, nítida, com a cinta bem visível e sem blur nas bordas.
- Confira a **altura da cinta** (da linha logo abaixo do busto até o quadril, se for cinta alta): foi o que mais mudou no erro original.

```
Vertical 9:16 handheld smartphone video, mirror selfie in a fitting room, the woman's face is always hidden behind the phone she holds. Use the reference image as the first frame, with the exact same framing, the same pose, the same woman, the same hair, the same outfit, the same shoes and the same fitting room, and keep them identical throughout the whole video. Single continuous take, natural handheld camera with slight shake.

BODY LOCK: the woman's body must stay identical to the reference image in every frame: same height, same proportions, same bust, waist, belly, hips and thighs, same skin tone, same hands and nails. The waist must keep exactly the same shape and width as in the reference image in every frame: do not make the waist thinner, do not exaggerate any slimming or hourglass effect, do not reshape, smooth or retouch the body in any way.

GARMENT FIDELITY LOCK: every piece of clothing must be an exact copy of the reference image in every frame, as if it were the real product photo: the shaping garment, the top and the pants, with the same type, cut, color, shade, fabric texture, knit or weave, seams, stitching, straps and fit. Only the elements that are visible in the reference image exist. Never add, remove or redraw any element.

SHAPING GARMENT LOCK: the shaping garment around the waist must keep exactly the same height, so the top edge and the bottom edge stay at the same points of the body as in the reference image, the same position at the waist, the same width, the same number of vertical columns of hooks, the same closure panel, the same side panels and the same texture. It never becomes shorter, lower, higher, narrower or wider, and the whole piece from its top edge to its bottom edge stays visible whenever the camera is close. The top and the pants stay exactly the same, with the same straps, the same length and the same waistband.

The main focus of the video is the shaping garment at the waist, sharp and well-lit.

0-2s: the same framing as the reference image, she holds the pose, with the phone in one hand, and the other hand relaxed at her side, off the garment.
2-5s: the camera very slowly moves closer to the torso, from the chest to the thighs, keeping the whole shaping garment in view from its top edge to its bottom edge, so the hooks, the panels and the fabric texture are clearly visible.
5-7.5s: she turns slowly to the side and slightly to the back, showing the profile of the waist and the back of the piece, the garment staying at the same position on her body, never rolling or sliding.
7.5-10s: she turns back to face the mirror, the camera slowly pulls back to the reference framing, and she stands still.

Realistic UGC style, natural lighting from the reference image, natural fabric movement, authentic influencer try-on haul feel. Audio: soft fitting room ambience only, no speech, no music.

Avoid: face visible, text, captions, subtitles, watermark, logo, distorted hands, extra fingers, hand covering the garment, body changing, body reshaping, thinner waist, exaggerated hourglass, different proportions, different skin tone, different person, different hair, outfit changing, clothing morphing, changing garment type, changing color, changing fabric texture, shorter piece, lower piece, narrower piece, changing the number of hooks, changing the closure, added hooks, added perforated panels, added details, missing details, changing the top, changing the straps, cropped top, changing the pants, different shoes, mirror reflection duplicate, cartoon, CGI look, plastic skin, blurry, jump cut.
```

> A versão final da cinta (acima) é a que corrige o erro. A primeira versão (com close no primeiro segundo e `shaping garment` descrita de forma geral) é a que deve ser descartada.

---

### B10. Vídeo: peças de baixo por categoria (versão curta, até 2.000 caracteres)

**Reserva curta dos prompts B3, B4 e B5.** Cada bloco é o texto que passou no Grok, com a trava da mão reforçada (celular sempre na mesma mão, só a outra toca na roupa, nunca as duas) e pequenos cortes de palavras para caber em 2.000 caracteres. A cena é a mesma.

| Bloco | Categoria | Status |
|---|---|---|
| B10 | Base (qualquer peça de baixo) | 🟡 o texto de origem passa; a nova trava ainda não foi testada |
| B10.1 | Jeans (calça e short jeans) | ⚪ |
| B10.2 | Legging (calça colada) | ⚪ este bloco; o texto de origem passou em legging |
| B10.3 | Short colado de academia | ⚪ |

**Como usar:** a imagem de referência é o primeiro quadro; copie um bloco inteiro. Se for recusado, gere de novo antes de mudar o texto.

**Erros já vistos no texto de origem:** às vezes ela solta o celular e usa as duas mãos na roupa (é o que a trava reforçada tenta evitar) e, no giro final, o corpo pode girar 360°.

**Regra de ajuste:** manter a lógica da cena (câmera, gestos, tempos e giro) e mudar só o trecho com problema. Uma versão que trocou gestos e movimentos foi descartada porque ficou ruim.

#### B10. Base 🟡

```
Vertical 9:16 handheld mirror selfie video in a fitting room, one continuous take, slight natural shake. Use the reference image as first frame; keep EXACTLY the same woman, hair, outfit and room. Face always hidden behind the phone.

HAND LOCK: one hand holds the phone up in front of her face from first to last frame and stays there, never lowers or moves to the clothes or body. Only the other hand touches the clothes, alone. Both hands are never on the clothes at the same time.

BODY LOCK: body identical to the reference in every frame: same height, proportions, waist, hips, thighs, legs, skin tone, hands. No slimming, enlarging or retouching.

GARMENT LOCK: clothing is an exact copy of the reference: same type, cut, color, fabric texture, sheen, seams, print, waistband, hem, length and fit. Only visible elements exist: add or remove no detail or garment.

Main focus: the bottom piece (pants, skirt or shorts), sharpest and best lit.

0-2s: same framing and pose as the reference.
2-4.5s: camera slowly moves closer and low, waist to knees; her free hand runs along the waistband, then smooths down over hips and thighs, showing fit and fabric.
4.5-6.5s: close, slight side angle; free hand lightly adjusts the waistband.
6.5-8.5s: camera pulls out, waist to feet; she turns to the side and slightly back, showing the profile and how the piece falls to the hem.
8.5-10s: she faces the mirror, takes a small step so the fabric moves; camera settles on the bottom piece; she stands still.

Realistic UGC try-on, natural light and fabric movement. Soft room ambience, no speech or music.

Avoid: visible face, text, watermark, both hands on the clothes, phone hand leaving the phone, phone hand touching clothes, extra hands or fingers, body reshaping, different person or hair, outfit morphing, color or texture change, added details, changed waistband, hem or length, added clothing, duplicate reflection, cartoon, blur, jump cut.
```

#### B10.1. Jeans (calça e short jeans) ⚪

```
Vertical 9:16 handheld mirror selfie video in a fitting room, one continuous take, slight natural shake. Use the reference image as first frame; keep EXACTLY the same woman, hair, outfit and room. Face always hidden behind the phone.

HAND LOCK: one hand holds the phone up in front of her face from first to last frame and stays there, never lowers or moves to the clothes or body. Only the other hand touches the clothes, alone. Both hands are never on the clothes at the same time.

BODY LOCK: body identical to the reference in every frame: same height, proportions, waist, hips, thighs, legs, skin tone, hands. No slimming, enlarging or retouching.

GARMENT LOCK: clothing is an exact copy of the reference: same type, cut, color, fabric texture, sheen, seams, print, waistband, hem, length and fit. Only visible elements exist: add or remove no detail or garment.

Main focus: the denim bottom piece, sharpest and best lit, with the same wash and denim texture.

0-2s: same framing and pose as the reference.
2-4.5s: camera slowly moves closer and low, waist to knees; her free hand runs along the waistband, then smooths down over hips and thighs, showing fit and fabric.
4.5-6.5s: close, slight side angle; free hand lightly adjusts the waistband.
6.5-8.5s: camera pulls out, waist to feet; she turns to the side and slightly back, showing the profile and how the piece falls to the hem.
8.5-10s: she faces the mirror, takes a small step so the fabric moves; camera settles on the bottom piece; she stands still.

Realistic UGC try-on, natural light and fabric movement. Soft room ambience, no speech or music.

Avoid: visible face, text, watermark, both hands on the clothes, phone hand leaving the phone, phone hand touching clothes, extra hands or fingers, body reshaping, different person or hair, outfit morphing, color or texture change, added details, changed wash, waistband, hem or length, added clothing, duplicate reflection, cartoon, blur, jump cut.
```

#### B10.2. Legging ⚪

```
Vertical 9:16 handheld mirror selfie video in a fitting room, one continuous take, slight natural shake. Use the reference image as first frame; keep EXACTLY the same woman, hair, outfit and room. Face always hidden behind the phone.

HAND LOCK: one hand holds the phone up in front of her face from first to last frame and stays there, never lowers or moves to the clothes or body. Only the other hand touches the clothes, alone. Both hands are never on the clothes at the same time.

BODY LOCK: body identical to the reference in every frame: same height, proportions, waist, hips, thighs, legs, skin tone, hands. No slimming, enlarging or retouching.

GARMENT LOCK: clothing is an exact copy of the reference: same type, cut, color, fabric texture, sheen, seams, print, waistband, hem, length and fit. Only visible elements exist: add or remove no detail or garment.

Main focus: the leggings, sharpest and best lit, with the same fabric, finish and length.

0-2s: same framing and pose as the reference.
2-4.5s: camera slowly moves closer and low, waist to knees; her free hand runs along the waistband, then smooths down over hips and thighs, showing fit and fabric.
4.5-6.5s: close, slight side angle; free hand lightly adjusts the waistband.
6.5-8.5s: camera pulls out, waist to feet; she turns to the side and slightly back, showing the profile and how the piece falls to the hem.
8.5-10s: she faces the mirror, takes a small step so the fabric moves; camera settles on the bottom piece; she stands still.

Realistic UGC try-on, natural light and fabric movement. Soft room ambience, no speech or music.

Avoid: visible face, text, watermark, both hands on the clothes, phone hand leaving the phone, phone hand touching clothes, extra hands or fingers, body reshaping, different person or hair, outfit morphing, color or texture change, added details, loose fit, changed finish, waistband or length, added clothing, duplicate reflection, cartoon, blur, jump cut.
```

#### B10.3. Short colado de academia ⚪

```
Vertical 9:16 handheld mirror selfie video in a fitting room, one continuous take, slight natural shake. Use the reference image as first frame; keep EXACTLY the same woman, hair, outfit and room. Face always hidden behind the phone.

HAND LOCK: one hand holds the phone up in front of her face from first to last frame and stays there, never lowers or moves to the clothes or body. Only the other hand touches the clothes, alone. Both hands are never on the clothes at the same time.

BODY LOCK: body identical to the reference in every frame: same height, proportions, waist, hips, thighs, legs, skin tone, hands. No slimming, enlarging or retouching.

GARMENT LOCK: clothing is an exact copy of the reference: same type, cut, color, fabric texture, sheen, seams, print, waistband, hem, length and fit. Only visible elements exist: add or remove no detail or garment.

Main focus: the fitted gym shorts, sharpest and best lit, with the same fabric and short length.

0-2s: same framing and pose as the reference.
2-4.5s: camera slowly moves closer and low, waist to knees; her free hand runs along the waistband, then smooths down over hips and thighs, showing fit and fabric.
4.5-6.5s: close, slight side angle; free hand lightly adjusts the waistband.
6.5-8.5s: camera pulls out, waist to feet; she turns to the side and slightly back, showing the profile and how the piece falls to the hem.
8.5-10s: she faces the mirror, takes a small step so the fabric moves; camera settles on the bottom piece; she stands still.

Realistic UGC try-on, natural light and fabric movement. Soft room ambience, no speech or music.

Avoid: visible face, text, watermark, both hands on the clothes, phone hand leaving the phone, phone hand touching clothes, extra hands or fingers, body reshaping, different person or hair, outfit morphing, color or texture change, added details, loose fit, longer or shorter shorts, changed waistband or hem, added clothing, duplicate reflection, cartoon, blur, jump cut.
```

---

### B11. Vídeo: blusa de alcinha, curto (reserva do B2) ⚪

**Status:** ainda não testado. É a versão mais enxuta, criada depois que uma versão curta com mais travas foi **recusada com uma blusinha de alcinha branca**. A suspeita, não confirmada, é a frase sobre ombros e braços descobertos, que saiu deste texto.

**Confira no resultado:** se a blusa continuou só com as alças finas durante o ângulo.

```
Vertical 9:16 handheld mirror selfie video in a clothing store fitting room, one continuous take. Use the reference image as first frame; keep the same woman, hair, outfit and room. Face always hidden behind phone.

One hand holds the phone up in front of her face the whole video and never touches the clothes. Only the other hand makes gestures.

The clothing is an exact copy of the reference: same cut, color, fabric, neckline, thin straps, hem and fit, identical in every frame. Add or remove nothing.

Main focus: the top.

0-2s: same framing and pose as the reference.
2-4.5s: she steps a little closer to the mirror; her free hand lightly touches one strap.
4.5-6.5s: the free hand lightly holds the side of the top near its hem, showing the fabric, then rests at her side.
6.5-8.5s: feet planted, she angles her whole body slightly to one side and holds.
8.5-10s: she returns to the starting angle and stands still.

Realistic UGC try-on, natural light. Soft room ambience, no speech or music.

Avoid: visible face, text, watermark, both hands on the clothes, lowering the phone, floating phone, extra hands, 360 spin, back view, outfit changing, added details, blur, jump cut.
```

---

### B12. Vídeo: peças de cima, curto (reserva do B1) ⚪

**Status:** ainda não testado. Para blusa de alcinha, use o B11.

```
Vertical 9:16 handheld mirror selfie video in a fitting room, one continuous take, slight natural shake. Use the reference image as first frame; keep EXACTLY the same woman, hair, outfit and room. Face always hidden behind phone.

PHONE HAND: from the first to the last frame, one hand holds the phone up in front of her face, same grip, and never moves down, lets go or touches the clothes. So only ONE hand is free, and it makes every gesture alone.

BODY LOCK: body identical to the reference in every frame: same proportions, shape, skin tone and hands. No reshaping or retouching.

GARMENT LOCK: clothing is an exact copy of the reference: same type, cut, color, fabric texture, sheen, seams, print, neckline, straps, hem, length and fit. Only visible elements exist: add or remove no detail or garment.

Main focus: the top she is wearing, sharpest and best lit. The bottom piece is not the focus.

0-2s: same framing and pose as the reference.
2-4.5s: she steps a little closer to the mirror, so the top looks bigger; her one free hand lightly touches the neckline, showing the fabric.
4.5-6.5s: still close, the free hand lightly holds the side of the top near its hem, showing the texture and fit, then rests at her side.
6.5-8.5s: feet planted, she angles her whole body slightly to one side, showing the side of the top, and holds.
8.5-10s: she returns to the starting angle and stands still, the whole top in view.

Realistic UGC try-on, natural light and fabric movement. Soft room ambience, no speech or music.

Avoid: visible face, text, watermark, logo, both hands on the clothes, releasing or lowering the phone, floating phone, third hand, distorted fingers, hand touching bottom piece, 360 spin, turning around, back view, twisted torso, body reshaping, different person, outfit morphing, color or texture change, added details, changed neckline, straps or hem, added clothing, duplicate reflection, cartoon, blur, jump cut.
```

---

## 6. Vídeos de produto (sem modelo)

### C1. POV: mão segurando o produto ⚪

**Serve para:** produtos de mão (frasco, cosmético, qualquer item), no estilo POV de UGC. Copia a coreografia do vídeo de referência (12 s) adaptada para 10 s.
**Entradas:** a foto de frente do produto, nítida, sem reflexo forte, com o rótulo inteiro visível (é o que mais pesa na fidelidade do texto).

**Ressalvas**
- A IA **inventa o texto do verso do rótulo** se você só enviar a foto da frente. Por isso o giro vai só até o lado (no máximo um quarto de volta). Se você tiver a foto do verso, dá para fazer a versão que gira até as costas.
- **Texto pequeno** sai embaralhado: reduza o movimento e deixe o giro ainda menor. Se o texto sair trocado, descarte e gere de novo.
- Os textos sobrepostos do vídeo de origem (oferta, @ do criador, marca d'água) **não entram no prompt**.
- Se o produto não tem caixa ou kit, apague `other items, box and surface` e deixe só `a neutral textured surface`.

**Prompt do vídeo (10 s, serve para qualquer produto)**

```
Vertical 9:16 handheld smartphone POV video, 10 seconds, single continuous take, shot from the viewer's own point of view. Use the reference image as the first frame and keep EXACTLY the same product, the same hand and the same background throughout the whole video. One hand holds the product close to the camera, entering from the lower part of the frame, and the product fills most of the frame.

PRODUCT FIDELITY LOCK: the product must be an exact copy of the reference image in every frame, as if it were the real product photo: same shape, size, proportions, color, shade, material, finish, transparency, cap or lid, label, logo, printed text, numbers and layout. All text and logos on the product must stay exactly as in the reference image, sharp and readable, and never change, blur, rewrite, translate or invent any text, never add a back label or any element that is not visible in the reference image. Do not redesign, simplify, recolor, add or remove any detail of the product.

HAND LOCK: one natural hand only, five fingers, natural nails, same skin tone as the reference image, holding the product gently with the thumb and fingers. The fingers never cover the label or the logo.

0-2s: the product is held still, facing the camera, with the front label clearly visible and sharp, very close to the lens, with a slight natural handheld tremor.
2-4.5s: the hand slowly tilts the product a little and turns it gently to one side, never more than a quarter turn, so the shape, the volume and the light reflections on the material are visible, while the front label stays mostly readable.
4.5-6.5s: the hand turns the product back to face the camera, slowly and smoothly.
6.5-8.5s: the product moves slightly closer to the camera and then slightly back, with a soft tilt to the left and to the right, the front label always readable.
8.5-10s: the hand holds the product steady facing the camera, with the front label sharp and clear, and the video ends still.

The background from the reference image (other items, box and surface) stays softly out of focus behind the hand, the same as in the reference image, without moving or changing. Realistic UGC style, natural lighting from the reference image, authentic phone-camera look. Audio: soft room ambience only, no speech, no music.

Avoid: text overlays, captions, subtitles, watermark, logo added on screen, changing or rewriting the text on the product, distorted or blurred label, garbled letters, changing color, changing shape, changing size, changing the cap or lid, added back label, extra product, duplicated product, extra fingers, second hand, distorted hands, deformed fingers, fingers covering the label, hand changing, different background, face visible, cartoon, CGI look, plastic look, blurry, jump cut, fast spinning, product morphing.
```

**Imagem base (opcional): o primeiro quadro, a partir da foto do produto**

```
Vertical 9:16 photo, first-person POV, a woman's hand holding the product from the reference image close to the camera, entering from the lower left of the frame, the product fills most of the frame and is facing the camera with the front label fully visible and sharp. Keep the product EXACTLY as in the reference image: same shape, size, color, material, cap, label, logo and printed text, with no changes, no rewritten text and no added elements. One natural hand only, five fingers, natural light manicure, thumb and fingers holding the product gently without covering the label. Behind the hand, softly out of focus, the product box or other items of the same product set if they exist in the reference image, resting on a neutral textured surface. Natural indoor lighting, realistic phone-camera UGC look, shallow depth of field, authentic and unretouched.

Avoid: text overlays, captions, watermark, logo added on screen, changing or rewriting the text on the product, garbled letters, changing color, changing shape, extra fingers, second hand, distorted hands, fingers covering the label, extra product, face visible, cartoon, CGI look, plastic look, blurry.
```

---

### C2. Flat lay: peças dobradas com mão apontando ⚪

**Serve para:** peças dobradas sobre o sofá, vista de cima (câmera travada), com só uma mão em cena. Referência: um flat lay de 30 s adaptado para 10 s. Aqui o exemplo é um monte de jaquetas fitness em cores vivas.
**Ferramenta:** Kling 2.5. Duas partes: gere a **imagem base** primeiro (a mão já aparece, apontando) e depois o **vídeo**.

**Por que os movimentos antigos falharam:** eram 6 ações (apontar, tocar, levantar etiqueta, alisar, puxar manga, sair). O Kling embaralha quando há muitas ações com a mão; mão entrando e saindo do quadro erra dedos; agarrar tecido é onde a IA mais deforma a peça. A versão final tem a mão **dentro do quadro o vídeo todo** e só 4 movimentos: apontar, deslizar, tocar e alisar.

**Ressalvas**
- Gere várias vezes a imagem e escolha a variação com **5 dedos** e o indicador tocando a peça da frente.
- Se a mão deformar, **encurte para 5 s** (ação de 0 a 2,5 s e de 2,5 a 5 s).
- Para trocar a peça, troque só os nomes das peças e das cores na imagem base, mantendo a estrutura (uma peça grande aberta atrás e peças dobradas na frente). Se for uma peça só (como um vestido), apague `the piece on the right` do trecho de 2,5 a 5 s.

**1) Imagem base**

```
Photorealistic vertical 9:16 top-down flat lay photo, shot straight from above, of a pile of neatly folded activewear zip-up jackets lying on a beige leather tufted sofa with soft diamond-shaped quilting. A large vivid hot pink jacket lies unfolded in the back, with its high stand-up collar and front zipper at the top of the frame and the sleeves resting along the sides. In front of it, three smaller jackets are folded neatly on top of each other: a bright electric blue jacket in the center front, a vibrant lime green jacket behind it on the right, and a bold sunny orange jacket in the lower right. A small white hang tag hangs from the blue jacket with no readable text on it. A single natural right hand with five clearly formed fingers, polished nails and a thin gold bracelet enters from the lower left corner of the frame, the index finger gently pointing at and touching the center of the blue jacket, the other fingers softly curled. The fabric is a smooth, soft, stretchy, matte performance knit, with visible seams and a front zipper line. Saturated, vibrant, highly colorful colors with rich color contrast, clean bright daylight from a window, soft gentle shadows. No face, no body, no text, no watermark. iPhone photo quality, realistic fabric texture, anatomically correct hand, authentic social media haul look, sharp focus, the full arrangement centered in frame.
```

Negative da imagem (para a ferramenta que tem campo de negativo):

```
face, body, two hands, extra fingers, six fingers, deformed hand, distorted fingers, text, readable text, watermark, logo, cartoon, CGI look, pastel colors, dull colors, desaturated, wrinkled mess, unfolded pile, blurry, extra pieces, cluttered background
```

**2) Vídeo (10 s)**

```
Vertical 9:16 top-down flat lay product video, the camera looks straight down from above and stays completely locked, no zoom and no rotation, only a very slight natural handheld shake. Use the reference image as the first frame and keep EXACTLY the same products, the same colors, the same folding, the same arrangement and the same sofa throughout the whole video. The products are locked: the same pieces, number of pieces, colors, fabric, shape and details as in the first frame. Do not change, move out of place, unfold, add or remove any piece. One single hand with five fingers, polished nails and a thin gold bracelet stays in the frame the whole time, it never leaves the frame and never grabs or lifts any piece. All hand movements are slow, smooth and deliberate. Single continuous take, no cuts.

0-2.5s: the index finger rests on the center of the front piece, then slowly slides upward along the front zipper line toward the collar.
2.5-5s: the finger slowly moves to the right and gently touches the piece on the right, pausing for a moment, then moves back to the front piece.
5-7.5s: the hand opens and the fingertips softly press and smooth the surface of the large piece in the back, the fabric slightly gives under the fingers and springs back, showing that it is soft and stretchy.
7.5-10s: the hand slowly returns to the front piece and the index finger points at it again, then stays still, the pieces remain exactly in place.

Realistic UGC product haul style, soft natural daylight from the reference image, natural fabric movement, authentic social media look. Audio: very soft room ambience and gentle fabric rustle only, no speech, no music.
```

Negative do vídeo:

```
face visible, body visible, second hand, two hands, text, captions, subtitles, watermark, logo, readable tag text, distorted hands, extra fingers, six fingers, hand leaving the frame, grabbing the pieces, lifting the pieces, product changing, items morphing, changing color, adding or removing pieces, unfolding pieces, camera zoom, camera rotation, cartoon, CGI look, blurry, jump cut
```

---

## 7. Blocos reutilizáveis (para montar prompts novos)

Cole estes blocos nos prompts que você criar. Cada um resolve um problema específico.

### PURPOSE: contexto comercial (ajuda no Grok)

```
PURPOSE: this is a clothing store product demonstration video for an online store and a TikTok Shop listing, showing how a garment looks and fits in a fitting room. It is standard fashion e-commerce content with a fully clothed model, filmed in a regular store fitting room, and it is only used to present the clothing product to customers.
```

### HAND LOCK: mão do celular só segura

```
HAND LOCK: her phone hand holds the phone in front of her face in every frame, with the same grip, and never lets go and never touches the clothes. Her other hand is the only hand that does the gestures. She always has exactly two arms and two hands, never a third hand, and the phone never floats or disappears.
```

### PHONE LOCK: celular sempre visível

```
PHONE LOCK: in every frame the phone is clearly visible in her phone hand, held in front of her face with the same grip, exactly as in the reference image. The phone never leaves the frame and never lowers.
```

Para câmera por aproximação física (sem zoom independente), use junto: `the framing changes only because she steps closer to the mirror or steps back`.

### LEG LOCK: contra a terceira perna

```
LEG LOCK: she has exactly two legs, one in front and one behind, each appearing once, as in the reference image, with no third leg, no extra thigh and no ghost limb. The front of her hip and upper thigh is one clean, smooth, rounded contour.
```

E, no `Avoid`: `third leg, extra leg, extra thigh, ghost leg, duplicated leg, extra limb`.

### Trava de elementos (contra a IA inventar detalhes)

```
Only the elements that are visible in the reference image exist. Never add any element that is not in the reference image. Do not redesign, simplify, smooth, recolor, add or remove any detail, texture or line of the garment.
```

### Trava de comprimento (contra short/saia encurtar)

```
LENGTH LOCK: the hem ends [just above the knees / at the upper thigh / at the ankle], exactly as long as in the reference. The garment must NOT be shortened, cropped, rolled up or lengthened.
```

### Sobreposição (blusa parece blusa, e não vestido)

```
OVERLAP: the hem of the top falls slightly OVER the waistband of the bottom. The hem is a clear straight horizontal edge, not tucked in, that hangs a little over the upper edge of the waistband, covering about two centimeters of it, lying close to her body, and it casts a soft natural shadow onto the waistband below. The lower part of the waistband remains visible below the hem as a separate band. The outfit clearly reads as a top worn over a bottom, two separate pieces, and never as a dress or a romper.
```

### Formato 9:16 (abertura das imagens base)

```
Output a vertical 9:16 image with exactly the same framing, composition and crop as image 1, the full body visible from the head to the sneakers, with the same camera distance, the same scale and the same position of her head, hips and feet in the frame, with no zoom and no extra crop.
```

---

## 8. Diagnóstico rápido: sintoma → causa → o que fazer

| Sintoma | Causa provável | O que fazer |
|---|---|---|
| A IA muda de cor? Fica a mesma cor | O pedido de cor está atrás de muitas travas | Abra o prompt com a mudança de cor e mande a IA identificar a cor da imagem 2 (A2, A6, A7-B) |
| Corpo da modelo mais fino, glúteo menor, de frente | A IA regenerou a imagem toda | Use o modo inpainting (A1) e edite uma imagem aprovada, não a foto base |
| Terceira perna / sombra de coxa duplicada | Pose de perfil com a coxa projetada | `LEG LOCK` + Avoid de perna extra |
| Conjunto parece macacão ou vestido | Sem separação entre blusa e bottom | Sobreposição da barra por cima do cós, com sombra (A1, B6) |
| Saia e blusa da mesma cor, parece vestido | Tom sobre tom | Duas cores diferentes; ajuste pequeno (A4) |
| Peça única vira duas peças, ou vira vestido | Prompt de conjunto aplicado a peça única | Use o B8 |
| Blusa de alcinha ganha manga | A palavra "sleeves" no prompt, ou o giro para as costas | Use o B2: ombros nus e giro só para o lado |
| Detalhe inventado (bolso, zíper, fecho) | O detalhe foi citado ou a IA recebeu um close | Trava de elementos; começar o vídeo 2 s no enquadramento da foto |
| Textura inventada (canelado numa peça lisa) | A palavra `ribbed` no prompt | `completely smooth, matte` e proibir `ribs, ridges` |
| Short ou saia fica mais curto | A IA reinterpreta a peça | `LENGTH LOCK` |
| A mão do celular passa na roupa | Sem separação de funções | `HAND LOCK` |
| O celular some da mão | Câmera "voando" | `PHONE LOCK`; aproximar por um passo da modelo |
| Foco só na coxa / só em uma parte da peça | Câmera entra no meio da peça | Peça inteira como foco; aproximar nos detalhes por etapas (cós, depois barra) |
| Fica de lado o vídeo todo | A foto de referência é de lado | Giro de frente com ombros e pés para o espelho, e segurar a pose |
| Grok recusa | Imagem de referência (peça justa/escura, pose de lado) e palavras de corpo | Seção 3.8: palavras neutras, `PURPOSE`, câmera aberta; trocar a imagem ou usar Kling/Veo |
| Quadro final difere da foto | A IA reinterpretou | Refaça a geração; reduza o movimento (tire o giro e o passo) |

---

## 9. Anexo: custo estimado do Grok Imagine (API)

Estimativa feita para 600 imagens + 600 vídeos de 10 s por mês, usando a API do Grok Imagine. Preços por segundo de vídeo: `grok-imagine-video` US$ 0,05 (480p) e US$ 0,07 (720p). Imagem: cerca de US$ 0,02.

| Cenário | Custo mensal aproximado |
|---|---|
| 600 imagens + 600 vídeos de 10 s a 480p, sem refação | cerca de **US$ 312** (cerca de R$ 1.735 a R$ 5,56) |
| Com refação de 1,5x a 2x | cerca de **US$ 468 a 624** (R$ 2.600 a 3.470) |

Some o **IOF de cerca de 3,5%** sobre o valor. Os preços mudam: **confira a tabela atual do fornecedor** antes de decidir.

---

## 10. Outros arquivos da pasta

- `prompts-lote-1.md`, `prompts-lote-1-10s.md`, `prompts-lote-1-coreografia.md`: prompts antigos dos 15 vídeos do Lote 1 (Kling 2.5, 10 s, com imagem inicial). São de uma fase anterior e podem ser apagados se a biblioteca atual os substituir.
- `Lote 1\produto1.mp4` e `produto1*.webp`: vídeo e fotos do conjunto halter + short (fonte dos detalhes da peça).
- `Lote 1\frames-conjunto\`: frames extraídos do vídeo do conjunto.
- `Lote 1\ferramentas\recolor_shorts.py`: recolor manual por pixels. **Foi rejeitado** (você preferiu o fluxo só por prompt). Não faz parte da biblioteca.
