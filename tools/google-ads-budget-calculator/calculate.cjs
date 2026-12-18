// Money is in integer cents. The fee rate is in hundredths of one percent.
function calculate(raw) {
  const values = {}, errors = {};
  const labels = {
    sales: 'Net payments', costs: 'Delivery costs', buyers: 'First buyers',
    reserve: 'Reserve', risk: 'Loss limit', target: 'Sales to cover the test',
    setup: 'Setup costs', rate: 'Fee rate'
  };
  for (const [key, label] of Object.entries(labels)) {
    const whole = key === 'buyers' || key === 'target';
    const value = typeof raw[key] === 'string' ? raw[key].trim() : '';
    const pattern = whole ? /^\d{1,6}$/ : /^\d{1,9}(?:\.\d{1,2})?$/;
    if (!pattern.test(value)) {
      errors[key] = !value ? label + ' missing.' : whole ? 'Use 1–999,999 whole buyers.' :
        'Use 0–999999999.99 with a decimal point and up to two decimals.';
      continue;
    }
    const [units, fraction = ''] = value.split('.');
    values[key] = BigInt(whole ? units : units + fraction.padEnd(2, '0'));
    if (whole && values[key] === 0n) errors[key] = 'Use at least one buyer.';
    if (key === 'rate' && values[key] > 10000n) errors[key] = 'Use 0–100% or leave blank if unknown.';
  }
  if (!['media', 'both'].includes(raw.base)) errors.base = 'Check what the fee applies to.';
  if (!['total', 'daily', 'unknown'].includes(raw.limit)) errors.limit = 'Check the budget type.';
  const result = {errors, status: 'missing'};
  if (['sales','costs','buyers','risk','target','reserve'].some(k => errors[k])) return result;
  const {sales, costs, buyers, reserve, risk, target, setup, rate} = values;
  const remaining = sales - costs - buyers * reserve;
  // Do not round the average up or truncate it before multiplying.
  const covered = remaining > 0n ? remaining * target / buyers : 0n;
  const cap = covered < risk ? covered : risk;
  Object.assign(result, {cap, covered, risk, remaining, buyers, target, setup});
  if (remaining <= 0n || cap === 0n) return {...result, status:'zero'};
  if (Object.keys(errors).length) return result;
  const fee = ad => ((ad + (raw.base === 'both' ? setup : 0n)) * rate + 9999n) / 10000n;
  const total = ad => setup + ad + fee(ad);
  if (total(1n) > cap) return {...result, status:'exhausted', minimum:total(0n)};
  // A + ceil((A + F) * r / 10000) <= cap - setup.
  const fixedBase = raw.base === 'both' ? setup : 0n;
  const ad = ((cap - setup) * 10000n - fixedBase * rate) / (10000n + rate);
  const spend = total(ad), next = total(ad + 1n);
  if (ad < 1n || spend > cap || next <= cap) throw Error('Cent check failed');
  return {...result, status:raw.limit === 'total' ? 'draft' : 'hold',
          ad, fee:fee(ad), spend, next, rate, base:raw.base, slack:cap-spend};
}

module.exports = {calculate};
