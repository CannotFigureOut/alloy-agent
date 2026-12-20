'use strict';

// Pure presentation checks using synthetic fixtures only. No model calls or browser profile.
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const source = fs.readFileSync(path.join(__dirname, '../app/static/design.js'), 'utf8');
const ui = vm.runInNewContext(source + '\nMaterialDesign');

function output(round, mg = 0.75) {
  return {skill_id: 'performance', round, result: {status: 'ok', data: {
    mode: 'inverse', targets: {UTS: 320, EL: 12},
    candidates: [{input: {family: '6xxx', Mg: mg, fe: 0, ss: 530, age: 160, hours: 7},
      pred: {UTS: 355, YS: 290, EL: 12}}]
  }}};
}

function run(...outputs) {
  return {type: 'run', status: 'completed', result: {outputs, conclusion: 'internal review'}};
}

test('identical rounds collapse and different inputs stay separate', () => {
  const sets = ui.groups(run(output(1), output(2), output(3, 0.88)));
  assert.equal(sets.length, 2);
  assert.equal(sets[0].rounds.join(','), '1,2');
  assert.equal(sets[1].recipes[0].chemistry[0][1], 0.88);
});

test('the strict threshold excludes equality and accepts a positive margin', () => {
  const candidate = ui.groups(run(output(1)))[0].recipes[0];
  assert.equal(candidate.passed, 1);
  assert.equal(candidate.goals.find(v => v.key === 'EL').met, false);
  assert.equal(candidate.goals.find(v => v.key === 'UTS').margin, 35);
});

test('exports contain recipes, parameter units and limitations, without run commentary', () => {
  const text = ui.report({timeline: [run(output(1), output(2))]});
  for (const part of ['Mg 0.75', 'Fe 0', '530 °C', '160 °C', '7 h', '355.00 MPa',
    '保温时间未提供', '未经实验验证', '未满足']) assert.ok(text.includes(part), part);
  assert.equal(text.split('### 候选').length, 2);
  assert.ok(!text.includes('internal review'));
});

test('forward prediction and incomplete tasks do not become inverse candidates', () => {
  const forward = output(1);
  forward.result.data = {mode: 'chem', input: {Si: 1.2}, pred: {EL: 13}};
  const text = ui.report({timeline: [run(forward)]});
  assert.match(text, /给定配方/);
  assert.match(text, /仅成分粗筛/);
  assert.doesNotMatch(text, /候选 01/);
  const missing = output(1);
  missing.result.status = 'needs_input';
  assert.equal(ui.report({timeline: [run(missing), {...run(output(2)), status: 'failed'}]}), '');
  assert.equal(ui.isPlan({candidates: [{steps: ['alloy-literature-search']}]}), false);
});
