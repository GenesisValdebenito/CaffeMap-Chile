# CaffeMap Chile

**Encuentra tu lugar, quédate por el café.**

CaffeMap Chile es un proyecto de aplicación móvil y plataforma web para descubrir cafeterías de Chile según el propósito de cada visita, guardar lugares y experiencias, planificar encuentros y formar una comunidad cafetera.

> Estado: diseño y planificación · La implementación, integraciones y publicación todavía están pendientes. Las maquetas utilizan datos ilustrativos.

## Experiencia de producto

- Descubre cafeterías en un mapa y filtra por ubicación, ambiente, servicios, precios y preferencias.
- Consulta fichas, horarios, reseñas, fotografías y opciones para llegar.
- Guarda cafeterías en listas, registra visitas y crea un diario cafetero con recuerdos y stickers.
- Personaliza tu perfil y avatar; desbloquea logros y colecciona insignias.
- Planifica encuentros, vota cafeterías, organiza rutas y consulta tu agenda.
- Accede a contenido guardado y registra información sin conexión, con sincronización posterior.
- En etapas futuras: recomendaciones explicables, pasaporte cafetero, cafeterías verificadas, reservas y panel para negocios.

## Arquitectura prevista

```mermaid
flowchart TD
    M["Móvil · Expo / React Native"] --> API["API REST · Next.js Route Handlers"]
    W["Web y administración · Next.js"] --> API
    M <--> L["SQLite local · Expo SQLite"]
    M -. "cola offline y sincronización" .-> API
    API --> A["Autenticación y autorización"]
    API --> D["Prisma / MongoDB Atlas"]
    API --> P["Servicios de mapas y fotografías"]
    API --> N["Notificaciones"]
```

La arquitectura inicial es un **monolito modular**, con Next.js para web y API compartida; no requiere Express ni microservicios. El cliente móvil nunca se conecta directamente a MongoDB.

## Stack tecnológico

| Capa | Tecnología planificada |
| --- | --- |
| Lenguaje | TypeScript |
| Móvil | React Native, Expo, Expo Router |
| Web y API | Next.js App Router, Route Handlers |
| Persistencia central | MongoDB Atlas, Prisma |
| Geolocalización | GeoJSON, índice MongoDB `2dsphere` |
| Offline móvil | Expo SQLite; Drizzle ORM opcional y recomendado |
| Estado y consultas | Zustand, TanStack Query |
| Formularios y validación | React Hook Form, Zod |
| Diseño | Tailwind CSS (web), NativeWind (móvil) |
| Organización | pnpm workspaces, Turborepo |
| Despliegue | Vercel (web/API), Expo EAS (móvil) |
| Calidad | ESLint, Prettier, Jest, React Native Testing Library, Playwright, Maestro, GitHub Actions |
| Integraciones candidatas | Clerk (Google OAuth), Mapbox, Cloudinary, Expo Notifications, Sentry |

Los servicios externos se confirman tras verificar cobertura, costos, licencias, compatibilidad y privacidad. Las versiones se fijarán al inicializar el repositorio.

## Estructura propuesta

```text
CaffeMap/
├── apps/
│   ├── mobile/            # Expo, navegación, almacenamiento offline
│   └── web/               # Next.js, web pública, administración y API
│       ├── app/
│       │   └── api/v1/    # Route Handlers
│       └── src/modules/   # Dominio, casos de uso, repositorios por módulo
├── packages/
│   ├── database/          # Prisma, índices MongoDB, acceso servidor
│   ├── types/             # Tipos compartidos
│   ├── validation/        # Contratos Zod
│   ├── api-client/        # Cliente HTTP compartido
│   └── design-tokens/     # Identidad visual y recursos
├── assets/               # Recursos propios autorizados
├── docs/                 # Documentación versionada
├── tests/                # Integración y end-to-end
├── .github/              # Plantillas y automatizaciones
├── pnpm-workspace.yaml
└── turbo.json
```

## Desarrollo local

La estructura y los scripts siguientes son un objetivo de la inicialización, no comandos disponibles mientras el repositorio no tenga código:

1. Instalar Git, una versión LTS de Node.js compatible con el stack, pnpm y las herramientas de Expo.
2. Clonar el repositorio real de GitHub.
3. Configurar los archivos de entorno de cada aplicación a partir de sus ejemplos.
4. Instalar dependencias y ejecutar las aplicaciones.

```bash
git clone https://github.com/GenesisValdebenito/CaffeMap-Chile.git
cd CaffeMap-Chile
pnpm install
pnpm dev
pnpm lint
pnpm typecheck
pnpm test
```

No ejecutar migraciones ni escribir datos en producción desde desarrollo. Para MongoDB se definirá el mecanismo de evolución de esquemas y creación de índices según la versión de Prisma elegida.

## Variables de entorno previstas

| Variable | Ubicación / uso |
| --- | --- |
| `DATABASE_URL` | Solo servidor; conexión a MongoDB |
| `AUTH_SECRET` | Solo servidor, si lo requiere el proveedor seleccionado |
| `EXPO_PUBLIC_API_URL` | Móvil; URL pública de la API |
| `NEXT_PUBLIC_MAP_TOKEN` | Web; token público restringido, si corresponde |
| `EXPO_PUBLIC_MAP_TOKEN` | Móvil; token público restringido, si corresponde |
| `MEDIA_API_SECRET` | Solo servidor; firma de cargas, si corresponde |

Los nombres de proveedor son orientativos; agregar exclusivamente los valores definitivos en `.env.example` sin secretos. Nunca publicar credenciales en Git.

## Roadmap

| Versión | Objetivo |
| --- | --- |
| 0.1 · Fundamentos | Repositorio, diseño, arquitectura, CI, datos y entornos |
| 1.0 · Descubre | Invitado, Google OAuth, mapa, fichas, filtros, rutas, privacidad y PWA básica |
| 2.0 · Tu mundo | Listas, visitas, diario, reseñas, fotos, perfil, avatar, offline y moderación |
| 3.0 · Comunidad | Amigos, encuentros, votaciones, agenda, rutas compartidas y logros |
| 4.0 · Hecho para ti | Comparador, presupuesto, recomendaciones, pasaporte y resumen anual |
| 5.0 · Negocios | Verificación, panel, reservas, promociones, eventos y analítica agregada |

## Contribuir y reportar problemas

- Crear un issue usando las plantillas de funcionalidad, error, tarea técnica o documentación.
- Asociar prioridad, área, milestone y criterios de aceptación.
- Crear una rama corta vinculada al issue; abrir un Pull Request y adjuntar evidencia de pruebas.
- No incluir datos personales, ubicaciones precisas, tokens ni credenciales en issues públicos.

El README es la entrada al proyecto y los issues de GitHub registran el alcance, criterios de aceptación, dependencias y ejecución. No se creará una Wiki en esta etapa.

## Identidad y propiedad

Nombre de producto: **CaffeMap Chile**. Lema: **Encuentra tu lugar, quédate por el café.**

La marca, ilustraciones, recursos y código requieren una política de uso y licencias definida por la titular del proyecto antes de publicar o redistribuir. No se declara una licencia de software libre sin aprobación. Mantener atribuciones y licencias de terceros.

## Privacidad y seguridad

Acceso de invitado, permisos solicitados al usar cada función, perfil privado cuando corresponda, autorización en servidor, minimización de datos, exportación y eliminación de cuenta. Las normas, políticas y tratamiento de menores deben revisarse antes de una publicación real.

**No hay servicios en producción ni despliegues verificados en este documento.**
