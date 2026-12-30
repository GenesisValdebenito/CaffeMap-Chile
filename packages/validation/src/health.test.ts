import assert from 'node:assert/strict';
import { test } from 'node:test';
import { healthResponseSchema } from './index.ts';

test('acepta la respuesta de salud v1', () => {
  assert.equal(healthResponseSchema.safeParse({ status: 'ok', service: 'caffemap-api', version: 'v1' }).success, true);
});

test('rechaza respuestas de API inválidas', () => {
  assert.equal(healthResponseSchema.safeParse({ status: 'error' }).success, false);
});
