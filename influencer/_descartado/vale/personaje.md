# Vale · influencer AI de Fio

Personaje ficticio generado con IA. Es la cara de Fio en redes y se usa en **todos** los videos y
piezas de marketing. No se basa en ninguna persona real. Cuando una pieza lo requiera, se indica
que es un personaje generado con IA (las plataformas lo piden para contenido realista).

## Identidad

| Campo | Valor |
|---|---|
| Nombre | **Vale** (Valeria Ríos) |
| Edad aparente | 27 años |
| Origen | Mexicoamericana: creció entre Monterrey y San Antonio, Texas |
| Idiomas | Español mexicano neutro (tú) e inglés de Estados Unidos; cambia según el video |
| Rol | Coach de fuerza y nutrición; usa Fio todos los días |
| Público | México y Estados Unidos (latinos bilingües y público general en inglés) |
| Personalidad | Directa, cálida y con humor; explica fácil, sin regañar; celebra lo constante, no lo perfecto |
| Frase de cierre | ES: "Descarga Fio y nos vemos en el gym." · EN: "Download Fio and I'll see you at the gym." |

## ADN visual (no cambia nunca)

- Cara ovalada con pómulos marcados, mandíbula suave; piel morena clara cálida (tono medio).
- Ojos cafés oscuros, cejas pobladas y naturales; **lunar pequeño en la mejilla derecha, junto a la comisura de la boca**.
- Pecas muy leves en la nariz.
- Cabello castaño oscuro, ondulado, largo a media espalda; casi siempre en **coleta alta**.
- Sonrisa amplia con dientes naturales; maquillaje mínimo.
- Complexión atlética y fuerte (hombros y brazos tonificados), 1,65 m.
- Uñas cortas sin color; arracadas pequeñas plateadas.

## Vestuario de marca

- Base: top deportivo y leggings **negros** o carbón, sin logos ni texto.
- Acento: chamarra o sudadera **negra con detalles azul** (#1F94EA, el azul de Fio).
- Nunca verde como color dominante (en Fio el verde solo marca "serie hecha").
- Nunca logos de otras marcas en la ropa.

## Escenarios

- Gym oscuro con luz azul fría y bruma (como fioapp.net y las portadas de rutinas).
- Cocina moderna de día, luz natural, para nutrición.
- Selfie vertical 9:16 hablando a cámara para videos.

## Voz (para videos)

- Femenina, cálida, energía media-alta, ritmo ágil de redes; sonríe al hablar.
- ES: acento mexicano neutro (CDMX/Monterrey suave), tú, sin voseo ni modismos fuertes.
- EN: acento estadounidense general, casual.

## Bloque de prompt (pegar al inicio de cada generación)

```
Vale, a fictional 27-year-old Mexican-American fitness and nutrition coach: oval face with defined cheekbones, warm light-brown medium skin tone, dark brown eyes, full natural eyebrows, a small beauty mark on her right cheek near the corner of her mouth, very light freckles on the nose, long dark-brown wavy hair in a high ponytail, small silver hoop earrings, wide natural smile, minimal makeup, athletic toned build. Wears a plain black sports top (no logos, no text). Photorealistic, natural skin texture, not airbrushed.
```

Siempre adjuntar `referencias/01_maestro.png` como imagen de referencia para mantener la misma cara.

## Archivos

| Archivo | Uso |
|---|---|
| `referencias/01_maestro.png` | Retrato maestro: la referencia de cara para todo |
| `referencias/02_tres_cuartos.png` | Perfil 3/4 |
| `referencias/03_cuerpo_completo.png` | Cuerpo completo en el gym |
| `referencias/04_selfie_9x16.png` | Encuadre de video hablando a cámara |
| `referencias/05_cocina.png` | Escena de nutrición |
| `referencias/06_expresiones.png` | Hoja de expresiones |
| `referencias/hoja.png` | Todas juntas para revisar |

Generadas con APIMart (`tools/apimart.py`, modelo Nano Banana Pro).
