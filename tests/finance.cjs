// Test functions extracted verbatim from the app, without a browser.
const fs=require('node:fs');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const html=fs.readFileSync('index.html','utf8');
const js=html.match(/<script>([\s\S]*?)<\/script>/)[1];
new vm.Script(js);
new vm.Script(fs.readFileSync('sw.js','utf8'));
JSON.parse(fs.readFileSync('manifest.json','utf8'));
const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);
assert.equal(new Set(ids).size,ids.length);
for(const match of js.matchAll(/getElementById\(['"]([^'"]+)['"]\)/g))assert(ids.includes(match[1]),match[1]);
const part=(a,b)=>js.slice(js.indexOf(a),js.indexOf(b));
const funcs=new Function(part('  function todayISO(','  function fmtDateID(')+'const db={settings:{penaltyRate:0}};'+part('  const tenorSettings=','  function renderSvgCurve(')+part('  function validDB(','  function saveDB(')+part('  function reportRange(','  function currentReport(')+'return {computeCalc,calcState,makeSchedule,finance,addPeriodDate,validDB,esc,cashReport,reportRange,buildDueDates,scheduleProblem,reviseSchedule,dueReport};')();
const {computeCalc,calcState,makeSchedule,finance,addPeriodDate,validDB,esc,cashReport,reportRange}=funcs;
let checked=0;
for(let count=2;count<=24;count++)for(const total of [0,1,999,1000,1001,4600000,4200000,1234567])for(const mode of ['none','nearest_1000','ceil_1000']){
 const p=makeSchedule(total,count,mode);assert.equal(p.length,count);assert(p.every(x=>Number.isInteger(x)&&x>=0));assert.equal(p.reduce((a,b)=>a+b,0),total);checked++;
}
assert.equal(computeCalc().totalUangMasuk,4580000);
calcState.pokok=5000000;
for(const [i,mode] of ['bulanan','bulanan6','mingguan','mingguan24'].entries()){
 const q=computeCalc(undefined,mode,i!==0);
 assert.equal(q.totalUangMasuk,[5700000,5800000,5700000,5800000][i]);
 assert.equal(q.last,[1534000,700000,387000,175000][i]);
}
for(const [p,cost,dp,margin,fee] of [[5000000,4000000,0,15,0],[5000000,4500000,5000000,20,0],[5000000,6000000,1000000,0,0],[5000000,4000000,1000000,15,25000]]){
 const q=finance(p,cost,margin,{count:3},{dp,admin:100000},fee,'nearest_1000',0);
 assert.equal(q.totalUangMasuk,p+Math.round((p-dp)*margin/100)+100000+fee);
 assert.equal(q.totalUntung,q.totalUangMasuk-cost);assert.equal(q.dendaHarian,0);
}
assert.equal(addPeriodDate('2024-01-31',1,'bulan'),'2024-02-29');
assert.equal(addPeriodDate('2026-01-31',2,'bulan'),'2026-03-31');
assert.equal(addPeriodDate('2026-12-31',1,'bulan'),'2027-01-31');
assert.equal(addPeriodDate('2026-12-31',1,'minggu'),'2027-01-07');
assert.deepEqual(reportRange('2024-02-20','month'),['2024-02-01','2024-02-29']);
assert.deepEqual(reportRange('2027-01-02','week'),['2026-12-27','2027-01-02']);
const c={id:'TEST',buyerName:'Uji',deviceName:'HP',startDate:'2026-12-01',pokok:1000000,dp:200000,admin:100000,marginPct:15,angsuran:460000,installments:[{no:1,dueDate:'2026-12-20',amount:460000,paid:true,paidDate:'2026-12-20',penalty:0},{no:2,dueDate:'2027-01-20',amount:460000,paid:false,paidDate:'',penalty:0}]};
assert(validDB({settings:{},catalogPrices:[],contracts:[c]}));
assert(!validDB({settings:{},catalogPrices:[],contracts:[c,c]}));
assert(!validDB({settings:{},catalogPrices:[],contracts:[{...c,startDate:'2026-02-30'}]}));
assert(!validDB({settings:{},catalogPrices:[],contracts:[{...c,extraFee:'100'}]}));
assert(!validDB({settings:{storeName:123},catalogPrices:[],contracts:[c]}));
assert(!validDB({settings:{},catalogPrices:[],contracts:[{...c,installments:[{...c.installments[0],amount:1.5}]}]}));
assert(!validDB({settings:{},catalogPrices:[],contracts:[{...c,installments:[{...c.installments[0],no:99}]}]}));
assert.equal(esc('<img onerror=x>'),'&lt;img onerror=x&gt;');
const report=cashReport([c],'2026-12-01','2026-12-31');assert.equal(report.in,760000);assert.equal(report.out,1000000);assert.equal(report.rows.length,2);
console.log('PASS: '+checked+' rounding cases; tenor totals, finance, dates, backup validation, report, syntax and static IDs.');

const {buildDueDates,scheduleProblem,reviseSchedule,dueReport}=funcs;
let scheduleChecks=0;
for(let count=2;count<=24;count++)for(const unit of ['bulan','minggu'])for(const mode of ['auto','semi','manual']){
 const manual=Array.from({length:count},(_,i)=>addPeriodDate('2026-12-31',i+1,'minggu'));
 const d=buildDueDates('2026-12-31',count,unit,mode,'2027-01-31',manual);
 assert.equal(d.length,count);assert.equal(scheduleProblem('2026-12-31',d,count),'');scheduleChecks++;
}
assert.deepEqual(buildDueDates('2023-12-31',3,'bulan','semi','2024-01-31'),['2024-01-31','2024-02-29','2024-03-31']);
assert.deepEqual(buildDueDates('2026-12-31',2,'minggu','auto'),['2027-01-07','2027-01-14']);
for(const dates of [['2026-11-30','2027-01-01'],['2026-12-20','2026-12-20'],['2026-12-20','2026-12-19'],['2026-12-20',''],['2026-12-20','2027-02-29']])assert(scheduleProblem('2026-12-01',dates,2));
const original=JSON.stringify(c);
const changed=reviseSchedule(c,['2026-12-20','2027-02-05'],'Kesepakatan','2026-12-12T00:00:00.000Z');
assert.equal(JSON.stringify(c),original);
assert.deepEqual(changed.installments[0],c.installments[0]);
assert.equal(changed.installments[1].amount,c.installments[1].amount);
assert.equal(changed.installments[1].dueDate,'2027-02-05');
assert.deepEqual(changed.scheduleHistory[0].changes,[{no:2,before:'2027-01-20',after:'2027-02-05'}]);
assert(validDB({settings:{},catalogPrices:[],contracts:[changed]}));
assert.equal(dueReport([changed],'2027-02-01','2027-02-28')[0].amount,460000);
assert.deepEqual(cashReport([changed],'2026-12-01','2026-12-31'),report);
for(const [dates,reason] of [[['2026-12-21','2027-02-05'],'x'],[['2026-12-20','2027-02-05'],''],[['2026-12-20','2027-01-20'],'x']]){let rejected=false;try{reviseSchedule(c,dates,reason,'2026-12-12T00:00:00Z')}catch(e){rejected=true}assert(rejected);}
console.log('PASS: '+scheduleChecks+' schedule combinations; leap year, year rollover, invalid dates, locked payments, history and cash-flow invariance.');
