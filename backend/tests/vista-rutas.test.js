/**
 * El módulo de la vista de miembros activos (routes/vista.js) funciona solo:
 * estas pruebas arman un servidor de Express con ese módulo y nada más (más el
 * manejador de errores), con la base simulada.
 *
 *   GET /api/vista/miembros-activos -> lista paginada desde la vista
 *                                      vista_miembros_activos, solo del
 *                                      gimnasio del token y solo para el personal
 */
const express = require('express');
const request = require('supertest');
const jwt = require('jsonwebtoken');

const mockQuery = jest.fn();
jest.mock('../src/db/db', () => ({ query: (...a) => mockQuery(...a) }));

process.env.JWT_SECRET = 'secreto-de-pruebas';

const vistaRouter = require('../src/routes/vista');
const { errorHandler } = require('../src/middleware/errorHandler');
const { establecerBusquedaPersonal } = require('../src/middleware/auth');

const ROL_BD = { admin: 'ADMINISTRADOR', receptionist: 'RECEPCIONISTA' };
const personal = (id, role, gymId) => jwt.sign({ id, role, gymId }, process.env.JWT_SECRET, { expiresIn: '1h' });
const ADMIN_G7 = personal(1, 'admin', 7);
const RECEP_G9 = personal(2, 'receptionist', 9);
const MIEMBRO_G7 = jwt.sign({ id: 5, role: 'cliente', idMiembro: 5, gymId: 7 }, process.env.JWT_SECRET, { expiresIn: '1h' });

const app = express();
app.use(express.json());
app.use('/api/vista', vistaRouter);
app.use(errorHandler);

const pedir = (url, tk) => {
  const r = request(app).get(url);
  return tk ? r.set('Authorization', `Bearer ${tk}`) : r;
};

beforeAll(() => {
  establecerBusquedaPersonal((p) => ({ activo: true, id_gimnasio: p.gymId, rol_nombre: ROL_BD[p.role] }));
});
afterAll(() => establecerBusquedaPersonal(null));
beforeEach(() => {
  mockQuery.mockReset();
  mockQuery.mockImplementation(async (sql) => {
    if (/COUNT\(\*\)/i.test(sql)) return { rows: [{ total: 2 }] };
    return { rows: [{ nombre: 'Ana' }, { nombre: 'Beto' }] };
  });
  jest.spyOn(console, 'error').mockImplementation(() => {});
});
afterEach(() => jest.restoreAllMocks());

describe('GET /api/vista/miembros-activos, con solo el módulo de la vista', () => {
  test('sin token: 401', async () => {
    expect((await pedir('/api/vista/miembros-activos')).status).toBe(401);
    expect(mockQuery).not.toHaveBeenCalled();
  });

  test('el token de un miembro (app): 403, porque la lista trae teléfonos y correos', async () => {
    expect((await pedir('/api/vista/miembros-activos', MIEMBRO_G7)).status).toBe(403);
    expect(mockQuery).not.toHaveBeenCalled();
  });

  test('el personal: 200 con la lista, el total y la página, solo de su gimnasio', async () => {
    const r = await pedir('/api/vista/miembros-activos', ADMIN_G7);
    expect(r.status).toBe(200);
    expect(r.body).toEqual({ miembros: [{ nombre: 'Ana' }, { nombre: 'Beto' }], total: 2, page: 0, pageSize: 10 });
    expect(mockQuery.mock.calls[0]).toEqual([expect.stringMatching(/FROM vista_miembros_activos WHERE id_gimnasio = \$1/), [7]]);
    expect(mockQuery.mock.calls[1][1]).toEqual([7, 10, 0]);
  });

  test('la recepción de otro gimnasio solo consulta el suyo', async () => {
    await pedir('/api/vista/miembros-activos', RECEP_G9);
    expect(mockQuery.mock.calls.map((c) => c[1][0])).toEqual([9, 9]);
  });

  test('página y tamaño: el tamaño se limita a 100', async () => {
    const r = await pedir('/api/vista/miembros-activos?page=2&pageSize=500', ADMIN_G7);
    expect(r.body).toMatchObject({ page: 2, pageSize: 100 });
    expect(mockQuery.mock.calls[1][1]).toEqual([7, 100, 200]);
  });

  test('la base no responde: 503 DB_UNREACHABLE', async () => {
    mockQuery.mockRejectedValue(new Error('conexión perdida'));
    const r = await pedir('/api/vista/miembros-activos', ADMIN_G7);
    expect(r.status).toBe(503);
    expect(r.body.code).toBe('DB_UNREACHABLE');
  });
});
