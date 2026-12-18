// Run from any directory. Reads only the bundled synthetic fixtures.
const assert = require('node:assert/strict');
const {calculate} = require('./calculate.cjs');
const inputs = require('./examples.json');
const expected = require('./expected.json');
const amounts = ['cap', 'ad', 'fee', 'spend', 'slack', 'next'];

assert.equal(inputs.version, '1.1');
assert.equal(inputs.synthetic, true);
assert.equal(inputs.cases.length, 17);
assert.equal(new Set(inputs.cases.map(c => c.id)).size, inputs.cases.length);
assert.equal(expected.moneyUnit, 'USD cents');
assert.deepEqual(expected.columns, ['id','status',...amounts,'errorFields']);
assert.equal(expected.rows.length, inputs.cases.length);

function cents(value) {
  if (value === undefined) return null;
  assert.equal(typeof value, 'bigint');
  const n = Number(value);
  assert.ok(Number.isSafeInteger(n));
  return n;
}
for (const [i, {id, change}] of inputs.cases.entries()) {
  const result = calculate({...inputs.defaults, ...change});
  const actual = [id, result.status, ...amounts.map(k => cents(result[k])),
                  Object.keys(result.errors).sort()];
  assert.deepEqual(actual, expected.rows[i], 'Unexpected result for ' + id);
  if (['draft','hold'].includes(result.status)) {
    assert.equal(result.ad + result.fee + result.setup + result.slack, result.cap);
    assert.ok(result.spend <= result.cap && result.next > result.cap);
  } else {
    assert.equal(result.ad, undefined);
  }
}
console.log('PASS v1.1: 17 synthetic cases match expected.json');
require('./test.cjs');
