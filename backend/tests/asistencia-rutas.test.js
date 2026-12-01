/**
 * El módulo de asistencia (routes/asistencia.js) funciona solo: estas pruebas
 * arman un servidor de Express con ese módulo y nada más (más el manejador de
 * errores), con la base simulada.
 *
 *   GET /api/asistencia -> los últimos 50 ingresos válidos del gimnasio del
 *                          token, con el total y los de hoy; solo para el personal
 */
const express = require('express');
const request = require('supertest');
const jwt = require('jsonwebtoken');

const mockQuery = jest.fn();
jest.mock('../src/db/db', () => ({ query: (...a) => mockQuery(...a) }));

process.env.JWT_SECRET = 'secreto-de-pruebas';

const asistenciaRouter = require('../src/routes/asistencia');
const { errorHandler } = require('../src/middleware/errorHandler');
const { establecerBusquedaPersonal } = require('../src/middleware/auth');

const ROL_BD = { admin: 'ADMINISTRADOR', receptionist: 'RECEPCIONISTA' };
const personal = (id, role, gymId) => jwt.sign({ id, role, gymId }, process.env.JWT_SECRET, { expiresIn: '1h' });
const ADMIN_G7 = personal(1, 'admin', 7);
const RECEP_G9 = personal(2, 'receptionist', 9);
const MIEMBRO_G7 = jwt.sign({ id: 5, role: 'cliente', idMiembro: 5, gymId: 7 }, process.env.JWT_SECRET, { expiresIn: '1h' });

const app = express();
app.use(express.json());
app.use('/api/asistencia', asistenciaRouter);
app.use(errorHandler);

const INGRESO = { miembro: 'Ana', documento: '1012345678', fecha_hora: '2026-11-30T13:00:00.000Z', metodo: 'QR' };
const pedir = (tk) => {
  const r = request(app).get('/api/asistencia');
  return tk ? r.set('Authorization', `Bearer ${tk}`) : r;
};

beforeAll(() => {
  establecerBusquedaPersonal((p) => ({ activo: true, id_gimnasio: p.gymId, rol_nombre: ROL_BD[p.role] }));
});
afterAll(() => establecerBusquedaPersonal(null));
beforeEach(() => {
  mockQuery.mockReset();
  mockQuery.mockImplementation(async (sql) => {
    if (/COUNT\(\*\)/i.test(sql)) return { rows: [{ total: 3, hoy: 1 }] };
    return { rows: [INGRESO] };
  });
  jest.spyOn(console, 'error').mockImplementation(() => {});
});
afterEach(() => jest.restoreAllMocks());

describe('GET /api/asistencia, con solo el módulo de asistencia', () => {
  test('sin token: 401', async () => {
    expect((await pedir()).status).toBe(401);
    expect(mockQuery).not.toHaveBeenCalled();
  });

  test('el token de un miembro (app): 403, porque trae nombres y documentos', async () => {
    expect((await pedir(MIEMBRO_G7)).status).toBe(403);
    expect(mockQuery).not.toHaveBeenCalled();
  });

  test('el personal: 200 con los ingresos, el total y los de hoy, solo de su gimnasio', async () => {
    const r = await pedir(ADMIN_G7);
    expect(r.status).toBe(200);
    expect(r.body).toEqual({ asistencias: [INGRESO], total: 3, hoy: 1 });
    expect(mockQuery).toHaveBeenCalledTimes(2);
    for (const [sql, params] of mockQuery.mock.calls) {
      expect(sql).toMatch(/c\.id_gimnasio = \$1 AND c\.valido = TRUE/);
      expect(params).toEqual([7]);
    }
  });

  test('la recepción de otro gimnasio solo consulta el suyo', async () => {
    await pedir(RECEP_G9);
    expect(mockQuery.mock.calls.map((c) => c[1])).toEqual([[9], [9]]);
  });

  test('la base no responde: 503 DB_UNREACHABLE', async () => {
    mockQuery.mockRejectedValue(new Error('conexión perdida'));
    const r = await pedir(ADMIN_G7);
    expect(r.status).toBe(503);
    expect(r.body.code).toBe('DB_UNREACHABLE');
  });
});
