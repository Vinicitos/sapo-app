export function repositoryPath(sourcePath: string, href: string): string | null {
  let value: string;
  try { value = decodeURIComponent(href).replace(/\\/g, '/').split(/[?#]/)[0]; }
  catch { return null; }
  if (!value || /^[a-z][a-z\d+.-]*:/i.test(value) || value.startsWith('//')) return null;
  const repoPrefix = 'sapo_security_awareness/';
  const rootRelative = value.startsWith(repoPrefix) || value.startsWith('/');
  value = value.replace(/^sapo_security_awareness\//, '').replace(/^\//, '');
  const parts = rootRelative ? [] : sourcePath.split('/').slice(0, -1);
  for (const part of value.split('/')) {
    if (part === '..') { if (!parts.length) return null; parts.pop(); }
    else if (part && part !== '.') parts.push(part);
  }
  return parts.join('/');
}

export function localImage(sourcePath: string, src: string): string | null {
  const images: Record<string,string> = {
    'Docs/pt-br/Assets/Fluxo_Assessment.png': 'lifecycle-flow',
    'Application/pt-BR/Assets/campaign-creation-pt.png': 'campaign-creation-pt',
    'Application/en/Assets/campaign-creation-en.png': 'campaign-creation-en',
  };
  const path = repositoryPath(sourcePath, src);
  const id = path ? images[path] : undefined;
  return id ? `/api/v1/framework-library/assets/${id}` : null;
}
