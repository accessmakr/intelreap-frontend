// Regression test for assets/js/engines/scoring.js (global score, extremes, identity, privacy)
//   node scripts/test-scoreboard-signals.js
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path')
const root = path.join(__dirname, '..')
const read = (f) => fs.readFileSync(path.join(root, f), 'utf8')
let pass = 0, fail = 0
const t = (name, fn) => { try { fn(); pass++ } catch (e) { fail++; console.log('FAIL', name, '-', e.message) } }
const mk = (state = {}) => {
  const ctx = { Math, console, NDIC_CONFIG: {}, STATE: state, logScore() {}, logGlobalScore() {}, updateScores() {}, markEngineComplete() {}, el: () => null }
  vm.createContext(ctx)
  vm.runInContext(read('assets/js/config.js') + ';' + read('assets/js/utils/helpers.js') + ';' + read('assets/js/engines/scoring.js') + ';this.S=ScoringEngine;this.C=NDIC_CONFIG', ctx)
  return ctx
}
const W = mk().C.SCORING_WEIGHTS
t('the nine weights add up to 100', () => assert.strictEqual(Object.values(W).reduce((a, b) => a + b, 0), 100))
t('the page states the same weights as the configuration', () => {
  const html = read('intelligence/scoreboard.html')
  const text = html.replace(/<script[\s\S]*?<\/script>/g, '').replace(/<[^>]+>/g, ' ').replace(/\s+/g, ' ')
  for (const [k, w] of Object.entries(W)) {
    const name = k[0].toUpperCase() + k.slice(1)
    assert.ok(new RegExp(name + ' Score[^.]{0,40}' + w + '%').test(text) || new RegExp(name + '[^.]{0,60}' + w + '%').test(text), name + ' ' + w)
  }
})
const sub = (o) => ({ networkScore: 0, identityScore: 0, privacyScore: 0, deviceScore: 0, graphicsScore: 0, securityScore: 0, capabilityScore: 0, performanceScore: 0, speedScore: 0, ...o })
const S = mk().S
t('global score is the weighted average of the scores that have data', () => {
  assert.strictEqual(S.computeGlobalScore(sub({ securityScore: 80, networkScore: 60 })), Math.round((80 * 20 + 60 * 15) / 35))
})
t('a measured 0 counts in the global score and in the extremes, no data does not', () => {
  const g = S.computeGlobalScore(sub({ securityScore: 0, networkScore: 80 }), { security: true })
  assert.strictEqual(g, Math.round((0 * 20 + 80 * 15) / 35))
  const e = S.computeExtremes(sub({ securityScore: 0, networkScore: 80, deviceScore: 70 }), { security: true })
  assert.strictEqual(e.weakestArea, 'Security Posture'); assert.strictEqual(e.strongestArea, 'Network Infrastructure')
  const e2 = S.computeExtremes(sub({ securityScore: 0, networkScore: 80, deviceScore: 70 }), {})
  assert.strictEqual(e2.weakestArea, 'Device Capability')
})
t('with nothing measured no area is named (a dash), never the word Unknown', () => {
  const e = S.computeExtremes(sub({}), {})
  assert.strictEqual(e.strongestArea, null); assert.strictEqual(e.weakestArea, null); assert.strictEqual(e.improvementPriority, null)
})
t('improvement priority is the heaviest of the three lowest scores', () => {
  // lowest three: identity 10 (5%), graphics 20 (5%), network 30 (15%) -> network
  const e = S.computeExtremes(sub({ identityScore: 10, graphicsScore: 20, networkScore: 30, securityScore: 90, deviceScore: 85, privacyScore: 80 }), {})
  assert.strictEqual(e.improvementPriority, 'Network Infrastructure')
})
t('health classes: Excellent 90, Healthy 70, Fair 50, Poor 30, Critical below', () => {
  const c = (n) => S.classifyHealth(n)
  assert.deepStrictEqual([c(95), c(90), c(89), c(70), c(69), c(50), c(49), c(30), c(29)], ['Excellent', 'Excellent', 'Healthy', 'Healthy', 'Fair', 'Fair', 'Poor', 'Poor', 'Critical'])
})
t('identity: IPv6 counts when it is the second address of a dual-stack device', () => {
  const base = { ip: '1.2.3.4', isp: 'x', country: 'x', city: 'x', timezone: 'x', latitude: 1, longitude: 1, region: 'x', countryCode: 'x', ipVersion: 'IPv4' }
  const v4 = mk({ identity: base }).S.computeIdentityScore()
  const dual = mk({ identity: { ...base, alt: { ip: '2001::1', ipVersion: 'IPv6' } } }).S.computeIdentityScore()
  const v6 = mk({ identity: { ...base, ipVersion: 'IPv6' } }).S.computeIdentityScore()
  assert.strictEqual(v4, 90); assert.strictEqual(dual, 100); assert.strictEqual(v6, 100)
})
t('privacy: no VPN result is no data (0), not an invented 50', () => {
  assert.strictEqual(mk({ vpn: { trustScore: null } }).S.computePrivacyScore(), 0)
  assert.strictEqual(mk({ vpn: { trustScore: 100, routeClassification: 'Clean', timezoneMatch: 'PASS', languageMatch: 'PASS', torDetected: 'no' } }).S.computePrivacyScore(), 100)
  assert.strictEqual(mk({ vpn: { trustScore: 100, routeClassification: 'Clean', timezoneMatch: 'Not Applicable', languageMatch: 'Not Applicable', torDetected: 'no' } }).S.computePrivacyScore(), 80)
})
t('network score parts: health x0.5, tier 30/20/10, BGP 10, route origin 10..4', () => {
  const n = { networkHealthScore: 100, networkTierNumber: 1, bgpRouteStatus: 'active', routeOrigin: 'Direct ISP' }
  assert.strictEqual(mk({ network: n }).S.computeNetworkScore(), 100)
  assert.strictEqual(mk({ network: { ...n, networkTierNumber: 3, routeOrigin: 'Satellite' } }).S.computeNetworkScore(), 50 + 10 + 10 + 4)
})
t('flag counts leave out events about the scan itself; the Live Feed counter still counts everything', () => {
  const ev = [['CRITICAL', 'ERROR'], ['CRITICAL', 'ERROR'], ['WARNING', 'API'], ['CRITICAL', 'SECURITY'], ['WARNING', 'NETWORK'], ['WARNING', 'SYSTEM'], ['INFO', 'SECURITY']].map(([severity, category]) => ({ severity, category }))
  const c = { STATE: { events: ev } }; vm.createContext(c)
  vm.runInContext(read('assets/js/utils/logger.js').slice(read('assets/js/utils/logger.js').indexOf('// Count critical events')) + ';this.a=[getCriticalCount(),getWarningCount(),getCriticalFlagCount(),getWarningFlagCount()]', c)
  assert.strictEqual(JSON.stringify(c.a), JSON.stringify([3, 3, 1, 1]))
})
console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0)
