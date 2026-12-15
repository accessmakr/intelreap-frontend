// Regression test for the GPU name and hardware-acceleration logic in
// assets/js/engines/graphics.js. The strings are real vendor and renderer
// values as browsers report them (collected from public fingerprint data
// sets and the ANGLE documentation). Run:  node scripts/test-graphics-names.js
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path')
const src = fs.readFileSync(path.join(__dirname, '..', 'assets/js/engines/graphics.js'), 'utf8')
const grab = (n) => { const i = src.indexOf('const ' + n + ' = '); let d = 0, j = src.indexOf('{', i), k = j; for (; k < src.length; k++) { if (src[k] == '{') d++; if (src[k] == '}') { d--; if (!d) break } } return src.slice(i, k + 1) }
const ctx = {}; vm.createContext(ctx)
vm.runInContext(['normalizeGPUVendor', 'normalizeGPURenderer', 'extractGPUInfo', 'detectHardwareAcceleration'].map(grab).join(';') + ';this.x=extractGPUInfo;this.h=detectHardwareAcceleration', ctx)
const gl = (v, r) => ({ getExtension: () => ({ UNMASKED_VENDOR_WEBGL: 1, UNMASKED_RENDERER_WEBGL: 2 }), getParameter: (p) => p === 1 ? v : r, VENDOR: 0, RENDERER: 0 })
let pass = 0, fail = 0
const t = (name, fn) => { try { fn(); pass++ } catch (e) { fail++; console.log('FAIL', name, '-', e.message) } }
const gpu = (v, r) => { const o = ctx.x(gl(v, r)); return [o.gpuVendor, o.gpuRenderer] }
const cases = [
  ['Google Inc. (NVIDIA)', 'ANGLE (NVIDIA, NVIDIA GeForce RTX 3060 (0x00002504) Direct3D11 vs_5_0 ps_5_0, D3D11)', 'NVIDIA', 'NVIDIA GeForce RTX 3060', 'Enabled'],
  ['Google Inc. (AMD)', 'ANGLE (AMD, AMD Radeon RX 6600 (0x000073FF) Direct3D11 vs_5_0 ps_5_0, D3D11)', 'AMD', 'AMD Radeon RX 6600', 'Enabled'],
  ['Google Inc. (Intel)', 'ANGLE (Intel, Intel(R) UHD Graphics 630 (0x00003E92) Direct3D11 vs_5_0 ps_5_0, D3D11)', 'Intel', 'Intel UHD Graphics 630', 'Enabled'],
  ['Google Inc. (Apple)', 'ANGLE (Apple, ANGLE Metal Renderer: Apple M2 Pro, Unspecified Version)', 'Apple', 'Apple M2 Pro', 'Enabled'],
  ['Google Inc. (Qualcomm)', 'ANGLE (Qualcomm, Adreno (TM) 740, OpenGL ES 3.2)', 'Qualcomm', 'Adreno 740', 'Enabled'],
  ['Google Inc. (ARM)', 'ANGLE (ARM, Mali-G78, OpenGL ES 3.2)', 'ARM', 'Mali-G78', 'Enabled'],
  // older Chrome: vendor is only "Google Inc.", the renderer names the maker
  ['Google Inc.', 'ANGLE (NVIDIA GeForce GTX 1050 Ti, OpenGL 4.5)', 'NVIDIA', 'NVIDIA GeForce GTX 1050 Ti', 'Enabled'],
  ['Google Inc.', 'ANGLE (Apple M1, OpenGL 4.1)', 'Apple', 'Apple M1', 'Enabled'],
  ['Google Inc.', 'ANGLE (Qualcomm Adreno 660, OpenGL ES 3.2)', 'Qualcomm', 'Qualcomm Adreno 660', 'Enabled'],
  // software renderers
  ['Google Inc. (Google)', 'ANGLE (Google, Vulkan 1.3.0 (SwiftShader Device (Subzero) (0x0000C0DE)), SwiftShader driver)', 'Google', 'SwiftShader Device (Subzero)', 'Disabled'],
  ['Mesa', 'llvmpipe (LLVM 17.0.6, 256 bits)', 'Mesa (Software Render)', 'llvmpipe (LLVM 17.0.6, 256 bits)', 'Disabled'],
  ['Google Inc. (Microsoft)', 'ANGLE (Microsoft, Microsoft Basic Render Driver Direct3D11 vs_5_0 ps_5_0, D3D11)', 'Microsoft (Software Render)', 'Microsoft Basic Render Driver', 'Disabled'],
]
for (const [v, r, ev, er, eh] of cases) {
  t(r, () => { const [gv, gr] = gpu(v, r); assert.strictEqual(gv, ev); assert.strictEqual(gr, er); assert.strictEqual(ctx.h(v, r), eh) })
}
const V = { 'Intel Corporation': 'Intel', 'Microsoft Corporation': 'Microsoft (Software Render)', 'Broadcom Corporation': 'Broadcom', 'Vivante Corporation': 'Vivante', 'Imagination Technologies': 'Imagination Technologies', 'Advanced Micro Devices, Inc.': 'AMD', 'ATI Technologies Inc.': 'AMD', 'NVIDIA Corporation': 'NVIDIA', 'Apple Inc.': 'Apple' }
for (const [v, e] of Object.entries(V)) t('vendor ' + v, () => assert.strictEqual(ctx.x(gl(v, 'x')).gpuVendor, e))
t('no GPU is called AMD because a word contains "ati"', () => { for (const v of ['Intel Corporation', 'Imagination Technologies', 'Vivante Corporation']) assert.notStrictEqual(ctx.x(gl(v, 'x')).gpuVendor, 'AMD') })
t('missing vendor and renderer is Unknown, not Disabled', () => assert.strictEqual(ctx.h(null, null), 'Unknown'))
console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0)
