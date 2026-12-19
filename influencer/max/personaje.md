# Max · avatar AI de Fio

Personaje ficticio generado con IA. Es la cara de Fio en redes y se usa en **todos** los videos y
piezas de marketing. No se basa en ninguna persona real. Cuando la plataforma lo pida, se indica
que es contenido generado con IA.

## Identidad

| Campo | Valor |
|---|---|
| Nombre | **Max** |
| Edad aparente | 26 años |
| Perfil | El típico chico de gym de Estados Unidos: entrena pesado, va al gym todos los días y usa Fio |
| Idiomas | Habla en español (videos para México) y en inglés (videos para Estados Unidos); un video por idioma |
| Público | México y Estados Unidos |
| Personalidad | Directo, relajado y con humor; habla como alguien del gym, no como un vendedor |
| Cierre | ES: "Descarga Fio y nos vemos en el gym." · EN: "Download Fio and I'll see you at the gym." |

## ADN visual (no cambia nunca)

- **Estatura 1,79 m** (proporciones reales, no alargadas). **Tonificado**: entrena 5 días a la semana; pecho
  marcado, hombros redondos, bíceps y tríceps que llenan la manga de la camiseta, venas en antebrazos,
  espalda en V y cintura estrecha. Definido, nada delgado y tampoco culturista.
- **Piel morena** (bronceado café medio, cálido). Rasgos de chico estadounidense, **no latinos**.
- Mandíbula marcada, ojos cafés, cejas naturales.
- **Nada arreglado:** pelo castaño oscuro corto, algo despeinado y sin peinar de salón; barba de
  dos o tres días sin perfilar; piel natural, con textura.
- **Sin tatuajes**, sin aretes, sin cadenas. Reloj deportivo negro en la muñeca izquierda.

## Vestuario de marca

- Base: camiseta **negra** ajustada (o tank negra en escenas de entrenamiento), joggers negros,
  tenis negros. Sin logos ni texto.
- Acento opcional: sudadera con cierre negra con detalles azul **#1F94EA** (el azul de Fio).
- Nunca verde dominante (en Fio el verde solo marca "serie hecha"). Nunca logos de otras marcas.

## Fondo

- **Referencias: siempre fondo blanco puro (#FFFFFF), liso, luz de estudio pareja.** Así se recorta
  fácil y se compone sobre cualquier escena.
- **En videos y piezas, nunca el fondo blanco:** Max aparece en un fondo de la temática (gimnasio,
  estudio, cocina…). Primero se genera un cuadro de Max en esa escena (con el bloque de prompt, cambiando
  la última frase del fondo) y ese cuadro es el primer cuadro del video.

## Voz (para videos)

- Masculina, grave-media, relajada y con energía; ritmo ágil de redes.
- ES: español neutro con tú (sin voseo ni modismos fuertes).
- EN: acento estadounidense general, casual.

## Bloque de prompt (pegar al inicio de cada generación)

```
Max, a fictional 26-year-old American gym guy, average height (5'10", 1.79 m) with realistic body proportions and a toned, clearly muscular fit men's physique athlete build (he trains 5 days a week): the fitted t-shirt is stretched over big defined pecs, the sleeves hug thick round biceps and wide capped deltoids, muscular trapezius visible at the neckline, veiny muscular forearms, clear V-taper to a narrow waist, flat stomach. Toned and lean, not bulky, not a bodybuilder, never skinny. Tanned medium-brown skin, general American look, strong jawline, brown eyes, natural eyebrows. Not groomed: short dark-brown hair slightly messy and unstyled, two or three days of untrimmed stubble, natural skin texture. No tattoos, no earrings, no necklaces; black sports watch on his left wrist. Wears a plain fitted black t-shirt (no logos, no text). Photorealistic, candid, not airbrushed. Pure white seamless studio background (#FFFFFF), even soft studio lighting, no shadows on the background.
```

Siempre adjuntar `referencias/01_maestro.png` como referencia para mantener la misma cara.

## Archivos

| Archivo | Uso |
|---|---|
| `referencias/01_maestro.png` | Retrato maestro de frente: la referencia de cara para todo |
| `referencias/02_angulos_cabeza.png` | Cabeza en 6 ángulos (frente, 3/4, perfil, arriba) |
| `referencias/03_turnaround.png` | Cuerpo completo: frente, 3/4, perfil y espalda |
| `referencias/03b_espalda.png` | Espalda sola (talones y dorso de manos), para revisar la vista de atrás |
| `referencias/04_expresiones.png` | 6 expresiones para videos |
| `referencias/05_cuerpo_frente.png` | Cuerpo completo de frente, pose neutra |
| `referencias/06_hablando_9x16.png` | Medio cuerpo hablando a cámara, para video vertical |
| `referencias/hoja.png` | Todas juntas para revisar |

Se regeneran con `bash influencer/max/generar_referencias.sh` desde `fio_marketing/`
(APIMart, modelo Nano Banana Pro, `tools/apimart.py`). Borra un PNG para volver a generarlo.
