export type Organization = { id: number; name: string; slug: string };
export type Framework = { id: number; name: string; version: string; status: string };
export type Summary = { id: number; title: string; framework_id: number; status: string; revision: number; answered: number; total: number };
export type Question = { id: number; code: string; text: string; description: string | null; source: string; response_options: string[]; value: string | null; evidence: string | null };
export type Domain = { id: number; name: string; answered: number; total: number; note: string; questions: Question[] };
export type Assessment = Summary & { organization_id: number; framework: Framework; domains: Domain[]; scoring_status: string };
export type Progress = { revision: number; answers: { question_id: number; value: string | null; evidence: string | null }[]; notes: { domain_id: number; text: string }[] };

export async function request<T>(path: string, init: RequestInit = {}): Promise<T> {
  const response = await fetch(`/api/v1${path}`, { ...init, headers: { 'Content-Type': 'application/json', 'X-SAPO-Request': '1', ...init.headers } });
  if (!response.ok) {
    const error = await response.json().catch(() => ({}));
    const failure = new Error(typeof error.detail === 'string' ? error.detail : 'operation_failed') as Error & { status: number };
    failure.status = response.status;
    throw failure;
  }
  return response.json() as Promise<T>;
}

export const assessmentPath = (organization: number, id?: number) => `/organizations/${organization}/assessments${id === undefined ? '' : `/${id}`}`;
export async function getOrganizations(signal?: AbortSignal): Promise<Organization[]> {
  const response = await fetch('/api/v1/organizations', { signal });
  if (!response.ok) throw new Error('Não foi possível carregar as organizações.');
  return response.json() as Promise<Organization[]>;
}
