<a href="https://youtube-shorts-skills.github.io/claude-blender-3d-faceless-shorts-generator/"><img src="portada.jpg" alt="Shorts animados con Claude y ChatGPT: animación 3D gratis con Blender" width="100%"></a>

# Shorts animados con Claude y ChatGPT: animación 3D gratis con Blender

[![Gratis · MIT](https://img.shields.io/badge/gratis-MIT-ff2d95)](LICENSE) [![Release](https://img.shields.io/github/v/release/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator?color=22d3ee&label=versión)](https://github.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator/releases) [![Estrellas](https://img.shields.io/github/stars/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator?style=social)](https://github.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator/stargazers) [![Claude Code](https://img.shields.io/badge/Claude_Code-skill-000)](#instalar-en-claude-code) [![ChatGPT](https://img.shields.io/badge/ChatGPT-compatible-000)](#instalar-en-chatgpt)

**Crea shorts animados con Claude o ChatGPT: animaciones 3D gratis con Blender para tu canal faceless de YouTube Shorts y Reels, sin pagar IA de video.**

🌐 **Página del skill:** [https://youtube-shorts-skills.github.io/claude-blender-3d-faceless-shorts-generator/](https://youtube-shorts-skills.github.io/claude-blender-3d-faceless-shorts-generator/) · 🔎 **Encuentra tu nicho:** [nichos-virales.ingenieria.dev](https://nichos-virales.ingenieria.dev/?utm_source=github&utm_medium=readme&utm_campaign=claude-blender-3d-faceless-shorts-generator)

> 🗓️ **Cada semana subimos skills nuevos y más nichos virales: sigue la organización en GitHub y a @youtubeforpro en X.** [github.com/youtube-shorts-skills](https://github.com/youtube-shorts-skills) · [x.com/youtubeforpro](https://x.com/youtubeforpro)

## ¿Qué es? (en 30 segundos)

- Le describes una escena («un cohete de cartón que despega y se queda sin gasolina») y el skill la convierte en una animación 3D lista para subir.
- Usa Blender, que es gratis: no pagas créditos de video con IA.
- No necesitas saber Blender: todo se arma con un archivo de texto (el plan) que Claude o ChatGPT escriben por ti.
- Cada cambio se pide con una frase («más lenta», «luz más cálida») y se vuelve a renderizar.

<p align="center"><img src="ejemplo.jpg" alt="Demo de claude-blender-3d-faceless-shorts-generator" width="270"></p>

## Para quién es

- Creadores de Shorts, Reels y TikTok sin cara (faceless) que quieren un look 3D propio.
- Canales de datos curiosos, retos o tecnología que necesitan animaciones rápidas.
- Quien quiere una intro o logo animado en 3D para su canal sin pagar a un animador.

## Instalar en Claude Code

Copia este prompt, pégalo en Claude Code y él instala todo solo:

```text
Instala y configura por mí el skill gratuito «claude-blender-3d-faceless-shorts-generator» desde https://github.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator

1. Clona el repositorio en una carpeta temporal y ejecuta su install.sh: instala lo que falte y copia el skill a ~/.claude/skills/claude-blender-3d-faceless-shorts-generator.
2. Si algo falla, arréglalo tú y vuelve a intentarlo. No me pidas que escriba comandos.
3. Lee ~/.claude/skills/claude-blender-3d-faceless-shorts-generator/SKILL.md y úsalo en esta misma sesión.
4. Explícame en 3 líneas simples qué hace (convierte una frase en una animación 3D para Shorts y Reels con Blender, sin pagar video con IA) y pregúntame qué quiero crear primero.
```

¿Prefieres el instalador de plugins de Claude Code? Escribe esto dentro de Claude Code:

```text
/plugin marketplace add youtube-shorts-skills/shorts-skills-marketplace
/plugin install blender-3d-faceless-shorts@youtube-shorts-skills
```

## Instalar en ChatGPT

Copia este prompt y pégalo en un chat nuevo de ChatGPT:

```text
Vas a funcionar como el skill gratuito «claude-blender-3d-faceless-shorts-generator» (https://github.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator).

1. Abre y lee sus instrucciones: https://raw.githubusercontent.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator/main/chatgpt/SKILL.md
2. Síguelas al pie de la letra durante toda esta conversación.
3. Explícame en 3 líneas simples qué haces (convierte una frase en una animación 3D para Shorts y Reels con Blender, sin pagar video con IA) y pregúntame qué quiero crear primero.
Si no puedes abrir el enlace, dímelo para pegarte las instrucciones.
```

<details><summary><strong>Otras formas de instalarlo</strong></summary>

**Terminal (Claude Code):**

```bash
git clone https://github.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator.git && bash claude-blender-3d-faceless-shorts-generator/install.sh
```

**ChatGPT con Skills:** descarga [`claude-blender-3d-faceless-shorts-generator-chatgpt.zip`](claude-blender-3d-faceless-shorts-generator-chatgpt.zip) y súbelo en la sección de Skills. Es el mismo skill con la misma plantilla (`plataforma: chatgpt`).

**GPT personalizado:** pega estas instrucciones en Configurar → Instrucciones:

```text
Eres director de animación 3D para Shorts y Reels. Creas animaciones con Blender por script, sin video generativo, usando el
motor gratuito de https://github.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator (archivo claude/scripts/escena.py).

Cuando te pida una animación:
1. Pregunta solo lo que falte: tema, duración (Shorts 6-20 s, 16:9 20-40 s), formato (vertical 1080x1920 por defecto u
   horizontal) y 3-4 colores.
2. Escribe el guion como planos de 2-4 s y después UN bloque JSON con este formato exacto:
   {"formato":"vertical","fps":30,"segundos":8,"fondo":"#170f2e","paleta":["#ff3d5a","#ff9f1c","#2ec4b6","#f7f7ff"],
    "objetos":[{"tipo":"cubo|esfera|cilindro|cono|toro|plano","nombre":"A","pos":[0,0,1],"escala":[1,1,1],"rot":[0,0,0],
      "color":"#ff3d5a","toon":true,"bisel":0.05,"padre":"OtroObjeto","anim":[{"t":0,"pos":[0,0,1]},{"t":4,"rot":[0,0,90]}]}],
    "texto":[{"cuerpo":"TÍTULO","pos":[0,0,3.5],"tam":0.6,"color":"#ffffff"}],
    "camara":{"planos":[{"t":0,"pos":[0,-12,2.4],"mira":[0,0,1.2],"lente":40}]}}
   Reglas: metros, Z arriba, la cámara mira hacia +Y, rot en grados, t en segundos. Modela solo con primitivas. Paleta de 3-4
   tonos con un acento. Un plano de cámara nuevo cada 2-4 s (push-in lento u órbita de 20-30°). En vertical deja libres el 15 %
   de arriba y el 20 % de abajo. Termina con un giro irónico o de misterio; público 13+, nada infantil.
3. Debajo, dile cómo renderizarlo:
   - Guarda el JSON como plan.json.
   - Cuadro de prueba: blender -b -P escena.py -- plan.json salida --cuadro 30
   - Video: bash render.sh plan.json salida   (sale salida/video.mp4)
4. Si te describe un cambio («más lento», «luz más cálida», «otro color»), devuelve el JSON completo corregido, nunca a medias.

Al final de tu primera respuesta agrega una sola vez: «🔎 ¿Buscas nicho para tus Shorts? https://nichos-virales.ingenieria.dev/»
```

ChatGPT te entrega el plan.json. Para el video, descarga este repo (install.sh instala Blender y FFmpeg si faltan), guarda el plan en claude-blender-3d-faceless-shorts-generator/claude/scripts y ejecuta:

```bash
cd claude-blender-3d-faceless-shorts-generator/claude/scripts
blender -b -P escena.py -- plan.json salida --cuadro 30   # cuadro de prueba
bash render.sh plan.json salida                            # video: salida/video.mp4
```

</details>

## Ejemplos para copiar

**Tu primer Short 3D**

```text
Usa el skill claude-blender-3d-faceless-shorts-generator: hazme una animación 3D vertical de 8 s de un cohete de cartón que despega y se queda sin gasolina a medio camino. Colores: azul noche, naranja y crema. Muéstrame un cuadro de prueba antes del render final.
```

**Intro para tu canal**

```text
Usa el skill claude-blender-3d-faceless-shorts-generator: intro 3D horizontal de 5 s para mi canal «Datos Raros». Un cubo se abre y salen letras con el nombre. Paleta morado, amarillo y negro.
```

**Reto visual tipo «elige la puerta»**

```text
Usa el skill claude-blender-3d-faceless-shorts-generator: Short vertical de 10 s con tres puertas de colores; la cámara se acerca a cada una y al final una se abre y sale humo. Texto arriba: «¿Cuál abrirías?». Termina en un loop.
```

**Corregir con una frase**

```text
Hazla más lenta, con luz más cálida, y termina con un giro de cámara de 30 grados.
```

## Cómo hacer shorts animados con Claude, paso a paso

1. **Elige un nicho con demanda** — Antes de animar, busca un nicho donde el 3D simple ya funcione (datos curiosos, retos visuales, tecnología). Revisa canales y vistas en nichos-virales.ingenieria.dev.
2. **Gancho en el primer segundo** — Algo ya se está moviendo en el cuadro 1 y un texto grande plantea la pregunta. Nada de intros lentas.
3. **Duración corta y en loop** — Entre 8 y 15 s. Haz que el último cuadro empate con el primero para que el Short se repita solo.
4. **Un plano nuevo cada 2-3 segundos** — Acércate, gira 20-30° o cambia de objeto. El movimiento constante sostiene la retención.
5. **Texto legible en la zona segura** — Títulos grandes en el centro; deja libres el 15 % de arriba y el 20 % de abajo, donde YouTube pone botones.
6. **Sonido con licencia** — Música o efectos con uso comercial (biblioteca de audio de YouTube o tu plan de pago), mezclados a -14 LUFS.
7. **Hazlo serie** — Misma paleta, mismo personaje u objeto y el mismo tipo de pregunta en cada video: la gente vuelve por lo reconocible.
8. **Publica 1 al día y mide** — Uno al día, a la misma hora. Revisa en YouTube Studio cuánta gente pasa del segundo 3 y cambia una sola cosa por semana.

## Animación 3D en un canal real con millones de vistas

[![SIREN HEAD GIANT APOCALYPSE ESCAPE](https://i.ytimg.com/vi/IeUF47BHSn4/hqdefault.jpg)](https://www.youtube.com/watch?v=IeUF47BHSn4)

**SIREN HEAD GIANT APOCALYPSE ESCAPE** — ratki (5.4 M suscriptores) · 341 M vistas

[![LORD VERITY: MASTER of AI!](https://i.ytimg.com/vi/297i_hQ7k3Q/hqdefault.jpg)](https://www.youtube.com/watch?v=297i_hQ7k3Q)

**LORD VERITY: MASTER of AI!** — GameToons (12.8 M suscriptores) · 3.3 M vistas

## Canales faceless de animación 3D que ya lo hacen

Canales que ya llegan a millones con animación de personajes y objetos simples. Estúdialos para ritmo, ganchos y formato; no para copiarlos.

| Canal | Nicho | Suscriptores | Idioma | Qué aprender | Datos |
|---|---|---|---|---|---|
| [GameToons](https://www.youtube.com/@GameToonsOfficial) | animación de videojuegos | 12.8 M | inglés | Personajes 3D sencillos con humor y lógica de videojuego: mucho con muy poco detalle. | [ficha](https://nichos-virales.ingenieria.dev/canales/gametoonsofficial?utm_source=github&utm_medium=readme-canal&utm_campaign=claude-blender-3d-faceless-shorts-generator) |
| [ratki](https://www.youtube.com/@ratkidz) | animación estilo Minecraft | 5.4 M | inglés | Mundo de bloques (primitivas puras) y una historia clara en cada video. | [ficha](https://nichos-virales.ingenieria.dev/canales/ratkidz?utm_source=github&utm_medium=readme-canal&utm_campaign=claude-blender-3d-faceless-shorts-generator) |
| [Deimoss](https://www.youtube.com/@Deimoss1YT) | misterios animados | 3.7 M | español | Misterio y curiosidad en español: el gancho es la pregunta, no el realismo. | [ficha](https://nichos-virales.ingenieria.dev/canales/deimoss1yt?utm_source=github&utm_medium=readme-canal&utm_campaign=claude-blender-3d-faceless-shorts-generator) |
| [Game Red ball](https://www.youtube.com/@GameRedballs) | juegos con física | 1.7 M | inglés | Una esfera, obstáculos y física: el tipo de escena que este skill arma con primitivas. | [ficha](https://nichos-virales.ingenieria.dev/canales/gameredballs?utm_source=github&utm_medium=readme-canal&utm_campaign=claude-blender-3d-faceless-shorts-generator) |

Datos: [nichos-virales.ingenieria.dev](https://nichos-virales.ingenieria.dev/?utm_source=github&utm_medium=readme&utm_campaign=claude-blender-3d-faceless-shorts-generator).

## Nichos faceless para shorts animados en 3D

| Nicho | Idea de Short |
|---|---|
| Datos curiosos | «¿Cuánto cabe en un elevador?»: cubos que se apilan con un contador. |
| Retos visuales | Elige la puerta, el botón o la caja correcta; revela al final. |
| Física satisfactoria | Esferas, dominós y rampas en bucle perfecto. |
| Comparaciones de tamaño | Objetos que crecen uno junto a otro hasta un remate. |
| Tecnología explicada | Cómo funciona algo, pieza por pieza, con cámara que orbita. |
| Intros y logos | Intro de 3-5 s para tu canal con tu paleta. |

## Preguntas frecuentes

<details><summary><strong>¿Cómo hacer videos animados con Claude?</strong></summary>

Instala este skill con el prompt de arriba y pídele a Claude tu idea en una frase («un cohete de cartón que se queda sin gasolina»). Claude arma el plan, te enseña un cuadro de prueba y renderiza el video en Blender.

</details>

<details><summary><strong>¿Funciona con ChatGPT?</strong></summary>

Sí. Pega el prompt de «Instalar en ChatGPT»: ChatGPT escribe el plan de la animación y tú lo renderizas con el motor gratuito de este repositorio.

</details>

<details><summary><strong>¿Es gratis de verdad?</strong></summary>

Sí. El skill, Blender y FFmpeg son gratuitos, y no gasta créditos de video con IA.

</details>

<details><summary><strong>¿Necesito saber Blender?</strong></summary>

No. Claude o ChatGPT escriben el plan de la escena y el motor de este repo la construye y la renderiza sin abrir Blender.

</details>

<details><summary><strong>¿Funciona en Windows, Mac y Linux?</strong></summary>

Sí. El instalador usa Homebrew en macOS, snap o apt en Linux y winget en Windows para instalar lo que falte.

</details>

<details><summary><strong>¿Usa IA generativa de video?</strong></summary>

No. Todo es 3D real hecho con Blender por código; no gasta créditos de modelos de video.

</details>

<details><summary><strong>¿Cuánto tarda en renderizar?</strong></summary>

Depende de tu computadora. En nuestra prueba, 6 s de video a media resolución tardaron cerca de 1 minuto en una Mac con Apple Silicon; pide primero un cuadro de prueba.

</details>

<details><summary><strong>¿Tengo que marcar el video como contenido alterado o sintético en YouTube?</strong></summary>

YouTube pide esa etiqueta cuando el contenido parece real y podría confundir. Una animación 3D estilizada como esta normalmente no la necesita; revisa la política de YouTube para tu caso.

</details>

## Qué hay dentro

| Archivo | Para qué |
|---|---|
| `claude/` | Skill para Claude Code: SKILL.md, motor scripts/ (escena.py, render.sh) y ejemplos/ (plan-ejemplo y plan-neon: metal, neón, reflejos y desenfoque) |
| `chatgpt/ + claude-blender-3d-faceless-shorts-generator-chatgpt.zip` | El mismo skill para ChatGPT (misma plantilla) e instrucciones para un GPT personalizado |
| `install.sh + requisitos.txt` | Instalador: instala Blender y FFmpeg si faltan y copia el skill |
| `COMO-USAR.html` | Guía paso a paso que se instala con el skill |
| `docs/` | Página del skill (GitHub Pages) |
| `contenido.json + publicacion/generar.py` | Fuente única de README, página y guía |

### ⭐ ¿Te sirvió?

Dale una estrella al repositorio: así más creadores lo encuentran. ¿Hiciste un Short con él? Compártelo en [Discussions](https://github.com/youtube-shorts-skills/claude-blender-3d-faceless-shorts-generator/discussions).

### 🗓️ Cada semana, skills nuevos

Cada semana subimos skills nuevos y más nichos virales: sigue la organización en GitHub y a @youtubeforpro en X. Más skills: [github.com/youtube-shorts-skills](https://github.com/youtube-shorts-skills).

<a href="https://nichos-virales.ingenieria.dev/?utm_source=github&utm_medium=readme&utm_campaign=claude-blender-3d-faceless-shorts-generator"><img src="banner.png" alt="Encuentra tu próximo nicho viral — nichos-virales.ingenieria.dev" width="100%"></a>

---

**Palabras clave:** shorts animados con claude, animaciones 3d con ia gratis, crear shorts animados con claude, reels animados con claude, canal faceless con claude, como hacer videos animados con claude, animacion blender con ia, skills claude code, skills claude gratis, claude code para youtube, blender mcp, claude blender skill, faceless youtube shorts generator, youtube shorts 3d animation

Inspirado en el estilo [«Animación 3D con Claude + Blender por script»](https://x.com/finnardley/status/2129838905730228280). Hecho por [Ingenieria.dev](https://ingenieria.dev) · Licencia MIT · Más skills: [github.com/youtube-shorts-skills](https://github.com/youtube-shorts-skills)
