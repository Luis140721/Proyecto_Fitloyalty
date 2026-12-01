/**
 * El módulo de preferencias (routes/preferencias.js) funciona solo: estas
 * pruebas arman un servidor de Express con ese módulo y nada más (más el
 * manejador de errores), contra la base falsa con estado de
 * tests/helpers/bd-falsa-legal.js.
 *
 *   GET/PATCH /api/cliente/preferencias -> el miembro acepta o cancela los
 *                                          mensajes comerciales (Ley 2300)
 *   GET/POST  /api/baja/:token          -> enlace público de baja
 *
 * El detalle de las reglas de la Ley 2300 está en ley2300-preferencias.test.js,
 * que prueba este módulo junto con el de miembros y el del contrato.
 */
const express = require('express');
const request = require('supertest');
const jwt = require('jsonwebtoken');
const { crearBdFalsa } = require('./helpers/bd-falsa-legal');

let mockBd;
jest.mock('../src/db/db', () => ({
  query: (...a) => mockBd.query(...a),
  connect: () => mockBd.connect(),
}));

process.env.JWT_SECRET = 'secreto-de-pruebas';

const preferenciasRouter = require('../src/routes/preferencias');
const { errorHandler } = require('../src/middleware/errorHandler');
const { establecerBusquedaPersonal } = require('../src/middleware/auth');
const { tokenBaja } = require('../src/lib/baja-mensajes');

const GYM_A = 7;
const cliente = (idMiembro, gymId) => jwt.sign({ role: 'cliente', idMiembro, gymId }, process.env.JWT_SECRET, { expiresIn: '1h' });
const RECEP_A = jwt.sign({ id: 21, role: 'receptionist', gymId: GYM_A }, process.env.JWT_SECRET, { expiresIn: '1h' });

const app = express();
app.use(express.json());
app.use('/api', preferenciasRouter);
app.use(errorHandler);

const comercialesDe = (id) => mockBd.autorizaciones.filter((a) => a.id_miembro === id && a.tipo === 'MENSAJES_COMERCIALES');

beforeAll(() => {
  establecerBusquedaPersonal((p) => ({ activo: true, id_gimnasio: p.gymId, rol_nombre: 'RECEPCIONISTA' }));
});
afterAll(() => establecerBusquedaPersonal(null));
beforeEach(() => {
  mockBd = crearBdFalsa();
  mockBd.agregarGimnasio({ id_gimnasio: GYM_A, nombre: 'Gym A', telefono: '6011111111', email: 'pqr@gyma.co' });
  mockBd.agregarMiembro({ id_miembro: 50, id_gimnasio: GYM_A, nombre: 'Luis Perez', fecha_nacimiento: '1996-01-15' });
  jest.spyOn(console, 'error').mockImplementation(() => {});
});
afterEach(() => jest.restoreAllMocks());

describe('app del miembro: /api/cliente/preferencias, con solo el módulo de preferencias', () => {
  test('sin token: 401; con el token del personal: 403', async () => {
    expect((await request(app).get('/api/cliente/preferencias')).status).toBe(401);
    expect((await request(app).get('/api/cliente/preferencias').set('Authorization', `Bearer ${RECEP_A}`)).status).toBe(403);
  });

  test('el miembro ve que por defecto no acepta mensajes comerciales', async () => {
    const r = await request(app).get('/api/cliente/preferencias').set('Authorization', `Bearer ${cliente(50, GYM_A)}`);
    expect(r.status).toBe(200);
    expect(r.body.preferencias).toMatchObject({ aceptaComerciales: false, canalesAutorizados: [] });
    expect(r.body.puede_aceptar).toBe(true);
  });

  test('el miembro acepta por WhatsApp y queda la constancia con canal APP', async () => {
    const r = await request(app).patch('/api/cliente/preferencias')
      .set('Authorization', `Bearer ${cliente(50, GYM_A)}`)
      .send({ aceptaComerciales: true, canalesAutorizados: ['WHATSAPP'] });
    expect(r.status).toBe(200);
    expect(r.body).toMatchObject({ cambio: true, preferencias: { aceptaComerciales: true, canalesAutorizados: ['WHATSAPP'] } });
    expect(comercialesDe(50)).toEqual([expect.objectContaining({ otorgada: true, canal: 'APP', id_gimnasio: GYM_A })]);
  });

  test('cuerpo vacío: 400 y no escribe nada', async () => {
    const r = await request(app).patch('/api/cliente/preferencias').set('Authorization', `Bearer ${cliente(50, GYM_A)}`).send({});
    expect(r.status).toBe(400);
    expect(comercialesDe(50)).toHaveLength(0);
  });
});

describe('enlace público de baja: /api/baja/:token, con solo el módulo de preferencias', () => {
  beforeEach(() => {
    mockBd.agregarAutorizacion({ id_miembro: 50, id_gimnasio: GYM_A, tipo: 'MENSAJES_COMERCIALES', otorgada: true, canales_autorizados: ['WHATSAPP'], version_texto: 'v2' });
  });

  test('GET muestra solo el primer nombre y el gimnasio, y no cambia nada', async () => {
    const r = await request(app).get(`/api/baja/${tokenBaja(50, GYM_A)}`);
    expect(r.status).toBe(200);
    expect(r.body).toEqual({ nombre: 'Luis', gimnasio: 'Gym A', aceptaComerciales: true });
    expect(comercialesDe(50)).toHaveLength(1);
  });

  test('POST da de baja y deja la constancia con canal ENLACE', async () => {
    const r = await request(app).post(`/api/baja/${tokenBaja(50, GYM_A)}`);
    expect(r.status).toBe(200);
    expect(r.body).toMatchObject({ cambio: true, aceptaComerciales: false });
    expect(comercialesDe(50).pop()).toMatchObject({ otorgada: false, canal: 'ENLACE' });
  });

  test('un enlace con la firma alterada: 404 ENLACE_INVALIDO y no escribe nada', async () => {
    const r = await request(app).post(`/api/baja/${tokenBaja(50, GYM_A).slice(0, -2)}xx`);
    expect(r.status).toBe(404);
    expect(r.body.code).toBe('ENLACE_INVALIDO');
    expect(comercialesDe(50)).toHaveLength(1);
  });
});
