import { APP_NAME } from '@caffemap/types';

export default function Home() {
  return (
    <main className="mx-auto flex min-h-screen max-w-2xl flex-col justify-center gap-4 p-8">
      <h1 className="text-4xl font-semibold">{APP_NAME}</h1>
      <p>Encuentra tu lugar, quédate por el café.</p>
      <p className="text-sm text-neutral-600">Base de desarrollo · 0.1 Fundamentos</p>
      <a className="underline" href="/api/v1/health">Consultar estado de la API</a>
    </main>
  );
}
