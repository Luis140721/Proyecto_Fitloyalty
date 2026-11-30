/**
 * lib/errores-bd.js
 *
 * Que error de la BD se responde 503 «intenta de nuevo» (#99).
 *
 * Antes, el catch de cada ruta convertia CUALQUIER error en 503
 * DB_UNREACHABLE: un valor fuera de rango, un texto que no cabe, una
 * restriccion violada o un fallo del codigo salian como «intenta de nuevo»,
 * la persona reintentaba sin exito y el error real quedaba escondido.
 *
 * Ahora solo es 503 cuando la BD no responde: un error de red de Node, una de
 * las clases de conexion de PostgreSQL (08xxx, 57P01 a 57P03 y 53300) o lo que
 * pg lanza sin codigo cuando se corta la conexion o el pool no la consigue a
 * tiempo. Todo lo demas sigue al errorHandler (500 INTERNAL_ERROR), que lo
 * deja en el log.
 *
 * Es la regla que ya usaban las rutas del plan en miembros.js (#96).
 */
const { AppError } = require('./errors');

const CODIGOS_DE_RED = new Set(['ECONNREFUSED', 'ECONNRESET', 'ETIMEDOUT', 'EPIPE', 'ENOTFOUND', 'EHOSTUNREACH', 'ENETUNREACH', 'EAI_AGAIN']);
const PG_SIN_CONEXION = /Connection terminated|timeout exceeded when trying to connect|Client has encountered a connection error/i;

/** true si lo que fallo es que la BD no responde, no la consulta. */
function esErrorDeConexion(err) {
  const codigo = err && err.code;
  if (codigo) return CODIGOS_DE_RED.has(codigo) || /^08/.test(codigo) || /^57P0[1-3]$/.test(codigo) || codigo === '53300';
  return PG_SIN_CONEXION.test((err && err.message) || '');
}

/**
 * El error que debe lanzar el catch de una ruta: el AppError tal cual, 503
 * DB_UNREACHABLE con `mensaje` si la BD no responde, o el error original para
 * que el errorHandler responda 500.
 *
 *   } catch (err) {
 *     throw errorDeBd(err, 'No pudimos cargar X. Intenta de nuevo.');
 *   }
 */
function errorDeBd(err, mensaje) {
  if (err instanceof AppError) return err;
  if (esErrorDeConexion(err)) return new AppError(503, mensaje, 'DB_UNREACHABLE');
  return err;
}

module.exports = { esErrorDeConexion, errorDeBd };
