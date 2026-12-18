// Synthetic checks for the standalone calculation.
const assert = require('node:assert/strict');
const {calculate} = require('./calculate.cjs');
const example = {sales:'120',costs:'50',buyers:'5',risk:'45',reserve:'4',target:'3',
                 setup:'5',rate:'10',base:'media',limit:'unknown'};
let cases=0;
function test(change,expected) {
  const r=calculate({...example,...change});
  for(const [key,value] of Object.entries(expected)) assert.equal(r[key],value,key);
  if (!['draft','hold'].includes(r.status)) {
    for(const k of ['ad','fee','spend','next']) assert.equal(r[k],undefined);
  }
  cases++;
}
test({reserve:'0',setup:'0',rate:'0'},{cap:4200n,ad:4200n,fee:0n});
test({setup:'0',rate:'0'},{cap:3000n,ad:3000n});
test({rate:'0'},{ad:2500n,next:3001n});
test({},{cap:3000n,ad:2272n,fee:228n,next:3001n,status:'hold'});
test({base:'both'},{cap:3000n,ad:2227n,fee:273n,next:3001n,status:'hold'});
test({limit:'daily'},{status:'hold'});
test({limit:'total'},{status:'draft'});
test({risk:'20'},{cap:2000n});
test({risk:'0'},{cap:0n,status:'zero'});
test({costs:'100'},{status:'zero'});
test({costs:'101'},{status:'zero'});
test({setup:'30'},{status:'exhausted'});
test({setup:'30.01'},{status:'exhausted'});
test({setup:'28',base:'both'},{status:'exhausted',minimum:3080n});
test({setup:'29.99',rate:'0'},{ad:1n});
test({setup:'29.99',rate:'0.01'},{status:'exhausted'});
test({setup:'29.97',rate:'100'},{ad:1n,fee:1n,slack:1n,next:3001n});
test({sales:'1',buyers:'3',reserve:'0',costs:'0',setup:'0',rate:'0',target:'2'},{ad:66n});
test({sales:'1',buyers:'3',reserve:'0',costs:'0',setup:'0',rate:'0'},{ad:100n});
test({rate:'',limit:'total'},{status:'missing',cap:3000n});
test({base:'unknown',rate:'0'},{status:'missing',cap:3000n});
test({base:'unknown',limit:'total'},{status:'missing',cap:3000n});
test({setup:''},{status:'missing',cap:3000n});
test({sales:'999999999.99',buyers:'1',target:'999999',risk:'999999999.99',setup:'0',rate:'0'},
     {ad:99999999999n,next:100000000000n});
for(const k of Object.keys(example))test({[k]:''},{status:'missing'});
for(const [k,v] of [['sales','-1'],['setup','-2'],['reserve','-0.1'],['risk','1e3'],
  ['buyers','0'],['buyers','1.2'],['target','0'],['target','1000000'],['rate','100.01'],
  ['rate','1.234'],['costs','NaN'],['risk','1,50'],['base','other'],['limit','yes']])
  test({[k]:v},{status:'missing'});

// Different oracle: enumerate possible cents and round the fee by division with remainder.
let checks=0;
const dollars = n => (n/100).toFixed(2);
for(const cap of [1,2,3,6,9,10,11,30,99,100,101,103,257,731,1099,3000])
for(const fixed of [0,1,2,7,10,25,99,500,cap-1,cap,cap+1])
for(const points of [0,1,10,99,100,125,375,999,1000,1500,3333,5000,9999,10000])
for(const base of ['media','both']) {
  const charge = n => {
    const units = (n+(base==='both'?fixed:0))*points;
    return Math.floor(units/10000)+Number(units%10000!==0);
  };
  let best=0;
  for(let n=1;n<=cap;n++) if(n+charge(n)+fixed<=cap)best=n;
  const r=calculate({...example,base,risk:dollars(cap),setup:dollars(fixed),rate:dollars(points)});
  assert.equal(r.cap,BigInt(cap));
  if(!best) {
    assert.equal(r.status,'exhausted');
    assert.equal(r.ad,undefined);
  } else {
    assert.equal(r.status,'hold');
    assert.equal(r.ad,BigInt(best));
    assert.equal(r.fee,BigInt(charge(best)));
    assert.equal(r.next,BigInt(best+1+charge(best+1)+fixed));
    assert.ok(r.spend<=r.cap && r.next>r.cap);
  }
  checks++;
}
console.log('PASS',cases,'examples and invalid inputs,',checks,'cent enumeration checks');
