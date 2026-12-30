import type { HealthResponse } from '@caffemap/types';
import { healthResponseSchema } from '@caffemap/validation';

export async function getHealth(baseUrl: string, request: typeof fetch = fetch): Promise<HealthResponse> {
  const url = new URL('/api/v1/health', baseUrl);
  const response = await request(url);
  if (!response.ok) throw new Error(`API no disponible: ${response.status}`);
  return healthResponseSchema.parse(await response.json());
}
