import { renderToStaticMarkup } from 'react-dom/server';
import { afterEach, expect, it, vi } from 'vitest';
import catalog from './test-fixtures/catalog.json';
import { I18n } from './i18n';
import { AssessmentEditor } from './modules/maturity/AssessmentEditor';
import type { Assessment } from './api';
import { Diagnosis } from './modules/maturity/Diagnosis';
import { Results } from './modules/maturity/Results';
import { People } from './People';
import { Accounts } from './Accounts';
import { Access, TopBar } from './App';
import { PasswordChange } from './PasswordChange';
import { EmployeeImport } from './EmployeeImport';
import { Planning } from './Planning';

afterEach(() => vi.unstubAllGlobals());
it.each(['pt-BR', 'en'])('offers explicit CSV preview and program planning in %s', language => {
  vi.stubGlobal('localStorage', { getItem: () => language });
  const csv = renderToStaticMarkup(<I18n><EmployeeImport organization={1} blocked={false} onDirty={() => {}} onImported={() => {}} /></I18n>);
  expect(csv).toContain(language === 'en' ? 'Validate and preview' : 'Validar e visualizar');
  expect(csv).not.toContain(language === 'en' ? 'Confirm import' : 'Confirmar importação');
  expect(csv).toContain('download="sapo-colaboradores.csv"');
  const plan = renderToStaticMarkup(<I18n><Planning organization={1} visible={false} onDirty={() => {}} /></I18n>);
  expect(plan).toContain(language === 'en' ? 'New plan' : 'Novo planejamento');
  expect(plan).not.toContain(language === 'en' ? 'Save plan' : 'Salvar planejamento');
});
it.each(['pt-BR', 'en'])('requires current password and blocks password changes while other forms are unsaved in %s', language => {
  vi.stubGlobal('localStorage', { getItem: () => language });
  const markup = renderToStaticMarkup(<I18n><PasswordChange blocked onDirty={() => {}} onSignedOut={() => {}} /></I18n>);
  expect(markup).toContain(language === 'en' ? 'Current password' : 'Senha atual');
  expect(markup).toContain(language === 'en' ? 'All sessions for your account will end' : 'Todas as sessões da sua conta serão encerradas');
  expect(markup).toContain(language === 'en' ? 'Save or discard the other forms' : 'Salve ou descarte os outros formulários');
  expect(markup).toContain('<fieldset disabled=""');
  expect(markup).toContain('name="current_password"');
  expect(markup).toContain('name="new_password"');
});
it.each(['pt-BR', 'en'])('offers login account creation and clear administrator permissions in %s', language => {
  vi.stubGlobal('localStorage', { getItem: () => language });
  const markup = renderToStaticMarkup(<I18n><Accounts organization={1} visible={false} onDirty={() => {}} /></I18n>);
  expect(markup).toContain(language === 'en' ? 'Create user' : 'Criar usuário');
  expect(markup).toContain(language === 'en' ? 'administrative access' : 'acesso administrativo');
  expect(markup).toContain('type="password"');
  expect(markup).toContain('minLength="12"');
  expect(markup).toContain('name="confirm"');
  const nav = renderToStaticMarkup(<I18n><TopBar page="accounts" authenticated dirty={false} logout={() => {}} /></I18n>);
  expect(nav).not.toContain('href="#usuarios"');
  expect(nav).toContain('href="#avaliacao"');
});
it('renders English questions, domains and actions without translating stored evidence', () => {
  vi.stubGlobal('localStorage', { getItem: () => 'en' });
  const data: Assessment = { id: 1, title: 'Avaliação de maturidade', status: 'draft', revision: 0, organization_id: 1, answered: 0, total: 73, framework_id: 1, scoring_status: 'pending_methodology_review', framework: { id: 1, version: 'source-v1', status: 'reference', name: 'Assessment da planilha · referência em revisão' }, domains: catalog.domains.map((d, i) => ({ id: i + 1, name: d.name, note: '', answered: 0, total: d.questions.length, questions: d.questions.map((q, j) => ({ ...q, id: j + 1, value: null, evidence: null })) })) };
  const markup = renderToStaticMarkup(<I18n><AssessmentEditor initial={data} onClose={() => {}} /></I18n>);
  expect(markup).toContain('Maturity assessment');
  expect(markup).toContain('Governance');
  expect(markup).toContain('Is there a formal Information Security Awareness policy?');
  expect(markup).toContain('Save progress');
  expect(markup).not.toContain('Salvar progresso');
  expect(markup).not.toContain('Instalação local');
});

it('requires explicit local approval and keeps employee records distinct from login accounts', () => {
  vi.stubGlobal('localStorage', { getItem: () => 'en' });
  const result = renderToStaticMarkup(<I18n><Results organization={1} base="/organizations/1/assessments/1" revision={0} status="draft" onComplete={() => {}} /></I18n>);
  expect(result).toContain('Loading…');
  expect(result).not.toContain('Review scoring criteria');
  expect(result).not.toContain('Complete and preserve result');
  const people = renderToStaticMarkup(<I18n><People organization={1} onDirty={() => {}} /></I18n>);
  expect(people).toContain('Employee records do not create login accounts.');
  expect(people).toContain('Add department');
  expect(people).not.toContain('Adicionar colaborador');
});

it('explains the saved-answer diagnosis in English without claiming a maturity score', () => {
  vi.stubGlobal('localStorage', { getItem: () => 'en' });
  const markup = renderToStaticMarkup(<I18n><Diagnosis organization={1} visible={false} onDirty={() => {}} /></I18n>);
  expect(markup).toContain('Turn answers into next steps.');
  expect(markup).toContain('Review the evidence when planning actions.');
  expect(markup).not.toContain('Transforme respostas');
});


it.each(['pt-BR','en'])('only offers maturity, results and library in %s', language => {
 vi.stubGlobal('localStorage', { getItem: () => language });
 const nav=renderToStaticMarkup(<I18n><TopBar page="assessment" authenticated dirty logout={() => {}} /></I18n>);
 expect(nav).toContain('aria-controls="app-navigation"');
 expect(nav).toContain('href="#avaliacao" class="active nav-parent" aria-current="page"');
 expect(nav).toContain('href="#biblioteca"');
 expect(nav).toContain('aria-disabled="true"');
 expect(nav).not.toContain('href="#inicio"');
 for (const hash of ['usuarios','pessoas','planejamento','phishing','treinamentos','cronograma','medicoes','riscos','proativos','regras','diagnostico']) expect(nav).not.toContain(`href="#${hash}"`);
 const ready=renderToStaticMarkup(<I18n><TopBar page="home" authenticated dirty={false} ready logout={() => {}} /></I18n>);
 for(const hash of ['resultados','plano-acao','evolucao']) expect(ready).toContain(`href="#${hash}"`);
});

it.each(['pt-BR', 'en'])('creates the initial administrator on an empty installation and signs into existing companies in %s', language => {
 vi.stubGlobal('localStorage', { getItem: () => language });
 const setup = renderToStaticMarkup(<I18n><Access configured={false} onAccess={() => {}} /></I18n>);
 expect(setup).toContain(language === 'en' ? 'Create your SAPO account.' : 'Crie sua conta no SAPO.');
 for (const name of ['name','company','confirm']) expect(setup).toContain(`name="${name}"`);
 expect(setup).toContain('autoComplete="new-password"');
 const login = renderToStaticMarkup(<I18n><Access configured onAccess={() => {}} /></I18n>);
 expect(login).toContain('autoComplete="current-password"');
 expect(login).not.toContain('name="confirm"');
 expect(login).not.toContain(language === 'en' ? 'Create account' : 'Criar conta');
});

it.each(['pt-BR','en'])('hides maturity subitems in the library and reveals them in maturity in %s', language=>{
 vi.stubGlobal('localStorage',{getItem:()=>language});
 const library=renderToStaticMarkup(<I18n><TopBar page="library" authenticated dirty={false} ready logout={()=>{}}/></I18n>);
 expect(library).toContain('aria-expanded="false" aria-controls="maturity-subnavigation"');
 expect(library).toContain('id="maturity-subnavigation" hidden=""');
 const assessment=renderToStaticMarkup(<I18n><TopBar page="assessment" authenticated dirty={false} ready logout={()=>{}}/></I18n>);
 expect(assessment).toContain('aria-expanded="true" aria-controls="maturity-subnavigation"');
 expect(assessment).not.toContain('id="maturity-subnavigation" hidden');
});
