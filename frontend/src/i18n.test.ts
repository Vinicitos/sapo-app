import { describe, expect, it } from 'vitest';
import { questionsEnglish } from './questions-en';
import { english } from './translations';
import catalog from './test-fixtures/catalog.json';
import { buildProgress } from './modules/maturity/AssessmentEditor';
import type { Assessment } from './api';

describe('bilingual assessment', () => {
  it('covers all reference questions and descriptions with the same stable codes', () => {
    const questions = catalog.domains.flatMap(d => d.questions);
    expect(Object.keys(questionsEnglish).sort()).toEqual(questions.map(q => q.code).sort());
    for (const q of questions) {
      expect(questionsEnglish[q.code].text).toBeTruthy();
      expect(questionsEnglish[q.code].description).toBeTruthy();
      for (const value of q.response_options) expect(english[value]).toBeTruthy();
    }
  });
  it('preserves canonical answers and user evidence in the save payload', () => {
    const data = { revision: 2, domains: [{ id: 4, note: 'Company note', questions: [{ id: 9, value: 'Parcial', evidence: 'User evidence' }] }] } as Assessment;
    expect(buildProgress(data)).toEqual({ revision: 2, answers: [{ question_id: 9, value: 'Parcial', evidence: 'User evidence' }], notes: [{ domain_id: 4, text: 'Company note' }] });
  });
});
