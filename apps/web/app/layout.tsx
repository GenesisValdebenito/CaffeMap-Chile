import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  title: 'CaffeMap Chile',
  description: 'Encuentra tu lugar, quédate por el café.',
};

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return (
    <html lang="es-CL">
      <body>{children}</body>
    </html>
  );
}
