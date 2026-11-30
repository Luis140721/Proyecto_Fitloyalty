import { Link, Navigate, useLocation } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';

export default function ProtectedRoute({ roles, children }) {
  const { user, loading, ready, sinVerificar, reintentando, reintentarSesion } = useAuth();
  const location = useLocation();

  // 1) Mientras revalidamos la sesión, mostrar spinner. NUNCA redirigir a /login
  //    aquí, porque si guardamos token en localStorage todavía estamos logueados.
  if (loading && !ready) {
    // role="status" y su nombre: el lector de pantalla anuncia la carga y los
    // tests lo encuentran con getByRole.
    return <div className="boot-shell"><div className="spinner" role="status" aria-label="Cargando" /></div>;
  }

  // 2) Hay token pero /auth/me no respondió (red, 503): la sesión puede seguir
  //    vigente. Se ofrece reintentar en vez de mandar al login y perder la
  //    pantalla (#98).
  if (!user && sinVerificar) {
    return (
      <div className="boot-shell">
        <div className="alert alert-warning" role="alert" style={{ maxWidth: 420 }}>
          <span className="material-symbols-outlined icon" aria-hidden="true">{sinVerificar === 'servidor' ? 'cloud_off' : 'wifi_off'}</span>
          <div>
            <p style={{ margin: '0 0 12px' }}>
              {sinVerificar === 'servidor'
                ? 'No pudimos comprobar tu sesión: el servidor no respondió bien. Intenta de nuevo en un momento.'
                : 'No pudimos comprobar tu sesión. Revisa tu conexión e intenta de nuevo.'}
            </p>
            <div style={{ display: 'flex', gap: 12, alignItems: 'center', flexWrap: 'wrap' }}>
              <button type="button" className="btn btn-primary" onClick={reintentarSesion} disabled={reintentando}>
                {reintentando ? 'Comprobando…' : 'Reintentar'}
              </button>
              {/* Salida para quien prefiere entrar de nuevo o no tiene red por un rato. */}
              <Link to="/login" state={{ from: location.pathname }}>Ir al inicio de sesión</Link>
            </div>
          </div>
        </div>
      </div>
    );
  }

  // 3) Tras revalidar: si NO hay user (token inválido/expirado), a login.
  if (!user) {
    return <Navigate to="/login" state={{ from: location.pathname }} replace />;
  }

  // El backend puede devolver `role`, `rol` o `rol_nombre`.
  // El AuthContext ya normaliza a `user.role` ∈ {admin, receptionist, trainer}.
  const userRole = user.role || user.rol || user.rol_nombre;

  if (roles && !roles.includes(userRole)) {
    // Mantener al usuario en una ruta a la que sí tiene acceso,
    // en vez de devolverlo al landing. Solo lo mandamos a /login si
    // ni siquiera puede entrar al panel.
    return <Navigate to="/admin/checkin" replace />;
  }

  return children;
}
