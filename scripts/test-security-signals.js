// Regression test for the Security panel logic in assets/js/engines/security.js
//   node scripts/test-security-signals.js
const fs = require('fs'), vm = require('vm'), assert = require('assert'), path = require('path')
const src = fs.readFileSync(path.join(__dirname, '..', 'assets/js/engines/security.js'), 'utf8')
const grab = (n) => { const i = src.indexOf('const ' + n + ' = '); let d = 0, j = src.indexOf('=> {', i) + 3, k = j; for (; k < src.length; k++) { if (src[k] == '{') d++; if (src[k] == '}') { d--; if (!d) break } } return src.slice(i, k + 1) }
const mk = (nav) => { const ctx = { navigator: nav }; vm.createContext(ctx); vm.runInContext(grab('inferThirdPartyCookies') + ';' + grab('computeSecurityScore') + ';this.tp=inferThirdPartyCookies;this.sc=computeSecurityScore', ctx); return ctx }
let pass = 0, fail = 0
const t = (name, fn) => { try { fn(); pass++ } catch (e) { fail++; console.log('FAIL', name, '-', e.message) } }

// ---- third-party cookies, from real user agent strings
const UA = {
  chrome: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
  edge: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 Edg/126.0.0.0',
  samsung: 'Mozilla/5.0 (Linux; Android 14; SM-S918B) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/25.0 Chrome/121.0.0.0 Mobile Safari/537.36',
  androidChrome: 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36',
  safariMac: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15',
  safariIphone: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1',
  chromeIphone: 'Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) CriOS/126.0.6478.108 Mobile/15E148 Safari/604.1',
  firefox: 'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:128.0) Gecko/20100101 Firefox/128.0',
  firefoxAndroid: 'Mozilla/5.0 (Android 14; Mobile; rv:128.0) Gecko/128.0 Firefox/128.0',
}
const tp = (ua, extra = {}) => mk({ userAgent: ua, cookieEnabled: true, platform: 'Win32', maxTouchPoints: 0, ...extra }).tp()
t('Chrome, Edge, Samsung Internet and Android Chrome allow them by default', () => { for (const k of ['chrome', 'edge', 'samsung', 'androidChrome']) assert.strictEqual(tp(UA[k]), 'Likely Enabled', k) })
t('Safari on Mac and every iPhone browser block them', () => { for (const k of ['safariMac', 'safariIphone', 'chromeIphone']) assert.strictEqual(tp(UA[k]), 'Blocked', k) })
t('Firefox on desktop and Android keeps them apart per site (Blocked)', () => { assert.strictEqual(tp(UA.firefox), 'Blocked'); assert.strictEqual(tp(UA.firefoxAndroid), 'Blocked') })
t('Brave blocks them even though it reports as Chrome', () => assert.strictEqual(tp(UA.chrome, { brave: {} }), 'Blocked'))
t('cookies turned off is Blocked', () => assert.strictEqual(tp(UA.chrome, { cookieEnabled: false }), 'Blocked'))

// ---- score
const base = { isHTTPS: true, isSecureContext: true, webrtcExposure: 'Safe', mixedContentRisk: 'none', doNotTrack: 'Not Set', localStorageAccess: 'Available', cookieAccess: 'Available', cameraPermission: 'prompt', microphonePermission: 'prompt', locationPermission: 'prompt', fingerprintSurfaceCount: 5 }
const S = (o) => mk({}).sc({ ...base, ...o })
t('a typical Chrome scan scores 88 (75 of 85)', () => assert.strictEqual(S({}).securityScore, 88))
t('a perfect scan scores 100', () => assert.strictEqual(S({ doNotTrack: 'Enabled', fingerprintSurfaceCount: 2 }).securityScore, 100))
t('blocking cookies and storage no longer costs points', () => assert.strictEqual(S({ localStorageAccess: 'Blocked', cookieAccess: 'Blocked' }).securityScore, S({}).securityScore))
t('a browser that cannot answer camera, microphone or location is not marked down', () => assert.strictEqual(S({ cameraPermission: 'unavailable', microphonePermission: 'unavailable', locationPermission: 'unavailable' }).securityScore, Math.round(60 / 70 * 100)))
t('a granted camera still costs points and is warned about', () => { const r = S({ cameraPermission: 'granted' }); assert.ok(r.securityScore < 88); assert.ok(r.securityWarnings.includes('Camera access granted')) })
t('exposed WebRTC address costs 20 points and is flagged', () => { const r = S({ webrtcExposure: 'Exposed' }); assert.strictEqual(r.securityScore, Math.round(55 / 85 * 100)); assert.ok(r.securityFlags.includes('Local IP exposed via WebRTC')) })
t('not on HTTPS is flagged and scores low', () => { const r = S({ isHTTPS: false, isSecureContext: false }); assert.ok(r.securityFlags.includes('Connection is not secure')); assert.ok(r.securityScore < 60) })
t('score is never above 100 or below 0', () => { for (const o of [{}, { isHTTPS: false, isSecureContext: false, webrtcExposure: 'Exposed', mixedContentRisk: 'medium', cameraPermission: 'granted', microphonePermission: 'granted', locationPermission: 'granted' }]) { const v = S(o).securityScore; assert.ok(v >= 0 && v <= 100) } })
console.log(`${pass} passed, ${fail} failed`); process.exit(fail ? 1 : 0)
