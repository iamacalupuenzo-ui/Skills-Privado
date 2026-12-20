// Captura la página a un desplazamiento dado, o un elemento por selector.
// Uso: node capturar-scroll.mjs <url> <salida.png> <scrollY|top|selector> [ancho=1440] [alto=900]
// Requiere: npm i -D playwright (en el proyecto desde el que se corre) y Chrome instalado.
import { chromium } from "playwright";

const [url, salida, objetivo = "top", ancho = "1440", alto = "900"] = process.argv.slice(2);
if (!url || !salida) {
  console.error("Uso: node capturar-scroll.mjs <url> <salida.png> <scrollY|top|selector> [ancho] [alto]");
  process.exit(1);
}

const navegador = await chromium.launch({ channel: process.env.CANAL || "chrome" });
try {
  const pagina = await navegador.newPage({ viewport: { width: Number(ancho), height: Number(alto) } });
  await pagina.goto(url, { waitUntil: "networkidle" });
  await pagina.evaluate(() => document.fonts.ready);

  if (objetivo === "top") {
    await pagina.screenshot({ path: salida });
  } else if (/^\d+$/.test(objetivo)) {
    // Desplazamiento gradual: ScrollTrigger necesita ver el recorrido para actualizar el scrub.
    const meta = Number(objetivo);
    await pagina.evaluate(async (destino) => {
      const paso = 200;
      for (let y = 0; y < destino; y += paso) {
        window.scrollTo(0, Math.min(y, destino));
        await new Promise((r) => setTimeout(r, 30));
      }
      window.scrollTo(0, destino);
    }, meta);
    await pagina.waitForTimeout(1200);
    await pagina.screenshot({ path: salida });
  } else {
    const elemento = pagina.locator(objetivo).first();
    await elemento.scrollIntoViewIfNeeded();
    await pagina.waitForTimeout(1200);
    await elemento.screenshot({ path: salida });
    console.log(JSON.stringify(await elemento.boundingBox()));
  }
  const desborde = await pagina.evaluate(() => document.documentElement.scrollWidth - innerWidth);
  console.log(desborde > 0 ? `AVISO: desbordamiento horizontal de ${desborde}px` : "Sin desbordamiento horizontal");
  console.log(`Captura: ${salida}`);
} finally {
  await navegador.close();
}
