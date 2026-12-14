import { expect, it } from 'vitest';
import { localImage, repositoryPath } from './links';

it('resolves original repository links including the Windows-style diagram path', () => {
  expect(repositoryPath('README.pt-br.md', 'README.md')).toBe('README.md');
  expect(repositoryPath('Docs/pt-br/Ciclo de vida e estrutura.md', 'sapo_security_awareness\\Docs\\pt-br\\Assets\\Fluxo_Assessment.png')).toBe('Docs/pt-br/Assets/Fluxo_Assessment.png');
  expect(repositoryPath('Docs/pt-br/Como começar.md', '../../README.pt-br.md')).toBe('README.pt-br.md');
});
it('serves only the approved offline diagram images', () => {
  expect(localImage('Application/pt-BR/campaign-creation-flow.md','Assets/campaign-creation-pt.png')).toBe('/api/v1/framework-library/assets/campaign-creation-pt');
  expect(localImage('Application/en/campaign-creation-flow.md','Assets/campaign-creation-en.png')).toBe('/api/v1/framework-library/assets/campaign-creation-en');
  expect(localImage('Application/en/campaign-creation-flow.md','https://example.com/campaign-creation-en.png')).toBeNull();
  expect(localImage('Application/en/campaign-creation-flow.md','../../../.env')).toBeNull();
});
it('does not treat external URLs or traversal outside the repo as local documents', () => {
  expect(repositoryPath('README.md', '../../.env')).toBeNull();
  expect(repositoryPath('README.md', 'https://example.com/image.png')).toBeNull();
  expect(repositoryPath('README.md', '//example.com')).toBeNull();
  expect(repositoryPath('README.md', 'javascript:alert(1)')).toBeNull();
});
