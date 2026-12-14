import { afterEach, expect, it, vi } from 'vitest';
import { getOrganizations } from './api';
afterEach(() => vi.unstubAllGlobals());
it('surfaces API failure instead of returning an empty successful list', async () => {
  vi.stubGlobal('fetch', vi.fn().mockResolvedValue({ ok: false }));
  await expect(getOrganizations()).rejects.toThrow('Não foi possível');
});
