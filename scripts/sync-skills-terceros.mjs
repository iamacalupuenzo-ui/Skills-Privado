#!/usr/bin/env node
// Sincroniza, SIN modificarlos, los skills de diseño de UI de terceros que declaran licencia:
//
//   impeccable  github.com/pbakaus/impeccable   Apache-2.0  (versión compilada para Claude Code)
//   hallmark    github.com/nutlope/hallmark     MIT
//   stageshow   github.com/benjitaylor/skills   MIT        (la licencia vive dentro de stageshow/)
//
// Uso:  node scripts/sync-skills-terceros.mjs                 (los tres, en el commit fijado)
//       node scripts/sync-skills-terceros.mjs hallmark        (solo uno)
//       node scripts/sync-skills-terceros.mjs hallmark <ref>  (uno, en otra revisión)
//
// Igual que con anatomy y los skills de Angular: UPSTREAM.json guarda el commit y el hash de
// cada archivo, y `npm test` falla si alguien edita la copia. Las reglas propias no van aquí:
// van en un skill propio que los use. Motion (motiondivision/ai-kit) no se copia porque su
// repositorio no declara licencia: ver docs/skills-de-terceros-sin-licencia.md.
//
// Solo usa git para clonar: no instala dependencias ni ejecuta nada del repositorio de origen.

import { execFileSync } from 'node:child_process';
import { cpSync, existsSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { basename, dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';
import { hashFile, listFiles } from './sync-angular-skills.mjs';

export const TERCEROS = {
  impeccable: {
    repository: 'https://github.com/pbakaus/impeccable',
    ref: 'skill-v4.13.11',
    path: '.claude/skills/impeccable',
    // La licencia y los avisos están en la raíz del repositorio; Apache-2.0 exige conservar los dos.
    rootFiles: ['LICENSE', 'NOTICE.md'],
    license: 'Apache-2.0 (Paul Bakaus)',
    nota: 'Copia del skill compilado para Claude Code (.claude/skills/impeccable, etiqueta skill-v4.13.11, la versión probada con npm impeccable 4.13.11), más LICENSE y NOTICE.md de la raíz, sin modificar.',
  },
  hallmark: {
    repository: 'https://github.com/nutlope/hallmark',
    ref: '04977e15f3dfd6ee4b74c887dac3eb52665d6c92',
    path: 'skills/hallmark',
    rootFiles: [],
    license: 'MIT (Copyright (c) 2026 Hallmark contributors)',
    nota: 'Copia del directorio skills/hallmark, con su LICENSE, sin modificar.',
  },
  stageshow: {
    repository: 'https://github.com/benjitaylor/skills',
    ref: '299140fafd08df55a9c234e610c3f64af3f45531',
    path: 'stageshow',
    rootFiles: [],
    license: 'MIT (Copyright (c) 2026 Benji Taylor); excepciones en NOTICE.md',
    nota: 'Copia del directorio stageshow, con su LICENSE y NOTICE.md, sin modificar. NOTICE.md aclara que los íconos de assets/app-icons.ts y las marcas de kit/brands/ no quedan cubiertos por la licencia MIT.',
  },
};
export const THIRD_PARTY_SKILLS = Object.keys(TERCEROS);

const EXCLUDED = new Set(['.git', '.github', 'node_modules']);
const root = join(dirname(fileURLToPath(import.meta.url)), '..');

const notice = (name, cfg, commit, license) => `# Licencia del contenido vendorizado

Este directorio es una copia sin modificar del skill \`${name}\`, publicado en
${cfg.repository} (commit \`${commit}\`), ruta \`${cfg.path}\`.

${cfg.nota}

El archivo \`LICENSE\` de este directorio es el original del repositorio de origen y
se conserva tal cual, como exige su licencia (${cfg.license}). Su texto:

---

${license}
---

Este skill lo escribió un tercero. No lo edita el equipo: para actualizarlo se vuelve a copiar de su
origen con \`node scripts/sync-skills-terceros.mjs ${name} <ref>\`, que cambia el commit de \`UPSTREAM.json\`.
`;

function sync(name, refOverride) {
  const cfg = TERCEROS[name];
  if (!cfg) throw new Error(`Skill de terceros desconocido: ${name} (válidos: ${THIRD_PARTY_SKILLS.join(', ')})`);
  const tmp = mkdtempSync(join(tmpdir(), `${name}-skill-`));
  try {
    execFileSync('git', ['clone', '--quiet', '--no-checkout', cfg.repository, tmp], { stdio: 'inherit' });
    execFileSync('git', ['-C', tmp, '-c', 'core.autocrlf=false', 'checkout', '--quiet', refOverride || cfg.ref], { stdio: 'inherit' });
    const commit = execFileSync('git', ['-C', tmp, 'rev-parse', 'HEAD']).toString().trim();
    const source = join(tmp, cfg.path);
    if (!existsSync(join(source, 'SKILL.md'))) throw new Error(`${name}: ${cfg.path}/SKILL.md no existe en ${commit}`);

    const target = join(root, 'skills', name);
    rmSync(target, { recursive: true, force: true });
    mkdirSync(target, { recursive: true });
    cpSync(source, target, { recursive: true, filter: (src) => !EXCLUDED.has(basename(src)) });
    for (const file of cfg.rootFiles) cpSync(join(tmp, file), join(target, file));
    if (!existsSync(join(target, 'LICENSE'))) throw new Error(`${name}: el origen no trae LICENSE; no se vendoriza`);

    const files = {};
    for (const file of listFiles(target)) files[file] = hashFile(join(target, file));
    writeFileSync(join(target, 'LICENSE-UPSTREAM.md'), notice(name, cfg, commit, readFileSync(join(target, 'LICENSE'), 'utf8')));
    writeFileSync(
      join(target, 'UPSTREAM.json'),
      JSON.stringify({ repository: cfg.repository, skill: name, path: cfg.path, ref: refOverride || cfg.ref, commit, syncedAt: new Date().toISOString().slice(0, 10), license: cfg.license, nota: cfg.nota, files }, null, 2) + '\n',
    );
    console.log(`OK  ${name}  ${Object.keys(files).length} archivos  @ ${commit.slice(0, 8)}`);
  } finally {
    rmSync(tmp, { recursive: true, force: true });
  }
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const [name, ref] = process.argv.slice(2);
  if (name) sync(name, ref);
  else for (const n of THIRD_PARTY_SKILLS) sync(n);
}
