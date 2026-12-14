import { expect, it } from 'vitest';
import { buildProgress } from './AssessmentEditor';
import type { Assessment } from '../../api';

it('keeps negative answers separate from unanswered questions and clears orphan evidence', () => {
  const data = { revision: 2, domains: [{ id: 1, note: 'Nota', questions: [
    { id: 1, value: 'Não', evidence: 'Referência' }, { id: 2, value: null, evidence: 'Antiga' },
  ] }] } as Assessment;
  expect(buildProgress(data)).toEqual({ revision: 2, answers: [
    { question_id: 1, value: 'Não', evidence: 'Referência' }, { question_id: 2, value: null, evidence: null },
  ], notes: [{ domain_id: 1, text: 'Nota' }] });
});
