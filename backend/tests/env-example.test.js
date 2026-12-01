/**
 * T6, item 4: el sistema se instala desde cero con backend/.env.example.
 *
 * La plantilla tiene que nombrar cada variable que el backend lee con
 * process.env.X en src/, aunque sea comentada (# X=), para que quien instala
 * sepa que existe. Antes faltaban 18 (BAJA_SECRET, QR_ENCRYPTION_KEY,
 * QR_DINAMICO_SECRET, FRONTEND_URL...) y MAIL_FROM estaba dos veces (deuda M7).
 *
 * Tambien falla si la plantilla define una variable dos veces o una que el
 * codigo ya no lee (como RESEND_API_KEY, que quedo de cuando se usaba Resend).
 */
const fs = require('fs');
const path = require('path');

const RAIZ = path.join(__dirname, '..');
const PLANTILLA = path.join(RAIZ, '.env.example');

function archivosJs(dir) {
  return fs.readdirSync(dir, { withFileTypes: true }).flatMap((e) => {
    const ruta = path.join(dir, e.name);
    if (e.isDirectory()) return archivosJs(ruta);
    return e.name.endsWith('.js') ? [ruta] : [];
  });
}

function variablesDelCodigo() {
  const nombres = new Set();
  for (const archivo of archivosJs(path.join(RAIZ, 'src'))) {
    const texto = fs.readFileSync(archivo, 'utf8');
    for (const m of texto.matchAll(/process\.env\.([A-Z][A-Z0-9_]*)/g)) nombres.add(m[1]);
  }
  return nombres;
}

function lineasDeLaPlantilla() {
  return fs.readFileSync(PLANTILLA, 'utf8').split(/\r?\n/);
}

// Variables con valor (X=...), sin contar las comentadas.
function definidas() {
  return lineasDeLaPlantilla()
    .map((l) => l.match(/^([A-Z][A-Z0-9_]*)=/))
    .filter(Boolean)
    .map((m) => m[1]);
}

// Variables con valor o comentadas como "# X=".
function nombradas() {
  return new Set(
    lineasDeLaPlantilla()
      .map((l) => l.match(/^#?\s*([A-Z][A-Z0-9_]*)=/))
      .filter(Boolean)
      .map((m) => m[1])
  );
}

describe('backend/.env.example', () => {
  test('should name every variable that the backend reads from process.env', () => {
    // Arrange
    const enPlantilla = nombradas();

    // Act
    const faltan = [...variablesDelCodigo()].filter((v) => !enPlantilla.has(v)).sort();

    // Assert
    expect(faltan).toEqual([]);
  });

  test('should not define the same variable twice', () => {
    // Arrange
    const lista = definidas();

    // Act
    const repetidas = lista.filter((v, i) => lista.indexOf(v) !== i);

    // Assert
    expect(repetidas).toEqual([]);
  });

  test('should only define variables that the backend still reads', () => {
    // Arrange
    const delCodigo = variablesDelCodigo();

    // Act
    const sobran = definidas().filter((v) => !delCodigo.has(v)).sort();

    // Assert
    expect(sobran).toEqual([]);
  });
});
