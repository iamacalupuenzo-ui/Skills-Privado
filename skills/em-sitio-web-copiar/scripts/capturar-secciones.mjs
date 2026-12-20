// Una captura por sección y ancho, más la página completa.
// Uso: node capturar-secciones.mjs <url> <carpeta-salida> [selectores separados por coma] [anchos separados por coma]
// Sin selectores, usa todos los <section> y <header>/<footer> de la página.
// Requiere: npm i -D playwright en el proyecto desde el que se corre, y Chrome instalado.
import { mkdir } from "node:fs/promises";
import { join } from "node:path";
import { chromium } from "playwright";

const [url, carpeta, selectoresArg, anchosArg = "1440,390"] = process.argv.slice(2);
if (!url || !carpeta) {
  console.error("Uso: node capturar-secciones.mjs <url> <carpeta-salida> [selectores] [anchos]");
  process.exit(1);
}
const anchos = anchosArg.split(",").map(Number);
const navegador = await chromium.launch({ channel: process.env.CANAL || "chrome" });

try {
  for (const ancho of anchos) {
    const movil = ancho <= 480;
    const dir = join(carpeta, String(ancho));
    await mkdir(dir, { recursive: true });
    const pagina = await navegador.newPage({
      viewport: { width: ancho, height: movil ? 844 : 900 },
      isMobile: movil,
      hasTouch: movil,
      reducedMotion: process.env.MOVIMIENTO === "si" ? "no-preference" : "reduce",
    });
    await pagina.goto(url, { waitUntil: "networkidle" });
    await pagina.evaluate(() => document.fonts.ready);

    const selectores = selectoresArg
      ? selectoresArg.split(",")
      : await pagina.evaluate(() =>
          [...document.querySelectorAll("header, section, footer")].map((e, i) => {
            e.setAttribute("data-captura", String(i));
            return `[data-captura="${i}"]`;
          }),
        );

    let n = 0;
    for (const selector of selectores) {
      const el = pagina.locator(selector).first();
      if (!(await el.count())) continue;
      await el.scrollIntoViewIfNeeded();
      await pagina.waitForTimeout(900);
      const nombre = String(++n).padStart(2, "0");
      await el.screenshot({ path: join(dir, `${nombre}.png`) });
    }
    await pagina.evaluate(() => scrollTo(0, 0));
    await pagina.screenshot({ path: join(dir, "pagina-completa.png"), fullPage: true });
    const desborde = await pagina.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    console.log(`${ancho}px: ${n} secciones${desborde > 0 ? ` · AVISO desbordamiento ${desborde}px` : ""}`);
    await pagina.close();
  }
} finally {
  await navegador.close();
}
