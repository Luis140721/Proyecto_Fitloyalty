import { Link, useNavigate } from 'react-router-dom';
import Logo from '../components/Logo';
import BotonVolverArriba from '../components/BotonVolverArriba';
import '../styles/landing.css';

const SOLUTIONS = [
  {
    icon: 'account_balance',
    title: 'Control de pagos',
    text: 'Registra cada pago en la ficha del miembro (efectivo, transferencia o Nequi) y mira en el panel los cobros del mes y quién está al día. Todo en pesos colombianos.',
    span: 'wide',
  },
  {
    icon: 'qr_code_scanner',
    title: 'Accesos con QR',
    text: 'Genera pases únicos dinámicos en la app del socio. Olvida la lista y deja que el QR se encargue de la entrada.',
    span: 'narrow',
  },
  {
    icon: 'tune',
    title: 'Perfiles detallados',
    text: 'Información al día: plan, vencimiento, pagos y autorizaciones de cada miembro. Todo a un clic de distancia.',
    span: 'narrow',
  },
  {
    icon: 'storefront',
    title: 'Cada gimnasio, aparte',
    text: 'Cada gimnasio ve solo sus datos, y tu equipo entra con permisos por rol: administrador o recepción. Varias sedes bajo una misma cuenta: próximamente.',
    span: 'wide',
  },
];

const PAINS = [
  { icon: 'close', title: 'Cobros a mano cada mes', text: 'Persiguiendo pagos por WhatsApp y contando billetes. Una hora cada día.' },
  { icon: 'close', title: 'Lista en papel y celular', text: 'Quiénes deben, quiénes vencieron y quién lleva 2 meses sin venir. Imposible saberlo.' },
  { icon: 'close', title: 'No sabes si está al día', text: 'Dejas entrar, el mes siguiente no paga y nadie entendió por qué.' },
  { icon: 'close', title: 'Cuentas claras no en Excel', text: 'Cuatro hojas distintas, tres versiones distintas y al final nadie sabe cuánto entró.' },
];

const STEPS = [
  { num: '01', title: 'Crea tu gimnasio', text: 'En menos de 2 minutos: los datos de tu gimnasio, tu nombre, tu correo y una contraseña. Sin tarjeta de crédito.', time: '~ 2 min' },
  { num: '02', title: 'Agrega tus miembros', text: 'Regístralos uno a uno con su plan y su pago. Cada quien recibe su QR automático.', time: '~ 5 min' },
  { num: '03', title: 'Registra pagos y entradas', text: 'Anota cada pago en la ficha y escanea el QR desde el celular o el computador. Listo.', time: '~ 3 min' },
];

const PRICING = [
  {
    name: 'Prueba 14 días',
    price: '$0',
    period: 'Cancela cuando quieras',
    featured: false,
    tag: 'Gratis',
    features: [
      'Todas las funciones del panel',
      'QR de acceso ilimitado',
      'Registro de pagos en COP',
      'Reportes de asistencia',
      'App para tus miembros',
    ],
    cta: 'Empezar gratis',
    note: 'No pedimos tarjeta',
  },
  {
    name: 'Plan Gimnasio',
    price: '$39.900',
    period: 'COP / mes',
    featured: true,
    tag: 'Recomendado',
    features: [
      'Miembros ilimitados',
      'Roles: dueño, administrador y recepción',
      'Multi-sede (próximamente)',
      'Campañas y retos para tus miembros',
      'Exporta tus datos en CSV',
    ],
    cta: 'Probar 14 días',
    note: 'Pago en línea: próximamente',
  },
];

const FAQ = [
  { q: '¿Necesito conocimientos técnicos?', a: 'No. Si sabes mandar audios de WhatsApp, sabes usar FitLoyalty. Te guiamos paso a paso al activar tu gimnasio.' },
  { q: '¿Cómo recibo el dinero de las mensualidades?', a: 'Tus miembros te pagan como siempre: en efectivo, por transferencia o por Nequi. Tú registras el pago en su ficha y FitLoyalty te dice quién está al día y a quién le vence el plan. FitLoyalty no toca tu dinero.' },
  { q: '¿Y si tengo muchos miembros?', a: 'Empieza con la prueba gratis de 14 días, con todas las funciones. El plan Gimnasio no tiene límite de miembros.' },
  { q: '¿Funciona en mi celular?', a: 'Sí. El panel funciona en cualquier celular moderno o computador con navegador: tú no instalas nada. Tus miembros usan la app de FitLoyalty para Android.' },
  { q: '¿Cómo cancelo?', a: 'Si dejas de usarlo, no te cobramos nada: no pedimos tarjeta. Y si quieres borrar tu gimnasio y sus datos, lo haces en «Eliminar cuenta», al pie de esta página, confirmando tu contraseña.' },
];

function HeroMock() {
  return (
    <div className="hero-mock" aria-hidden="true">
      <div className="hero-mock-bar"><span/><span/><span/></div>
      <div className="hero-mock-grid">
        <div className="hero-mock-tile uv">
          <h5>Miembros activos</h5>
          <strong>148</strong>
        </div>
        <div className="hero-mock-tile">
          <h5>Ingresos del mes</h5>
          <strong>$4.92M</strong>
        </div>
        <div className="hero-mock-chart">
          <svg viewBox="0 0 320 110" preserveAspectRatio="none">
            <defs>
              <linearGradient id="hp-fill" x1="0" x2="0" y1="0" y2="1">
                <stop offset="0%" stopColor="#7C5CE6" stopOpacity="0.45" />
                <stop offset="100%" stopColor="#7C5CE6" stopOpacity="0" />
              </linearGradient>
            </defs>
            <path
              d="M0 90 L40 70 L80 80 L120 50 L160 55 L200 30 L240 35 L280 15 L320 20 L320 110 L0 110 Z"
              fill="url(#hp-fill)"
            />
            <path
              d="M0 90 L40 70 L80 80 L120 50 L160 55 L200 30 L240 35 L280 15 L320 20"
              fill="none"
              stroke="#7C5CE6"
              strokeWidth="2"
            />
          </svg>
        </div>
      </div>
    </div>
  );
}

export default function LandingPage() {
  const navigate = useNavigate();

  return (
    <div className="landing-page">
      {/* ---------- HEADER ---------- */}
      <header className="landing-header">
        <Link to="/" className="landing-brand" aria-label="Inicio FitLoyalty">
          <Logo height={32} />
        </Link>
        <nav className="landing-nav" aria-label="Navegación principal">
          <a className="landing-nav-link" href="#solucion">Solución</a>
          <a className="landing-nav-link" href="#como-funciona">Cómo funciona</a>
          <a className="landing-nav-link" href="#planes">Planes</a>
          <a className="landing-nav-link" href="#faq">FAQ</a>
          <Link className="btn btn-secondary btn-sm" to="/login">Iniciar sesión</Link>
          <Link className="btn btn-primary btn-sm" to="/register-owner">Crear cuenta</Link>
        </nav>
      </header>

      {/* ---------- HERO ---------- */}
      <section className="landing-hero">
        {/* Foto de la sala como fondo: se funde con la página hacia la izquierda y hacia abajo. */}
        <div className="hero-backdrop" aria-hidden="true">
          <img
            src="/images/landing/sala-960.webp"
            srcSet="/images/landing/sala-480.webp 480w, /images/landing/sala-960.webp 960w"
            sizes="(max-width: 960px) 100vw, 62vw"
            width="960"
            height="1280"
            alt=""
            decoding="async"
            // Es lo mas grande que se ve al entrar: que el navegador la pida primero.
            fetchpriority="high"
          />
        </div>
        <div>
          <div className="hero-eyebrow">
            <span className="dot" />
            <span>Diseñado para gimnasios pequeños de <strong>Colombia</strong></span>
          </div>
          <h1 className="hero-title">
            El motor de tu <em>gimnasio</em>, sin enredos ni listas en papel.
          </h1>
          <p className="hero-lead">
            FitLoyalty lleva las mensualidades de tus miembros en COP, le entrega un QR único a cada uno y te
            deja saber quién está al día desde un solo panel. Piénsalo como un asistente que conoce a todos tus clientes.
          </p>
          <div className="hero-cta">
            <Link className="btn btn-primary btn-lg" to="/register-owner">
              Empieza gratis 14 días
              <span className="material-symbols-outlined icon" aria-hidden="true">arrow_forward</span>
            </Link>
            <Link className="btn btn-secondary btn-lg" to="/login">
              Ya tengo cuenta
            </Link>
          </div>
          <div className="hero-cap">
            No pedimos tarjeta · Cancela cuando quieras · Listo en menos de 10 minutos
          </div>
          <ul className="hero-proof" aria-label="Cifras medidas">
            <li>
              <span className="hero-proof-num">2 pasos</span>
              para registrar un ingreso, probado con 3 personas
            </li>
            <li>
              <span className="hero-proof-num">&lt; 2 s</span>
              para registrar un ingreso: 13 ms en el servidor, medido en local con 200 miembros
            </li>
            <li>
              <span className="hero-proof-num">100&nbsp;%</span>
              disponible de 5:00 a 22:00 en la semana medida
            </li>
          </ul>
        </div>
        {/* El panel de muestra y dos avisos flotan sobre la foto. Son decorativos. */}
        <div className="hero-visual" aria-hidden="true">
          <div className="hero-chip hero-chip--ingreso">
            <span className="material-symbols-outlined icon" aria-hidden="true">check_circle</span>
            <span className="hero-chip__text">
              <strong>Ingreso registrado</strong>
              <small>Camila R. · QR · hace 1 min</small>
            </span>
          </div>
          <HeroMock />
          <div className="hero-chip hero-chip--aviso">
            <span className="material-symbols-outlined icon" aria-hidden="true">notifications_active</span>
            <span className="hero-chip__text">
              <strong>3 planes vencen esta semana</strong>
              <small>Avisos programados</small>
            </span>
          </div>
        </div>
      </section>

      {/* ---------- DOLOR ---------- */}
      <section className="section" aria-labelledby="pain-title">
        <span className="section-eyebrow">EL PROBLEMA</span>
        <h2 className="section-title" id="pain-title">
          ¿Te suena conocido?
        </h2>
        <p className="section-lead">
          Estos son los cuatro problemas que más cuentan los dueños de gimnasios pequeños.
        </p>
        <div className="pain-grid">
          {PAINS.map((p, i) => (
            <article className="pain-card" key={i}>
              <div className="x"><span className="material-symbols-outlined icon" aria-hidden="true">{p.icon}</span></div>
              <h3>{p.title}</h3>
              <p>{p.text}</p>
            </article>
          ))}
        </div>
      </section>

      {/* ---------- SOLUCIÓN (zig-zag) ---------- */}
      <section className="section" id="solucion" aria-labelledby="sol-title">
        <span className="section-eyebrow">LA SOLUCIÓN</span>
        <h2 className="section-title" id="sol-title">
          Todo lo que tu gimnasio necesita, en un solo lugar.
        </h2>
        <p className="section-lead">
          Cada módulo está pensado para una tarea específica. Si lo combinas con tus métodos actuales en menos de una
          semana ya estás funcionando sin estrés.
        </p>
        <div className="solution-grid">
          {SOLUTIONS.map((s, i) => (
            <article
              className={`solution-card glass-card s-pos-${i + 1}`}
              key={i}
            >
              <div className="solution-card__icon">
                <span className="material-symbols-outlined icon" aria-hidden="true">{s.icon}</span>
              </div>
              <h3>{s.title}</h3>
              <p>{s.text}</p>
            </article>
          ))}
        </div>
      </section>

      {/* ---------- EN TU SALA (fotos) ---------- */}
      <section className="section sala" aria-labelledby="fotos-title">
        <span className="section-eyebrow">EN TU SALA</span>
        <h2 className="section-title" id="fotos-title">
          Tú atiendes la sala. FitLoyalty lleva el resto.
        </h2>
        <p className="section-lead">
          Ingresos, vencimientos y retos al día, mientras tus miembros entrenan.
        </p>
        {/* Collage: cada foto se funde con la página y lleva su función debajo. Los avisos son decorativos. */}
        {/* role="list": con list-style: none, Safari deja de anunciar la lista. */}
        <ul className="sala-collage" role="list">
          <li className="sala-item sala-item--ingreso">
            <div className="sala-item__photo">
              <img
                src="/images/landing/prensa-960.webp"
                srcSet="/images/landing/prensa-480.webp 480w, /images/landing/prensa-960.webp 960w"
                sizes="(max-width: 860px) 100vw, 39vw"
                width="960"
                height="1280"
                alt="Prensa de piernas en la zona de pesas de un gimnasio"
                loading="lazy"
                decoding="async"
              />
            </div>
            <div className="sala-chip sala-chip--ingreso" aria-hidden="true">
              <span className="material-symbols-outlined icon" aria-hidden="true">check_circle</span>
              <span className="sala-chip__text">
                <strong>Ingreso registrado</strong>
                <small>Plan al día · QR</small>
              </span>
            </div>
            <div className="sala-item__text">
              <div className="sala-item__head">
                <span className="sala-item__icon"><span className="material-symbols-outlined icon" aria-hidden="true">qr_code_scanner</span></span>
                <h3>Ingreso con QR</h3>
              </div>
              <p>Cada miembro entra con su código, sin listas en papel.</p>
            </div>
          </li>

          <li className="sala-item sala-item--reto">
            <div className="sala-item__photo">
              <img
                src="/images/landing/boxeo-960.webp"
                srcSet="/images/landing/boxeo-480.webp 480w, /images/landing/boxeo-960.webp 960w"
                sizes="(max-width: 860px) 100vw, 39vw"
                width="960"
                height="1280"
                alt="Guantes de boxeo colgados sobre un saco en un gimnasio"
                loading="lazy"
                decoding="async"
              />
            </div>
            <div className="sala-chip sala-chip--reto" aria-hidden="true">
              <span className="material-symbols-outlined icon" aria-hidden="true">emoji_events</span>
              <span className="sala-chip__text">
                <strong>Reto de noviembre</strong>
                <small>8 de 12 asistencias</small>
                <span className="sala-chip__bar"><span /></span>
              </span>
            </div>
            <div className="sala-item__text">
              <div className="sala-item__head">
                <span className="sala-item__icon"><span className="material-symbols-outlined icon" aria-hidden="true">emoji_events</span></span>
                <h3>Retos de asistencia</h3>
              </div>
              <p>Metas del mes que dan un motivo para volver.</p>
            </div>
          </li>

          <li className="sala-item sala-item--aviso">
            <div className="sala-item__photo">
              <img
                src="/images/landing/multipower-960.webp"
                srcSet="/images/landing/multipower-480.webp 480w, /images/landing/multipower-960.webp 960w"
                sizes="(max-width: 860px) 100vw, 39vw"
                width="960"
                height="1280"
                alt="Máquina multipower frente al espejo de un gimnasio"
                loading="lazy"
                decoding="async"
              />
            </div>
            <div className="sala-chip sala-chip--aviso" aria-hidden="true">
              <span className="material-symbols-outlined icon" aria-hidden="true">notifications_active</span>
              <span className="sala-chip__text">
                <strong>Vence en 3 días</strong>
                <small>Aviso enviado por WhatsApp</small>
              </span>
            </div>
            <div className="sala-item__text">
              <div className="sala-item__head">
                <span className="sala-item__icon"><span className="material-symbols-outlined icon" aria-hidden="true">notifications_active</span></span>
                <h3>Avisos de vencimiento</h3>
              </div>
              <p>El aviso sale antes de que el plan venza.</p>
            </div>
          </li>
        </ul>
      </section>

      {/* ---------- CÓMO FUNCIONA ---------- */}
      <section className="section" id="como-funciona" aria-labelledby="how-title">
        <span className="section-eyebrow">CÓMO FUNCIONA</span>
        <h2 className="section-title" id="how-title">
          De cero a operando en menos de 10 minutos.
        </h2>
        <p className="section-lead">
          Sin tarjeta, sin instalar nada, sin enredos. Te guiamos paso a paso.
        </p>
        <div className="howto-steps">
          {STEPS.map((s, i) => (
            <article className="howto-step" key={i}>
              <div className="howto-step-num">{s.num}</div>
              <h3>{s.title}</h3>
              <p>{s.text}</p>
              <span className="howto-time">⏱ {s.time}</span>
            </article>
          ))}
        </div>
      </section>

      {/* ---------- PLANES ---------- */}
      <section className="section" id="planes" aria-labelledby="planes-title">
        <span className="section-eyebrow">PLANES</span>
        <h2 className="section-title" id="planes-title">
          Empieza gratis. Crece cuando quieras.
        </h2>
        <p className="section-lead">
          Sin contratos, sin cláusulas, sin letra pequeña. Si te sirve, te quedas.
        </p>
        <div className="pricing-grid">
          {PRICING.map((p, i) => (
            <article className={`pricing-card${p.featured ? ' featured' : ''}`} key={i}>
              <span className={`pricing-tag ${p.featured ? 'featured' : 'muted'}`}>{p.tag}</span>
              <span className="pricing-name">{p.name}</span>
              <div className="pricing-price">
                <span className="pricing-amount">{p.price}</span>
                <span className="pricing-period">{p.period}</span>
              </div>
              <ul className="pricing-list">
                {p.features.map((f, j) => (
                  <li key={j}><span className="material-symbols-outlined icon" aria-hidden="true">check</span>{f}</li>
                ))}
              </ul>
              <button
                className={`btn ${p.featured ? 'btn-primary' : 'btn-secondary'} btn-block btn-lg`}
                onClick={() => navigate('/register-owner')}
              >
                {p.cta}
              </button>
              <span className="pricing-note">{p.note}</span>
            </article>
          ))}
        </div>
      </section>


      {/* ---------- FAQ ---------- */}
      <section className="section" id="faq" aria-labelledby="faq-title">
        <span className="section-eyebrow">PREGUNTAS FRECUENTES</span>
        <h2 className="section-title" id="faq-title">
          Lo que siempre nos preguntan.
        </h2>
        <div className="faq-list">
          {FAQ.map((f, i) => (
            <details className="faq-item" key={i}>
              <summary>{f.q}</summary>
              <p>{f.a}</p>
            </details>
          ))}
        </div>
      </section>

      {/* ---------- FINAL CTA ---------- */}
      <section className="landing-final">
        <h2>Ten tu gimnasio al día desde hoy.</h2>
        <p>Crea tu gimnasio gratis. Sin tarjeta. En menos de 2 minutos.</p>
        <button
          className="btn btn-primary btn-lg"
          onClick={() => navigate('/register-owner')}
        >
          Empezar gratis 14 días
          <span className="material-symbols-outlined icon" aria-hidden="true">arrow_forward</span>
        </button>
      </section>

      {/* ---------- FOOTER ---------- */}
      <footer className="landing-footer">
        <div className="footer-cols">
          <div>
            <Link to="/" className="landing-brand" aria-label="Inicio FitLoyalty">
              <Logo height={28} />
            </Link>
            <p className="footer-tag">
              La herramienta hecha en Colombia para los gimnasios pequeños que quieren crecer sin volverse locos
              con los cobros.
            </p>
          </div>
          <div>
            <div className="footer-title">Producto</div>
            <Link to="/login">Iniciar sesión</Link>
            <Link to="/register-owner">Crear cuenta</Link>
            <a href="#planes">Planes</a>
          </div>
          <div>
            <div className="footer-title">Empresa</div>
            <a href="#solucion">Cómo funciona</a>
            <a href="#faq">FAQ</a>
            <a href="mailto:fitloyaltysaas@gmail.com">Contacto</a>
          </div>
          <div>
            <div className="footer-title">Legal</div>
            <Link to="/legal/terminos">Términos y condiciones</Link>
            <Link to="/legal/privacidad">Política de privacidad</Link>
            <Link to="/legal/datos">Política de datos</Link>
            <Link to="/legal/eliminar-cuenta">Eliminar cuenta</Link>
          </div>
        </div>
        <div className="footer-bottom">© {new Date().getFullYear()} FitLoyalty</div>
      </footer>

      <BotonVolverArriba />
    </div>
  );
}