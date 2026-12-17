// Regression test for the Capability panel: assets/js/engines/capability.js and the grid in
// assets/js/visualizations/d3-diagrams.js     node scripts/test-capability-signals.js
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path')
const root = path.join(__dirname, '..')
const eng = fs.readFileSync(path.join(root, 'assets/js/engines/capability.js'), 'utf8')
const d3 = fs.readFileSync(path.join(root, 'assets/js/visualizations/d3-diagrams.js'), 'utf8')
let pass = 0, fail = 0
const t = (name, fn) => { try { fn(); pass++ } catch (e) { fail++; console.log('FAIL', name, '-', e.message) } }
const bytes = (name) => new Uint8Array(eval(eng.match(new RegExp('const ' + name + ' = new Uint8Array\\((\\[[^\\]]+\\])\\)'))[1]))

t('SIMD test module is accepted by a browser with SIMD and a broken copy is not', () => {
  assert.strictEqual(WebAssembly.validate(bytes('WASM_SIMD_MODULE')), true)
  assert.strictEqual(WebAssembly.validate(bytes('WASM_SIMD_MODULE').slice(0, -3)), false)
})
t('the old SIMD test (an empty module) would have passed anywhere, so it is not used', () => {
  assert.strictEqual(WebAssembly.validate(new Uint8Array([0, 97, 115, 109, 1, 0, 0, 0])), true)
  assert.ok(!/0x00, 0x61, 0x73, 0x6d,\s*0x01, 0x00, 0x00, 0x00\s*\]\)/.test(eng))
})
t('threads test module is accepted and a broken copy is not', () => {
  assert.strictEqual(WebAssembly.validate(bytes('WASM_THREADS_MODULE')), true)
  assert.strictEqual(WebAssembly.validate(bytes('WASM_THREADS_MODULE').slice(0, -3)), false)
})
t('Web Share Target is no longer reported (it was only a service worker check)', () => assert.ok(!/webShareTarget/.test(eng)))

// score
const i = eng.indexOf('const computeCapabilityScore = '); let d = 0, j = eng.indexOf('=> {', i) + 3, k = j
for (; k < eng.length; k++) { if (eng[k] == '{') d++; if (eng[k] == '}') { d--; if (!d) break } }
const ctx = {}; vm.createContext(ctx); vm.runInContext(eng.slice(i, k + 1) + ';this.f=computeCapabilityScore', ctx)
const weighted = [...eng.slice(eng.indexOf('const checks = ['), eng.indexOf('const totalWeight')).matchAll(/key: '([a-zA-Z0-9]+)',\s*weight: (\d+)/g)].map(m => [m[1], +m[2]])
t('28 weighted checks totalling 93 points', () => { assert.strictEqual(weighted.length, 28); assert.strictEqual(weighted.reduce((a, [, w]) => a + w, 0), 93) })
const all = Object.fromEntries(weighted.map(([k]) => [k, true]))
t('everything supported scores 100', () => assert.strictEqual(ctx.f(all).capabilityScore, 100))
t('missing WebGPU, File System Access and Screen Capture scores 89 (the page example)', () => assert.strictEqual(ctx.f({ ...all, webgpu: false, fileSystemAccess: false, screenCapture: false }).capabilityScore, 89))
t('the count covers every yes-or-no capability, not only the weighted ones', () => {
  const r = ctx.f({ ...all, extraA: true, extraB: false, storageEstimate: { quota: 1 }, notificationPermission: 'denied' })
  assert.strictEqual(r.totalChecked, 30); assert.strictEqual(r.capabilityCount, 29)
})

// the grid and the engine must agree
const gridSrc = d3.slice(d3.indexOf('const capabilities = ['), d3.indexOf('// Group by category'))
const gridIds = [...gridSrc.matchAll(/id: '([a-zA-Z0-9]+)'/g)].map(m => m[1])
const cd = eng.slice(eng.indexOf('const capabilityData = {'), eng.indexOf('// Update STATE'))
const engineFlags = [...cd.matchAll(/^\s{6}([a-zA-Z0-9]+):/gm)].map(m => m[1]).filter(x => !['capabilityScore', 'capabilityCount', 'totalChecked', 'storageEstimate', 'batteryStatus', 'notificationPermission'].includes(x))
t('the grid shows every capability the engine reports, and nothing else', () => {
  assert.deepStrictEqual([...gridIds].sort(), [...engineFlags].sort())
})
t('58 capabilities, and the page says 58', () => {
  assert.strictEqual(gridIds.length, 58)
  const page = fs.readFileSync(path.join(root, 'intelligence/capability.html'), 'utf8')
  assert.ok(!/\b56\b/.test(page.replace(/<script[\s\S]*?<\/script>/g, '')) , 'page still says 56')
  assert.ok(/58 browser capabilities/.test(page))
})
t('every weighted check is also in the grid', () => { for (const [k] of weighted) assert.ok(gridIds.includes(k), k) })
console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0)
