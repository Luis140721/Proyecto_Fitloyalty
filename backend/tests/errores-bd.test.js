/**
 * lib/errores-bd.js (#99): solo la BD sin responder se convierte en 503
 * DB_UNREACHABLE; cualquier otro error sigue tal cual al errorHandler (500).
 */
const { esErrorDeConexion, errorDeBd } = require('../src/lib/errores-bd');
const { AppError } = require('../src/lib/errors');

const conCodigo = (code, message = 'fallo') => Object.assign(new Error(message), { code });

describe('esErrorDeConexion', () => {
  test.each([
    ['ECONNREFUSED'], ['ECONNRESET'], ['ETIMEDOUT'], ['EPIPE'], ['ENOTFOUND'],
    ['EHOSTUNREACH'], ['ENETUNREACH'], ['EAI_AGAIN'],
    ['08000'], ['08003'], ['08006'], ['08P01'],
    ['57P01'], ['57P02'], ['57P03'], ['53300'],
  ])('should say the database is not answering when the code is %s', (code) => {
    expect(esErrorDeConexion(conCodigo(code))).toBe(true);
  });

  test.each([
    ['Connection terminated unexpectedly'],
    ['timeout exceeded when trying to connect'],
    ['Client has encountered a connection error and is not queryable'],
  ])('should say the database is not answering when pg throws "%s" without a code', (message) => {
    expect(esErrorDeConexion(new Error(message))).toBe(true);
  });

  test.each([
    ['22001', 'el texto no cabe'],
    ['22003', 'valor fuera de rango'],
    ['23505', 'restriccion UNIQUE'],
    ['23503', 'llave foranea'],
    ['42703', 'columna que no existe'],
    ['57P04', 'otra clase 57 que no es corte'],
  ])('should not say the database is down when the code is %s (%s)', (code) => {
    expect(esErrorDeConexion(conCodigo(code))).toBe(false);
  });

  test('should not say the database is down for an error of the code without a code', () => {
    expect(esErrorDeConexion(new TypeError("Cannot read properties of undefined (reading 'id')"))).toBe(false);
  });

  test('should not fail when there is no error', () => {
    expect(esErrorDeConexion(undefined)).toBe(false);
    expect(esErrorDeConexion(null)).toBe(false);
  });
});

describe('errorDeBd', () => {
  test('should answer 503 DB_UNREACHABLE with the message of the route when the database is not answering', () => {
    const e = errorDeBd(conCodigo('ECONNRESET'), 'No pudimos cargar X. Intenta de nuevo.');

    expect(e).toBeInstanceOf(AppError);
    expect(e).toMatchObject({ status: 503, code: 'DB_UNREACHABLE', message: 'No pudimos cargar X. Intenta de nuevo.' });
  });

  test('should return the same error, for the errorHandler to answer 500, when it is not a connection error', () => {
    const original = conCodigo('22003', 'value out of range');

    expect(errorDeBd(original, 'No pudimos cargar X.')).toBe(original);
  });

  test('should return an AppError as it is, even with a connection code', () => {
    const appError = new AppError(409, 'Ya existe', 'DUPLICATE');

    expect(errorDeBd(appError, 'No pudimos cargar X.')).toBe(appError);
  });
});
