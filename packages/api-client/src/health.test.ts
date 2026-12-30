import assert from 'node:assert/strict';
import { test } from 'node:test';
import { getHealth } from './index.ts';

test('consulta y valida la API v1', async () => {
  const request: typeof fetch = async (url) => {
    assert.equal(String(url), 'https://example.invalid/api/v1/health');
    return Response.json({ status: 'ok', service: 'caffemap-api', version: 'v1' });
  };
  assert.equal((await getHealth('https://example.invalid', request)).status, 'ok');
});
