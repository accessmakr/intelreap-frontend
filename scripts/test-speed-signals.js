// Regression test for assets/js/engines/speed.js   node scripts/test-speed-signals.js
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path')
const src = fs.readFileSync(path.join(__dirname, '..', 'assets/js/engines/speed.js'), 'utf8')
let pass = 0, fail = 0
const queue = []
const t = (name, fn) => queue.push([name, fn])
const mkCtx = (extra = {}) => {
  const ctx = { Math, Promise, console, setTimeout, clearTimeout, MessageChannel,
    STATE: {}, logSystem() {}, logPerformance() {}, updateSpeed() {}, markEngineComplete() {}, getVitalRating: () => 'Good',
    document: { hidden: false, readyState: 'complete' }, window: {}, performance: { now: () => Date.now(), getEntriesByType: () => [] }, ...extra }
  ctx.window = ctx; vm.createContext(ctx); vm.runInContext(src + ';this.E=SpeedEngine', ctx); return ctx
}
const fakeDom = () => {
  const mk = () => ({ style: {}, appendChild() {}, set textContent(v) {}, get children() { return [] } })
  return { hidden: false, createElement: mk, head: { appendChild() {}, removeChild() {} }, body: { appendChild() {}, removeChild() {} } }
}

t('Time To First Byte runs from the start of navigation', () => {
  const c = mkCtx({ performance: { now: () => 0, getEntriesByType: () => [{ startTime: 0, requestStart: 43, responseStart: 111.4 }] } })
  assert.strictEqual(c.E.getTTFB(), 111)
})
t('a vital with no value is never "Unknown": INP and FID need an interaction, the rest are not supported', () => {
  const c = mkCtx()
  assert.strictEqual(c.E.rateVital('inp', null), 'Needs interaction'); assert.strictEqual(c.E.rateVital('fid', null), 'Needs interaction')
  assert.strictEqual(c.E.rateVital('lcp', null), 'Not supported'); assert.strictEqual(c.E.rateVital('cls', undefined), 'Not supported')
})
t('INP is the longest interaction, and the 98th percentile from 50 interactions', () => {
  const c = mkCtx()
  assert.strictEqual(c.E.inpFromInteractions(new Map()), null)
  assert.strictEqual(c.E.inpFromInteractions(new Map([[1, 40], [2, 180], [3, 96]])), 180)
  const m = new Map(); for (let i = 1; i <= 60; i++) m.set(i, i * 10)   // 10..600 ms
  assert.strictEqual(c.E.inpFromInteractions(m), 590)                      // skips the single worst
})
t('only real interactions count towards INP (entries without an interactionId are ignored)', () => {
  const cbs0 = []; class PO { constructor(f) { cbs0.push(f) } observe() {} disconnect() {} }
  const c = mkCtx({ PerformanceObserver: PO }); const seen = []
  const st = c.E.watchInteractions((s) => seen.push(s.inp))
  const cb = cbs0[0]   // the first observer watches events, the second watches the first input
  cb({ getEntries: () => [{ interactionId: 0, duration: 900 }, { interactionId: 7, duration: 120 }, { interactionId: 7, duration: 64 }] })
  assert.strictEqual(st.inp, 120)
  cb({ getEntries: () => [{ interactionId: 8, duration: 250 }] })
  assert.strictEqual(st.inp, 250); assert.deepStrictEqual(seen, [120, 250])
})
t('FID is the delay of the first input only', () => {
  const cbs = []; class PO { constructor(f) { cbs.push(f) } observe() {} disconnect() {} }
  const c = mkCtx({ PerformanceObserver: PO }); const st = c.E.watchInteractions(() => {})
  cbs[1]({ getEntries: () => [{ startTime: 1000, processingStart: 1034 }] })
  cbs[1]({ getEntries: () => [{ startTime: 2000, processingStart: 2500 }] })
  assert.strictEqual(st.fid, 34)
})
t('CSS animation: 60 frames per second is 60 FPS and a score of 100 (first frame ignored)', async () => {
  let n = 0; const frames = [5000, 5016.7, 5033.3, 5050, 5066.7, 5083.3, 5100, 5116.7, 5133.3, 5150, 5166.7, 5183.3, 5200, 5216.7, 5233.3, 5250, 5266.7, 5283.3, 5300, 5316.7, 5333.3, 5350, 5366.7, 5383.3, 5400, 5416.7, 5433.3, 5450, 5466.7, 5483.3, 5500, 5516.7]
  const c = mkCtx({ document: fakeDom(), requestAnimationFrame: (cb) => setTimeout(() => cb(frames[n++] ?? frames[frames.length - 1] + 16.7 * (n++)), 0) })
  const r = await c.E.benchmarkCSSAnimation()
  assert.strictEqual(r.cssAnimationFPS, 60); assert.strictEqual(r.cssAnimationScore, 100); assert.ok(r.cssAnimationFPS > 0)
})
t('CSS animation: a first frame that comes late does not matter, 30 FPS scores 50', async () => {
  let n = 0, ts = 8000; const c = mkCtx({ document: fakeDom(), requestAnimationFrame: (cb) => setTimeout(() => { ts += n++ === 0 ? 400 : 33.3; cb(ts) }, 0) })
  const r = await c.E.benchmarkCSSAnimation()
  assert.strictEqual(r.cssAnimationFPS, 30); assert.strictEqual(r.cssAnimationScore, 50)
})
t('CSS animation in a hidden tab gives nothing and does not wait', async () => {
  const d = fakeDom(); d.hidden = true; const c = mkCtx({ document: d, requestAnimationFrame: () => { throw new Error('should not run') } })
  const r = await c.E.benchmarkCSSAnimation(); assert.strictEqual(r.cssAnimationScore, null); assert.strictEqual(r.cssAnimationFPS, null)
})
t('CSS animation gives up after 2.5 s if frames never come', async () => {
  const c = mkCtx({ document: fakeDom(), requestAnimationFrame: () => {} }); const s = Date.now()
  const r = await c.E.benchmarkCSSAnimation(); assert.strictEqual(r.cssAnimationScore, null); assert.ok(Date.now() - s < 3500)
})
t('event loop: an idle loop scores 100 and is not held to 4 ms by timer clamping', async () => {
  const c = mkCtx({ MessageChannel }); const r = await c.E.benchmarkEventLoop()
  const m = [...r.eventLoopMeasurements].sort((x, y) => x - y)
  assert.strictEqual(m.length, 10)
  // the typical turn is well under the 4 ms a clamped timer would take (Node's first message is slow to start)
  assert.ok(m[5] < 1, 'median ' + m[5])
  const avg = m.reduce((x, y) => x + y, 0) / 10
  assert.strictEqual(r.eventLoopScore, Math.max(0, Math.min(100, Math.round(100 - ((avg - 1) / 19) * 100))))
})
t('the event loop test no longer uses setTimeout(0)', () => assert.ok(!/benchmarkEventLoop[\s\S]{0,900}setTimeout\(measure/.test(src)))
t('canvas benchmark flushes the drawing before stopping the clock', () => assert.ok(/getImageData\(0, 0, 1, 1\)\s*\n\s*const duration/.test(src)))
t('device comparisons say above or below (a score difference), not faster or slower', () => assert.ok(!/% faster`|% slower`/.test(src) && /% above`/.test(src)))
t('collect no longer waits for INP or FID', () => { const c = src.slice(src.indexOf('const collect = async')); assert.ok(!/inpPromise|fidPromise|observeINP\(\)|observeFID\(\)/.test(c)) })

;(async () => { for (const [n, f] of queue) { try { await f(); pass++ } catch (e) { fail++; console.log('FAIL', n, '-', e.message) } } console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0) })()
