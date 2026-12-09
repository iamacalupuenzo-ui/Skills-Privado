#!/usr/bin/env node
// Administración de espacios de Jira por la API REST: lo que el MCP de Atlassian no hace.
// Usa ATLASSIAN_REST_AUTH = base64(correo:token_clásico). Nunca lo imprime.
//
//   node jira_admin.mjs espacios
//   node jira_admin.mjs funciones <CLAVE>
//   node jira_admin.mjs activar <CLAVE> <clave-de-función>     (p. ej. jsw.agility.sprints)
//   node jira_admin.mjs renombrar <CLAVE> --nombre "<nombre>" [--clave <NUEVA>]
//   node jira_admin.mjs crear-scrum <CLAVE> "<nombre>"           (espacio Scrum administrado por el equipo)
//   node jira_admin.mjs borrar-issue <KEY-1> --confirmo           (borra también sus subtareas)
//   node jira_admin.mjs borrar-version <id> --confirmo
//
// Sitio: ATLASSIAN_SITIO o enzomacalupu.atlassian.net. Sale con 1 ante cualquier error.
import { execFileSync } from 'node:child_process';

const sitio = process.env.ATLASSIAN_SITIO || 'enzomacalupu.atlassian.net';
const [orden, ...resto] = process.argv.slice(2);
const opcion = (n) => { const i = resto.indexOf(n); return i > -1 ? resto[i + 1] : undefined; };

function credencial() {
  if (process.env.ATLASSIAN_REST_AUTH) return process.env.ATLASSIAN_REST_AUTH;
  // En Windows la sesión pudo abrirse antes de guardar la variable: leerla del registro del usuario.
  if (process.platform === 'win32') {
    try {
      const salida = execFileSync('reg', ['query', 'HKCU\\Environment', '/v', 'ATLASSIAN_REST_AUTH'], { encoding: 'utf8' });
      const m = salida.match(/ATLASSIAN_REST_AUTH\s+REG_\w+\s+(\S+)/);
      if (m) return m[1];
    } catch { /* sin variable */ }
  }
  salir('Falta ATLASSIAN_REST_AUTH (token clásico de Atlassian). Ver guardar-token-atlassian.ps1 en bitacora-personal.');
}

function salir(msg) { console.error(msg); process.exit(1); }

async function api(metodo, ruta, cuerpo) {
  const r = await fetch(`https://${sitio}/rest/api/3${ruta}`, {
    method: metodo,
    headers: { Authorization: `Basic ${credencial()}`, Accept: 'application/json', 'Content-Type': 'application/json' },
    body: cuerpo ? JSON.stringify(cuerpo) : undefined,
  });
  const texto = await r.text();
  if (!r.ok) salir(`${metodo} ${ruta} → ${r.status}: ${texto.slice(0, 300)}`);
  return texto ? JSON.parse(texto) : null;
}

const confirmar = () => { if (!resto.includes('--confirmo')) salir('Operación destructiva: repite con --confirmo solo después de que Enzo lo confirme (B5).'); };

const acciones = {
  async espacios() {
    const r = await api('GET', '/project/search?maxResults=100');
    for (const p of r.values) console.log(`${p.key}\t${p.name}\t${p.style}\t${p.id}`);
  },
  async funciones([clave]) {
    const r = await api('GET', `/project/${clave}/features`);
    for (const f of r.features) console.log(`${f.feature}\t${f.state}`);
  },
  async activar([clave, funcion]) {
    if (!funcion) salir('Uso: activar <CLAVE> <clave-de-función>');
    await api('PUT', `/project/${clave}/features/${funcion}`, { state: 'ENABLED' });
    console.log(`${funcion} activada en ${clave}`);
  },
  async renombrar([clave]) {
    const cuerpo = {};
    if (opcion('--nombre')) cuerpo.name = opcion('--nombre');
    if (opcion('--clave')) cuerpo.key = opcion('--clave');
    if (!Object.keys(cuerpo).length) salir('Uso: renombrar <CLAVE> --nombre "<nombre>" [--clave <NUEVA>]');
    const p = await api('PUT', `/project/${clave}`, cuerpo);
    console.log(`${p.key}\t${p.name}`);
  },
  async 'crear-scrum'([clave, nombre]) {
    if (!clave || !nombre) salir('Uso: crear-scrum <CLAVE> "<nombre>"');
    const yo = await api('GET', '/myself');
    const p = await api('POST', '/project', {
      key: clave, name: nombre, projectTypeKey: 'software',
      projectTemplateKey: 'com.pyxis.greenhopper.jira:gh-simplified-agility-scrum',
      leadAccountId: yo.accountId,
    });
    console.log(`${p.key}\t${nombre}\thttps://${sitio}/jira/software/projects/${p.key}/boards`);
  },
  async 'borrar-issue'([key]) {
    confirmar();
    await api('DELETE', `/issue/${key}?deleteSubtasks=true`);
    console.log(`${key} borrado`);
  },
  async 'borrar-version'([id]) {
    confirmar();
    await api('DELETE', `/version/${id}`);
    console.log(`versión ${id} borrada`);
  },
};

if (!acciones[orden]) salir(`Orden desconocida. Usa: ${Object.keys(acciones).join(', ')}`);
await acciones[orden](resto.filter((x) => !x.startsWith('--') && resto[resto.indexOf(x) - 1]?.startsWith('--') !== true));
