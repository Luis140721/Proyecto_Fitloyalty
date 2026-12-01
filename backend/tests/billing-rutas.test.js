/**
 * El módulo de billing (routes/billing.js) funciona solo: estas pruebas arman
 * un servidor de Express con ese módulo y nada más (más el manejador de
 * errores), con la base simulada.
 *
 *   GET /api/billing/trial-status -> estado de la prueba gratis del gimnasio
 *                                    del token (vigente, vencida o suscrito)
 */
const express = require('express');
const request = require('supertest');
const jwt = require('jsonwebtoken');

const mockQuery = jest.fn();
jest.mock('../src/db/db', () => ({ query: (...a) => mockQuery(...a) }));

process.env.JWT_SECRET = 'secreto-de-pruebas';

const billingRouter = require('../src/routes/billing');
const { errorHandler } = require('../src/middleware/errorHandler');
const { establecerBusquedaPersonal } = require('../src/middleware/auth');

// El personal se vuelve a leer en cada petición (middleware/auth.js); aquí se
// simula esa lectura, sin base.
const ROL_BD = { admin: 'ADMINISTRADOR', receptionist: 'RECEPCIONISTA' };
const personal = (id, role, gymId) => jwt.sign({ id, role, gymId }, process.env.JWT_SECRET, { expiresIn: '1h' });
const ADMIN_G7 = personal(1, 'admin', 7);
const RECEP_G9 = personal(2, 'receptionist', 9);

const app = express();
app.use(express.json());
app.use('/api', billingRouter);
app.use(errorHandler);

const DIA = 24 * 60 * 60 * 1000;
const gym = (campos) => ({ id_gimnasio: 7, nombre: 'Gym Siete', activo: true, trial_ends_at: null, ...campos });
const pedir = (tk) => {
  const r = request(app).get('/api/billing/trial-status');
  return tk ? r.set('Authorization', `Bearer ${tk}`) : r;
};

beforeAll(() => {
  establecerBusquedaPersonal((p) => ({ activo: true, id_gimnasio: p.gymId, rol_nombre: ROL_BD[p.role] }));
});
afterAll(() => establecerBusquedaPersonal(null));
beforeEach(() => {
  mockQuery.mockReset();
  jest.spyOn(console, 'error').mockImplementation(() => {});
});
afterEach(() => jest.restoreAllMocks());

describe('GET /api/billing/trial-status, con solo el módulo de billing', () => {
  test('sin token: 401 y no consulta la base', async () => {
    const r = await pedir();
    expect(r.status).toBe(401);
    expect(mockQuery).not.toHaveBeenCalled();
  });

  test('prueba gratis vigente: 200 con los días que quedan, y consulta solo el gimnasio del token', async () => {
    mockQuery.mockResolvedValue({ rows: [gym({ trial_ends_at: new Date(Date.now() + 5 * DIA).toISOString() })] });
    const r = await pedir(ADMIN_G7);
    expect(r.status).toBe(200);
    expect(r.body.gym).toEqual({ id: 7, name: 'Gym Siete', active: true });
    expect(r.body.trial).toMatchObject({ active: true, expired: false, reason: 'trial-activo', daysLeft: 5 });
    expect(mockQuery).toHaveBeenCalledTimes(1);
    expect(mockQuery).toHaveBeenCalledWith(expect.stringMatching(/FROM gimnasio WHERE id_gimnasio = \$1/), [7]);
  });

  test('prueba gratis vencida: expired y 0 días', async () => {
    mockQuery.mockResolvedValue({ rows: [gym({ trial_ends_at: new Date(Date.now() - DIA).toISOString() })] });
    const r = await pedir(ADMIN_G7);
    expect(r.status).toBe(200);
    expect(r.body.trial).toMatchObject({ active: false, expired: true, reason: 'trial-vencido', daysLeft: 0 });
  });

  test('gimnasio suscrito (sin fecha de fin): activo y sin vencimiento', async () => {
    mockQuery.mockResolvedValue({ rows: [gym({ trial_ends_at: null })] });
    const r = await pedir(ADMIN_G7);
    expect(r.body.trial).toEqual({ active: true, expired: false, reason: 'suscrito', endsAt: null, daysLeft: null });
  });

  test('la recepción también lo consulta, y solo el de su gimnasio', async () => {
    mockQuery.mockResolvedValue({ rows: [gym({ id_gimnasio: 9, nombre: 'Gym Nueve' })] });
    const r = await pedir(RECEP_G9);
    expect(r.status).toBe(200);
    expect(r.body.gym).toEqual({ id: 9, name: 'Gym Nueve', active: true });
    expect(mockQuery.mock.calls[0][1]).toEqual([9]);
  });

  test('gimnasio que no existe: 404 GYM_NOT_FOUND', async () => {
    mockQuery.mockResolvedValue({ rows: [] });
    const r = await pedir(ADMIN_G7);
    expect(r.status).toBe(404);
    expect(r.body.code).toBe('GYM_NOT_FOUND');
  });

  test('la base no responde: 503 DB_UNREACHABLE', async () => {
    mockQuery.mockRejectedValue(new Error('conexión perdida'));
    const r = await pedir(ADMIN_G7);
    expect(r.status).toBe(503);
    expect(r.body.code).toBe('DB_UNREACHABLE');
  });
});
