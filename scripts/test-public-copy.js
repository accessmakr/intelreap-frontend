// Public copy check: the deep-dive pages describe how a panel works. They must not carry change history
// or internal decisions ("it used to...", "no longer...", "chosen by IntelReap", test results).
//   node scripts/test-public-copy.js
const fs = require('fs'), path = require('path')
const dir = path.join(__dirname, '..', 'intelligence')
const banned = [
  [/\bit used to\b|\bused to (?:report|measure|repeat|be|show|read|count|take|use|give|say|look)\b/i, 'change history ("used to")'],
  [/\bno longer\b/i, 'change history ("no longer")'],
  [/\b(?:the )?old (?:check|test|code|version|text|score)\b|\bpreviously\b|\bwas identical\b/i, 'change history'],
  [/chosen by IntelReap|IntelReap chose|IntelReap'?s? (?:own )?(?:choice|judg)/i, 'internal decision'],
  [/made-up|invented|\bparked\b|open decision|server-class|in my (?:test|sandbox)|before the readback/i, 'internal note or test result'],
  [/\bbug\b|\bwe changed\b|\bnow (?:reads|says|shows|counts|names|uses|measures)\b/i, 'changelog wording'],
]
let bad = 0
for (const f of fs.readdirSync(dir).filter(x => x.endsWith('.html') && x !== 'index.html')) {
  let s = fs.readFileSync(path.join(dir, f), 'utf8').replace(/<script[\s\S]*?<\/script>|<style[\s\S]*?<\/style>/g, '')
  const text = s.replace(/<[^>]+>/g, '\n').replace(/&amp;/g, '&').replace(/&#39;|&apos;/g, "'")
  for (const sentence of text.split(/(?<=[.!?])\s+|\n+/)) {
    for (const [re, why] of banned) if (re.test(sentence) && sentence.trim().length > 20) { bad++; console.log(`${f}: ${why}: ${sentence.trim().slice(0, 150)}`) }
  }
}
console.log(bad ? `${bad} problem(s)` : 'public copy is clean')
process.exit(bad ? 1 : 0)
