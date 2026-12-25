// Regression test for the Live Feed and the scan orchestration   node scripts/test-livefeed-signals.js
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path')
const read = (f) => fs.readFileSync(path.join(__dirname, '..', f), 'utf8')
let pass = 0, fail = 0
const t = (name, fn) => { try { fn(); pass++ } catch (e) { fail++; console.log('FAIL', name, '-', e.message) } }

// a small fake page: elements keep their children and their text
const node = (tag) => ({ tag, children: [], style: {}, attrs: {}, className: '', _text: '',
  appendChild(c) { this.children.push(c); return c }, setAttribute(k, v) { this.attrs[k] = v },
  insertBefore(c) { this.children.unshift(c); return c }, prepend(c) { this.children.unshift(c) },
  get firstChild() { return this.children[0] || null }, get childElementCount() { return this.children.length },
  removeChild() {}, remove() {}, scrollTo() {}, querySelectorAll() { return [] }, querySelector() { return null }, scrollTop: 0, scrollHeight: 0,
  set textContent(v) { this._text = String(v) }, get textContent() { return this._text + this.children.map(c => c.textContent || '').join('') } })
const feed = node('div')
const logger = read('assets/js/utils/logger.js')
const i = logger.indexOf('const renderFeedEvent = '); const j = logger.indexOf('\nconst ', i + 10)
const ctx = { document: { createElement: node, createTextNode: (x) => ({ textContent: x }) }, el: () => feed, formatTimestamp: () => '12:00:00', STATE: { events: [] }, NDIC_CONFIG: { LIMITS: { maxFeedEvents: 200 } } }
vm.createContext(ctx); vm.runInContext(logger.slice(i, j) + ';this.f=renderFeedEvent', ctx)

t('a log message is shown as text and never interpreted as HTML', () => {
  const bad = '<img src=x onerror="window.__xss=1"> and <b>bold</b>'
  ctx.f({ severity: 'INFO', category: 'SYSTEM', message: bad, categoryColor: '#fff', severityColor: '#fff' })
  const entry = feed.children[0]
  assert.ok(entry.textContent.includes(bad), 'the message must appear literally')
  assert.ok(!/innerHTML/.test(logger.slice(i, j)))
})
t('missing chart and map libraries are reported once, not on every retry', () => {
  assert.ok(/d3Reported/.test(read('assets/js/visualizations/d3-diagrams.js')))
  assert.ok(/leafletReported/.test(read('assets/js/visualizations/leaflet-map.js')))
})
const core = read('assets/js/engines/core.js')
t('the IP lookup starts before Phase 1 and is reused by Phase 3 (not run twice)', () => {
  assert.ok(core.indexOf('startIPLookup().catch') < core.indexOf('await runPhase1()'), 'starts before Phase 1')
  assert.strictEqual((core.replace(/\/\/.*$/gm, '').match(/IPEngine\.collect\(\)/g) || []).length, 1, 'IPEngine.collect is called in one place only')
})
t('summaries record that they were made on the device', () => {
  const s = read('assets/js/engines/ai-summary.js')
  assert.strictEqual((s.match(/updateSummaries\(/g) || []).length, (s.match(/source: 'on-device'/g) || []).length)
})
t('the Live Feed rows are refreshed by the existing screen refresh', () => assert.ok(/Canvas12\.render\(\)/.test(read('assets/js/engines/monitoring.js'))))
t('no timer counts down to nothing, and the summary refresh pauses in a hidden tab', () => {
  assert.ok(!/startCountdownTimer|countdownInterval/.test(read('assets/js/engines/monitoring.js')))
  const a = read('assets/js/engines/ai-summary.js')
  assert.ok(/if \(document\.hidden\) return[\s\S]{0,80}isRefreshing/.test(a))
  assert.ok(!/60 second interval/.test(a))
})
console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0)
