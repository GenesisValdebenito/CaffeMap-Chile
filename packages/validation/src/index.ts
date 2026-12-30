import type { HealthResponse } from '@caffemap/types';
import { z } from 'zod';

export const healthResponseSchema: z.ZodType<HealthResponse> = z.object({
  status: z.literal('ok'),
  service: z.literal('caffemap-api'),
  version: z.literal('v1'),
});
