import { healthResponseSchema } from '@caffemap/validation';

export function GET() {
  return Response.json(healthResponseSchema.parse({ status: 'ok', service: 'caffemap-api', version: 'v1' }));
}
