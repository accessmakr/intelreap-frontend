// Regression test for assets/js/engines/performance.js   node scripts/test-performance-signals.js
// The timings and resource entries are from a real Chromium load over HTTPS.
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path')
const src = fs.readFileSync(path.join(__dirname, '..', 'assets/js/engines/performance.js'), 'utf8')
let pass = 0, fail = 0
const t = (name, fn) => { try { fn(); pass++ } catch (e) { fail++; console.log('FAIL', name, '-', e.message) } }
const load = (nav, resources) => {
  const ctx = { Math, Promise, console, setTimeout, window: {}, document: { readyState: 'complete' },
    performance: { getEntriesByType: (k) => k === 'navigation' ? [nav] : resources, now: () => 0 },
    STATE: {}, logSystem() {}, logPerformance() {}, sleep: () => Promise.resolve(), updatePerformance() {}, markEngineComplete() {}, getPerformancePercentile: () => 'x' }
  vm.createContext(ctx); vm.runInContext(src + ';this.E=PerformanceEngine', ctx); return ctx.E
}
const nav = { startTime: 0, fetchStart: 0.2, domainLookupStart: 39.3, domainLookupEnd: 39.4, connectStart: 39.4, secureConnectionStart: 39.5, connectEnd: 42.8, requestStart: 43, responseStart: 111.4, responseEnd: 115.5, domInteractive: 190, domContentLoadedEventEnd: 191, domComplete: 191.5, loadEventEnd: 193, redirectEnd: 0, workerStart: 0, unloadEventEnd: 0, transferSize: 900, encodedBodySize: 400, decodedBodySize: 600, nextHopProtocol: 'http/1.1' }
const R = (name, initiatorType, dec, tr, start, end) => ({ name: 'https://localhost:8443/' + name, initiatorType, decodedBodySize: dec, transferSize: tr, startTime: start, responseEnd: end })
const res = [R('s.css', 'link', 159, 300, 120, 140), R('a.js', 'script', 12, 200, 121, 141), R('pic.svg', 'img', 110, 250, 150, 170), R('bg.svg', 'css', 110, 250, 175, 190), R('font.woff2', 'css', 23664, 24000, 176, 200)]
const E = load(nav, res)

t('TCP stops where TLS starts, so the two no longer overlap', () => {
  const x = E.collectNavigationTiming()
  assert.strictEqual(x.tcpConnection, 0); assert.strictEqual(x.tlsHandshake, 3)
  assert.ok(x.tcpConnection + x.tlsHandshake <= Math.round(nav.connectEnd - nav.connectStart))
})
t('TTFB runs from the start of navigation and differs from Request Time', () => {
  const x = E.collectNavigationTiming()
  assert.strictEqual(x.ttfb, 111); assert.strictEqual(x.requestTime, 68); assert.notStrictEqual(x.ttfb, x.requestTime)
})
t('without TLS (plain HTTP) TCP is the whole connect time', () => {
  const x = load({ ...nav, secureConnectionStart: 0 }, res).collectNavigationTiming()
  assert.strictEqual(x.tlsHandshake, 0); assert.strictEqual(x.tcpConnection, 3)
})
t('resources are told apart by what they are: css, font, image, script', () => {
  const a = E.analyzeResources(0)
  assert.deepStrictEqual([a.scriptCount, a.stylesheetCount, a.imageCount, a.fontCount, a.otherCount], [1, 1, 2, 1, 0])
})
t('a font or image asked for by CSS is not a stylesheet', () => {
  const a = load(nav, [R('x.woff2', 'css', 10, 10, 1, 2), R('y.png', 'css', 10, 10, 1, 2)]).analyzeResources(0)
  assert.strictEqual(a.stylesheetCount, 0); assert.strictEqual(a.fontCount, 1); assert.strictEqual(a.imageCount, 1)
})
t('a query string does not hide the type', () => assert.strictEqual(load(nav, [R('a.css?v=3', 'link', 1, 1, 1, 2)]).analyzeResources(0).stylesheetCount, 1))
t('page weight includes the document', () => {
  const sub = 159 + 12 + 110 + 110 + 23664
  assert.strictEqual(E.analyzeResources(0).pageWeight, sub); assert.strictEqual(E.analyzeResources(600).pageWeight, sub + 600)
})
t('cache hit rate ignores resources whose size is hidden (cross-origin without timing)', () => {
  const rows = [R('a.js', 'script', 100, 0, 1, 2), R('b.js', 'script', 100, 300, 1, 2), R('hidden.js', 'script', 0, 0, 1, 2)]
  const a = load(nav, rows).analyzeResources(0)
  assert.strictEqual(a.cacheHitCount, 1); assert.strictEqual(a.cacheHitRate, 50)
})
t('sub-resource fetch window is first start to last end', () => assert.strictEqual(E.analyzeResources(0).fetchWindow, Math.round(200 - 120)))
t('the performance score still judges the server wait (Request Time) on its old scale', () => {
  const base = { pageLoadTime: 400, domContentLoaded: 300 }
  assert.strictEqual(E.computePerformanceScore({ ...base, requestTime: 80, ttfb: 900 }), 100)
  assert.strictEqual(E.computePerformanceScore({ ...base, requestTime: 900, ttfb: 80 }), 40 + 6 + 30)
})
console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0)
