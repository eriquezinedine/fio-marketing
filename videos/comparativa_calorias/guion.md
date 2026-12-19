# Video "Mismas calorías, ¿cuál te llena más?"

Dos videos verticales 9:16 (1080×1920), unos 38 s cada uno:
- **ES:** para México. Español neutro con tú.
- **EN:** para Estados Unidos.

Presenta: **Max** (`influencer/max`), en la **cocina** (nunca fondo blanco). Cierre invitando a usar **Fio**.

## Idea

Pantalla dividida: un plato a la **izquierda** y otro a la **derecha**. **Arriba**, sobre cada uno,
sus calorías: los dos contadores suben a la vez y llegan al **mismo número**. La pregunta es cuál te
llena más. Izquierda: lo que parece poco y no llena. Derecha: comida de verdad que sí llena.
Al final, cómo saber las calorías de tu plato: **Fio**.

## Diseño de pantalla

```
┌──────────────┬──────────────┐
│   450 kcal   │   450 kcal   │  ← franja de calorías (contador que sube)
├──────────────┼──────────────┤
│              │              │
│  plato izq.  │  plato der.  │  ← fotos cenitales, mismo plato y mesa
│              │              │
│         ┌─────────┐         │
│         │   MAX   │         │  ← Max recortado, grande, abajo al centro
└─────────┴─────────┴─────────┘
```

- Fotos de comida: cenitales, misma mesa de madera y misma luz en todas, una por lado.
- Max recortado (sin círculo), grande, abajo al centro sobre la línea que divide. Detrás, la cocina
  desenfocada.
- Debajo de cada plato, su nombre corto. Al final de cada par, el lado que llena se marca con un
  borde azul #1F94EA y un ✓ (nunca verde).
- Subtítulos palabra por palabra, nunca sobre la cara de Max.

## Reglas (de [[feedback-edicion-videos]])

- Sin pausas: los platos y los contadores cambian **mientras Max habla**; las frases van pegadas.
- Efectos de sonido en todo: whoosh entre pares, tic en los contadores, impacto cuando llegan al
  mismo número, pop en el ✓, click en los toques de la app, impacto en el logo. Música si hay fuente.
- Cifras honestas: cada plato se escanea en Fio al producir y se usa **el número que dé la app**.
  Las de abajo son de referencia para escribir el guion.
- Botones de tiendas simétricos (mismo alto y ancho).

## Estructura

| # | Bloque | Tiempo | Qué se ve |
|---|---|---|---|
| 1 | Gancho | 0–3 s | Max a cámara, pantalla completa en la cocina |
| 2 | Par 1: desayuno | 3–11 s | Dividida + contadores + Max abajo |
| 3 | Par 2: bebida vs comida | 11–18 s | Igual |
| 4 | Par 3: colación | 18–25 s | Igual |
| 5 | Fio | 25–34 s | Max a un lado, grabación real del escáner de Fio |
| 6 | Cierre | 34–38 s | Max + logo de Fio + tiendas |

---

## Versión ES (México)

**1 · Gancho (0–3 s)**
- Max: "Mismas calorías. ¿Cuál te llena más?"
- En pantalla: **Mismas calorías.** grande; la pantalla se parte en dos al terminar la frase.

**2 · Par 1, desayuno (3–11 s)** · referencia ≈ 450 kcal cada lado
- Izquierda: **Concha + café con leche**. Derecha: **3 huevos, frijoles y 2 tortillas**.
- Max: "Una concha con café… o tres huevos con frijoles y dos tortillas. Son las mismas calorías.
  Pero con la concha, a las dos horas ya tienes hambre otra vez."
- ✓ a la derecha cuando dice "ya tienes hambre".

**3 · Par 2, bebida vs comida (11–18 s)** · referencia ≈ 250 kcal
- Izquierda: **Refresco de 600 ml**. Derecha: **150 g de pechuga a la plancha con ensalada**.
- Max: "Un refresco de seiscientos… es lo mismo que una pechuga con ensalada. Uno te lo tomas en
  cinco minutos. El otro es una comida."

**4 · Par 3, colación (18–25 s)** · referencia ≈ 340 kcal
- Izquierda: **Una bolsa de papas fritas**. Derecha: **Yogur griego con fruta y almendras**.
- Max: "Una bolsa de papas… o un yogur griego con fruta y almendras. Mismo número, pero uno trae
  proteína y el otro solo te deja con ganas de otra bolsa."

**5 · Fio (25–34 s)**
- Max: "El truco no es comer menos, es saber qué comes. Le tomas foto a tu plato y Fio te dice sus
  calorías y macros en segundos."
- Grabación real del escáner de Fio (ya tenemos la de tacos de pollo deshebrado, 563 kcal): cámara →
  foto → resultado. El resultado cae justo cuando dice "calorías".

**6 · Cierre (34–38 s)**
- Max: "Descarga Fio y nos vemos en el gym."
- En pantalla: logo de Fio, "Gratis en App Store y Google Play", botones simétricos.

---

## Versión EN (USA)

**1 · Hook (0–3 s)**
- Max: "Same calories. Which one keeps you full?"
- On screen: **Same calories.** large; the screen splits in two as the line ends.

**2 · Pair 1, breakfast (3–11 s)** · reference ≈ 450 kcal each
- Left: **Glazed donut + latte**. Right: **3 eggs, beans and 2 tortillas**.
- Max: "A donut and a latte… or three eggs with beans and two tortillas. Same calories. But with the
  donut, you're hungry again two hours later."

**3 · Pair 2, drink vs meal (11–18 s)** · reference ≈ 240 kcal
- Left: **20 oz soda**. Right: **5 oz grilled chicken breast with salad**.
- Max: "A twenty-ounce soda… is the same as a chicken breast with salad. One's gone in five
  minutes. The other one is a meal."

**4 · Pair 3, snack (18–25 s)** · reference ≈ 340 kcal
- Left: **A bag of chips**. Right: **Greek yogurt with fruit and almonds**.
- Max: "A bag of chips… or Greek yogurt with fruit and almonds. Same number, but one has protein and
  the other just leaves you wanting another bag."

**5 · Fio (25–34 s)**
- Max: "The trick isn't eating less, it's knowing what you eat. Snap a photo of your plate and Fio
  gives you the calories and macros in seconds."
- Real Fio scanner recording (we already have the Chicken Burrito Bowl, 880 kcal).

**6 · Close (34–38 s)**
- Max: "Download Fio and I'll see you at the gym."
- On screen: Fio logo, "Free on the App Store and Google Play", symmetric badges.

---

## Producción

| Pieza | Cómo | Costo aprox. |
|---|---|---|
| Cuadro de Max en la cocina | APIMart Nano Banana Pro con `referencias/01_maestro.png` | US$ 0.11 |
| Max hablando (6 tomas por idioma, ≈ 38 s) | APIMart `seedance-2.0-mini`, ritmo natural rápido | ≈ US$ 1.50 por idioma |
| Fotos de los platos (7: 3 pares + el donut de EN) | APIMart, cenitales, misma mesa y luz | ≈ US$ 0.80 |
| Calorías de cada plato | Escanear cada foto en Fio en el emulador; se usa el número de la app | — |
| Recorte de Max y fondo desenfocado | `hyperframes remove-background` + ffmpeg | — |
| Escáner de Fio | Grabaciones reales ya hechas (`escaner_es.mp4`, `escaner_en.mp4`) | — |
| Edición | HyperFrames, mismo generador por idioma que el reto Spider | — |

Total estimado: **unos US$ 4** para los dos idiomas.
