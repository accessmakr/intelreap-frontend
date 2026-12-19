// ─────────────────────────────────────────
// SPEED INTELLIGENCE ENGINE
// Powers Canvas 10 — Browser & Rendering
// Speed Intelligence
// Complete Core Web Vitals collection,
// browser benchmarking and device comparison
// ─────────────────────────────────────────

const SpeedEngine = (() => {

  // ───────────────────────────────────────
  // CORE WEB VITALS COLLECTION
  // Uses PerformanceObserver API
  // Official Google metrics
  // ───────────────────────────────────────

  // Collected vitals storage
  const vitals = {
    lcp: null,
    fcp: null,
    cls: null,
    inp: null,
    ttfb: null,
    fid: null
  }

  // Observers storage for cleanup
  const observers = []

  // Observe LCP — Largest Contentful Paint
  const observeLCP = () => {
    return new Promise((resolve) => {
      if (!PerformanceObserver) {
        resolve(null)
        return
      }

      let lcpValue = null
      const timeout = setTimeout(
        () => resolve(lcpValue),
        10000
      )

      try {
        const observer = new PerformanceObserver(
          (list) => {
            const entries = list.getEntries()
            const last =
              entries[entries.length - 1]
            if (last) {
              lcpValue = Math.round(
                last.startTime
              )
            }
          }
        )

        observer.observe({
          type: 'largest-contentful-paint',
          buffered: true
        })

        observers.push(observer)

        // LCP finalizes on user interaction
        // or page hidden
        const finalize = () => {
          clearTimeout(timeout)
          observer.disconnect()
          resolve(lcpValue)
        }

        document.addEventListener(
          'visibilitychange',
          () => {
            if (document.visibilityState ===
              'hidden') finalize()
          },
          { once: true }
        )

        // Also resolve after 5 seconds
        // if no interaction
        setTimeout(() => {
          if (lcpValue !== null) finalize()
        }, 5000)

      } catch {
        clearTimeout(timeout)
        resolve(null)
      }
    })
  }

  // Observe FCP — First Contentful Paint
  const observeFCP = () => {
    return new Promise((resolve) => {
      if (!PerformanceObserver) {
        // Try performance.getEntriesByName
        const fcpEntry =
          performance.getEntriesByName(
            'first-contentful-paint'
          )
        if (fcpEntry.length > 0) {
          resolve(Math.round(
            fcpEntry[0].startTime
          ))
        } else {
          resolve(null)
        }
        return
      }

      try {
        const observer = new PerformanceObserver(
          (list) => {
            const entries = list.getEntries()
            for (const entry of entries) {
              if (entry.name ===
                'first-contentful-paint') {
                observer.disconnect()
                resolve(Math.round(
                  entry.startTime
                ))
                return
              }
            }
          }
        )

        observer.observe({
          type: 'paint',
          buffered: true
        })

        observers.push(observer)

        setTimeout(() => resolve(null), 10000)

      } catch {
        resolve(null)
      }
    })
  }

  // Observe CLS — Cumulative Layout Shift
  const observeCLS = () => {
    return new Promise((resolve) => {
      if (!PerformanceObserver) {
        resolve(null)
        return
      }

      let clsValue = 0
      let sessionValue = 0
      let sessionEntries = []

      try {
        const observer = new PerformanceObserver(
          (list) => {
            for (const entry of list.getEntries()) {
              // Only count unexpected shifts
              if (!entry.hadRecentInput) {
                const firstSessionEntry =
                  sessionEntries[0]
                const lastSessionEntry =
                  sessionEntries[
                    sessionEntries.length - 1
                  ]

                if (
                  sessionValue &&
                  entry.startTime -
                  lastSessionEntry.startTime < 1000 &&
                  entry.startTime -
                  firstSessionEntry.startTime < 5000
                ) {
                  sessionValue += entry.value
                  sessionEntries.push(entry)
                } else {
                  sessionValue = entry.value
                  sessionEntries = [entry]
                }

                if (sessionValue > clsValue) {
                  clsValue = sessionValue
                }
              }
            }
          }
        )

        observer.observe({
          type: 'layout-shift',
          buffered: true
        })

        observers.push(observer)

        // CLS is measured at page hide
        document.addEventListener(
          'visibilitychange',
          () => {
            if (
              document.visibilityState === 'hidden'
            ) {
              observer.disconnect()
              resolve(
                parseFloat(clsValue.toFixed(4))
              )
            }
          },
          { once: true }
        )

        // Resolve after 5 seconds: the shifts that matter happen while
        // the page is laid out, and the scan should not wait longer
        setTimeout(() => {
          observer.disconnect()
          resolve(
            parseFloat(clsValue.toFixed(4))
          )
        }, 5000)

      } catch {
        resolve(null)
      }
    })
  }

  // INP is the longest interaction (the 98th percentile once there are 50 or
  // more). An interaction is a click, tap or key press, and the browser gives
  // each one an interactionId. Events without one (hover, scroll, pointer
  // moves) are not interactions. This used to take the longest event of any
  // kind in the first 10 seconds.
  const inpFromInteractions = (interactions) => {
    const durations = [...interactions.values()].sort((a, b) => b - a)
    if (durations.length === 0) return null
    return Math.round(
      durations[Math.min(durations.length - 1, Math.floor(durations.length / 50))]
    )
  }

  // Watches for interactions for as long as the page is open and calls
  // onUpdate whenever INP or FID gets a value or a new value. Nothing here
  // blocks the scan: both only exist after a visitor interacts, and most
  // visitors do not for a while.
  const watchInteractions = (onUpdate) => {
    const state = { inp: null, fid: null }
    const interactions = new Map()
    if (typeof PerformanceObserver === 'undefined') return state
    try {
      const evObserver = new PerformanceObserver((list) => {
        let changed = false
        for (const entry of list.getEntries()) {
          if (!entry.interactionId) continue
          const prev = interactions.get(entry.interactionId) || 0
          if (entry.duration > prev) {
            interactions.set(entry.interactionId, entry.duration)
            changed = true
          }
        }
        if (changed) {
          state.inp = inpFromInteractions(interactions)
          if (onUpdate) onUpdate(state)
        }
      })
      evObserver.observe({ type: 'event', buffered: true, durationThreshold: 16 })
      observers.push(evObserver)
    } catch { /* not supported */ }
    try {
      const fidObserver = new PerformanceObserver((list) => {
        const e = list.getEntries()[0]
        if (e && state.fid === null) {
          state.fid = Math.round(e.processingStart - e.startTime)
          fidObserver.disconnect()
          if (onUpdate) onUpdate(state)
        }
      })
      fidObserver.observe({ type: 'first-input', buffered: true })
      observers.push(fidObserver)
    } catch { /* not supported */ }
    return state
  }

  // Observe INP — Interaction to Next Paint
  const observeINP = () => {
    return new Promise((resolve) => {
      const state = watchInteractions(null)
      setTimeout(() => resolve(state.inp), 10000)
    })
  }

  // Observe FID — First Input Delay (retired as a Core Web Vital in 2024)
  const observeFID = () => {
    return new Promise((resolve) => {
      const state = watchInteractions(null)
      setTimeout(() => resolve(state.fid), 15000)
    })
  }

  // Get TTFB from navigation timing
  const getTTFB = () => {
    try {
      const entries =
        performance.getEntriesByType('navigation')
      if (entries.length > 0) {
        const nav = entries[0]
        // Time To First Byte as the web defines it: from the start of
        // navigation to the first byte (it was only the wait after the
        // request was sent, which made the rating too lenient)
        return Math.round(
          nav.responseStart - nav.startTime
        )
      }
      // Legacy fallback
      if (performance.timing) {
        return Math.round(
          performance.timing.responseStart -
          performance.timing.navigationStart
        )
      }
    } catch {
      // Continue
    }
    return null
  }

  // ───────────────────────────────────────
  // VITAL RATING
  // Based on Google official thresholds
  // ───────────────────────────────────────

  const rateVital = (metric, value) => {
    if (value === null || value === undefined) {
      // INP and FID only exist once someone clicks, taps or types
      return (metric === 'inp' || metric === 'fid')
        ? 'Needs interaction'
        : 'Not supported'
    }
    return getVitalRating(metric, value)
  }

  // ───────────────────────────────────────
  // BROWSER BENCHMARKS
  // ───────────────────────────────────────

  // JavaScript execution speed
  const benchmarkJSExecution = () => {
    const start = performance.now()
    const iterations = 1000000

    let result = 0
    for (let i = 0; i < iterations; i++) {
      result += Math.sqrt(i) *
        Math.sin(i) *
        Math.cos(i)
    }

    const duration = performance.now() - start

    // Score: under 50ms = 100, over 500ms = 0
    const score = Math.max(
      0,
      Math.min(
        100,
        Math.round(
          100 - ((duration - 50) / 450) * 100
        )
      )
    )

    return {
      jsExecutionScore: score,
      jsExecutionMs: Math.round(duration),
      _prevent: result
    }
  }

  // DOM manipulation speed
  const benchmarkDOMManipulation = () => {
    const start = performance.now()
    const container = document.createElement('div')
    container.style.display = 'none'
    document.body.appendChild(container)

    const count = 1000

    // Create elements
    for (let i = 0; i < count; i++) {
      const el = document.createElement('div')
      el.className = `ndic-bench-${i}`
      el.textContent = `item-${i}`
      el.setAttribute('data-index', i)
      container.appendChild(el)
    }

    // Read and modify
    for (let i = 0; i < count; i++) {
      const el = container.children[i]
      if (el) {
        el.style.color = `rgb(${i % 255}, 0, 0)`
        const _ = el.offsetHeight
      }
    }

    // Remove all
    container.innerHTML = ''
    document.body.removeChild(container)

    const duration = performance.now() - start

    // Score: under 20ms = 100, over 200ms = 0
    const score = Math.max(
      0,
      Math.min(
        100,
        Math.round(
          100 - ((duration - 20) / 180) * 100
        )
      )
    )

    return {
      domManipulationScore: score,
      domManipulationMs: Math.round(duration)
    }
  }

  // Canvas rendering speed
  const benchmarkCanvasRender = () => {
    try {
      const canvas = document.createElement('canvas')
      canvas.width = 500
      canvas.height = 500
      const ctx = canvas.getContext('2d')

      if (!ctx) {
        return {
          canvasRenderScore: null,
          canvasRenderMs: null
        }
      }

      const start = performance.now()
      const shapes = 1000

      // Draw complex shapes
      for (let i = 0; i < shapes; i++) {
        const x = Math.random() * 500
        const y = Math.random() * 500
        const r = Math.random() * 30 + 5

        ctx.beginPath()
        ctx.arc(x, y, r, 0, Math.PI * 2)
        ctx.fillStyle = `hsla(${i % 360},` +
          `70%,50%,0.7)`
        ctx.fill()

        // Also draw some rectangles
        ctx.fillStyle = `rgba(${i % 255},` +
          `${(i * 2) % 255},128,0.5)`
        ctx.fillRect(
          Math.random() * 470,
          Math.random() * 470,
          30, 30
        )
      }

      // Text rendering
      ctx.font = '14px sans-serif'
      ctx.fillStyle = '#ffffff'
      for (let i = 0; i < 50; i++) {
        ctx.fillText(
          'Intelreap',
          Math.random() * 450,
          Math.random() * 490
        )
      }

      // Canvas drawing is queued; reading a pixel back makes the browser
      // finish the work, so the time includes the rendering and not only
      // the time to issue the drawing commands.
      ctx.getImageData(0, 0, 1, 1)
      const duration = performance.now() - start
      // Score: under 10ms = 100, over 100ms = 0
      const score = Math.max(
        0,
        Math.min(
          100,
          Math.round(
            100 - ((duration - 10) / 90) * 100
          )
        )
      )

      return {
        canvasRenderScore: score,
        canvasRenderMs: Math.round(duration)
      }

    } catch {
      return {
        canvasRenderScore: null,
        canvasRenderMs: null
      }
    }
  }

  // Memory access speed
  const benchmarkMemoryAccess = () => {
    const start = performance.now()
    const size = 1000000
    const arr = new Float64Array(size)

    // Write
    for (let i = 0; i < size; i++) {
      arr[i] = i * 1.5
    }

    // Read and compute
    let sum = 0
    for (let i = 0; i < size; i++) {
      sum += arr[i]
    }

    const duration = performance.now() - start

    // Score: under 20ms = 100, over 200ms = 0
    const score = Math.max(
      0,
      Math.min(
        100,
        Math.round(
          100 - ((duration - 20) / 180) * 100
        )
      )
    )

    return {
      memoryAccessScore: score,
      memoryAccessMs: Math.round(duration),
      _sum: sum
    }
  }

    // The frame rate and event loop tests measure how busy the browser is, so
  // they wait until it is idle. Starting them in the middle of the scan made
  // them measure IntelReap's own checks running at the same moment. They wait
  // at most 1.5 seconds, which is inside the time the page already waits for
  // LCP.
  const whenIdle = () => new Promise((resolve) => {
    let done = false
    const go = () => { if (!done) { done = true; resolve() } }
    if (typeof requestIdleCallback === 'function') {
      requestIdleCallback(go, { timeout: 1500 })
    }
    setTimeout(go, 1500)
  })

  // CSS animation frame rate. 50 small elements animate with CSS while the
  // browser's frame callbacks are timed. This used to compare a frame
  // timestamp with a frame duration, so it ended after one frame and could
  // report a negative frame rate. Now the gaps between frame timestamps are
  // averaged over about half a second, after discarding the first frame.
  const benchmarkCSSAnimation = () => {
    return new Promise((resolve) => {
      const none = {
        cssAnimationScore: null,
        cssAnimationFPS: null,
        avgFrameTimeMs: null
      }
      // A hidden tab draws no frames, so there is nothing to measure
      if (document.hidden) {
        resolve(none)
        return
      }
      try {
        const container = document.createElement('div')
        container.style.cssText =
          'position:fixed;top:-9999px;' +
          'left:-9999px;width:100px;height:100px;' +
          'overflow:hidden;'
        for (let i = 0; i < 50; i++) {
          const el = document.createElement('div')
          el.style.cssText =
            `width:10px;height:10px;` +
            `background:hsl(${i * 7},70%,50%);` +
            `position:absolute;` +
            `animation:ndic-bench-spin 0.1s ` +
            `linear infinite;`
          container.appendChild(el)
        }
        const style = document.createElement('style')
        style.textContent =
          '@keyframes ndic-bench-spin {' +
          'from{transform:rotate(0deg) translateX(20px)}' +
          'to{transform:rotate(360deg) translateX(20px)}}'
        document.head.appendChild(style)
        document.body.appendChild(container)

        const stamps = []
        let finished = false
        const finish = () => {
          if (finished) return
          finished = true
          try { document.body.removeChild(container) } catch { /* gone */ }
          try { document.head.removeChild(style) } catch { /* gone */ }
          // the first frame only measures the wait for the first frame
          const t = stamps.slice(1)
          if (t.length < 3) {
            resolve(none)
            return
          }
          let total = 0
          for (let i = 1; i < t.length; i++) total += t[i] - t[i - 1]
          const avgFrameTime = total / (t.length - 1)
          const fps = Math.round(1000 / avgFrameTime)
          resolve({
            cssAnimationScore: Math.max(0, Math.min(100, Math.round((fps / 60) * 100))),
            cssAnimationFPS: fps,
            avgFrameTimeMs: Math.round(avgFrameTime)
          })
        }
        const step = (timestamp) => {
          stamps.push(timestamp)
          if (stamps.length >= 32 || timestamp - stamps[0] >= 500) {
            finish()
          } else {
            requestAnimationFrame(step)
          }
        }
        requestAnimationFrame(step)
        // never hold up the scan if frames stop coming
        setTimeout(finish, 2500)
      } catch {
        resolve(none)
      }
    })
  }

  // Event loop responsiveness: how long a message takes to come back round
  // the event loop. It used to use setTimeout(0) one after another, but
  // browsers hold every timer from the sixth nested one to at least 4 ms, so
  // an idle browser could never score above about 96.
  const benchmarkEventLoop = () => {
    return new Promise((resolve) => {
      const none = {
        eventLoopScore: null,
        eventLoopAvgMs: null,
        eventLoopMeasurements: []
      }
      if (typeof MessageChannel === 'undefined') {
        resolve(none)
        return
      }
      const measurements = []
      const target = 10
      const channel = new MessageChannel()
      let start = 0
      let done = false
      const finish = () => {
        if (done) return
        done = true
        try { channel.port1.close() } catch { /* closed */ }
        if (measurements.length === 0) {
          resolve(none)
          return
        }
        const avg = measurements.reduce(
          (a, b) => a + b, 0
        ) / measurements.length
        // Score: under 1ms = 100, over 20ms = 0
        const score = Math.max(
          0,
          Math.min(
            100,
            Math.round(100 - ((avg - 1) / 19) * 100)
          )
        )
        resolve({
          eventLoopScore: score,
          eventLoopAvgMs: Math.round(avg * 100) / 100,
          eventLoopMeasurements: measurements
        })
      }
      channel.port1.onmessage = () => {
        measurements.push(performance.now() - start)
        if (measurements.length < target) {
          start = performance.now()
          channel.port2.postMessage(0)
        } else {
          finish()
        }
      }
      start = performance.now()
      channel.port2.postMessage(0)
      setTimeout(finish, 2000)
    })
  }

  // ───────────────────────────────────────
  // OVERALL BENCHMARK SCORE
  // ───────────────────────────────────────

  const computeBenchmarkScore = (results) => {
    const weights = {
      jsExecutionScore:    30,
      domManipulationScore: 20,
      canvasRenderScore:   20,
      memoryAccessScore:   15,
      cssAnimationScore:   10,
      eventLoopScore:       5
    }

    let totalWeight = 0
    let earnedScore = 0

    for (const [key, weight] of
      Object.entries(weights)
    ) {
      if (
        results[key] !== null &&
        results[key] !== undefined
      ) {
        earnedScore += results[key] * weight
        totalWeight += weight
      }
    }

    if (totalWeight === 0) return 0

    return Math.round(
      earnedScore / totalWeight
    )
  }

  // ───────────────────────────────────────
  // DEVICE COMPARISONS
  // Baseline benchmark scores for
  // common device categories
  // ───────────────────────────────────────

  const DEVICE_BASELINES = {
    // Average mid-range Android
    // Snapdragon 695 equivalent
    averageMobile: {
      jsExecution:    55,
      domManipulation: 60,
      canvasRender:   50,
      memoryAccess:   55,
      overall:        55
    },
    // Average mid-range desktop
    // Intel Core i5-10th gen equivalent
    averageDesktop: {
      jsExecution:    78,
      domManipulation: 80,
      canvasRender:   75,
      memoryAccess:   78,
      overall:        78
    },
    // High-end device
    // Apple M3 MacBook Pro equivalent
    topTier: {
      jsExecution:    95,
      domManipulation: 95,
      canvasRender:   94,
      memoryAccess:   96,
      overall:        95
    }
  }

  const computeDeviceComparisons = (
    benchmarkScore
  ) => {
    const vsAvgMobile = benchmarkScore >=
      DEVICE_BASELINES.averageMobile.overall
      ? `${Math.round(
          ((benchmarkScore -
            DEVICE_BASELINES.averageMobile.overall) /
           DEVICE_BASELINES.averageMobile.overall)
          * 100
        )}% above`
      : `${Math.round(
          ((DEVICE_BASELINES.averageMobile.overall -
            benchmarkScore) /
           DEVICE_BASELINES.averageMobile.overall)
          * 100
        )}% below`

    const vsAvgDesktop = benchmarkScore >=
      DEVICE_BASELINES.averageDesktop.overall
      ? `${Math.round(
          ((benchmarkScore -
            DEVICE_BASELINES.averageDesktop.overall) /
           DEVICE_BASELINES.averageDesktop.overall)
          * 100
        )}% above`
      : `${Math.round(
          ((DEVICE_BASELINES.averageDesktop.overall -
            benchmarkScore) /
           DEVICE_BASELINES.averageDesktop.overall)
          * 100
        )}% below`

    const vsTopTier = benchmarkScore >=
      DEVICE_BASELINES.topTier.overall
      ? 'Top tier performance'
      : `${Math.round(
          ((DEVICE_BASELINES.topTier.overall -
            benchmarkScore) /
           DEVICE_BASELINES.topTier.overall)
          * 100
        )}% below top tier`

    // Percentile ranking
    let percentileRanking
    if (benchmarkScore >= 90) {
      percentileRanking = 'Top 5%'
    } else if (benchmarkScore >= 78) {
      percentileRanking = 'Top 25%'
    } else if (benchmarkScore >= 55) {
      percentileRanking = 'Top 50%'
    } else if (benchmarkScore >= 35) {
      percentileRanking = 'Bottom 30%'
    } else {
      percentileRanking = 'Bottom 10%'
    }

    return {
      vsAverageMobile: vsAvgMobile,
      vsAverageDesktop: vsAvgDesktop,
      vsTopTier: vsTopTier,
      percentileRanking: percentileRanking
    }
  }

  // ───────────────────────────────────────
  // SPEED SCORE COMPUTATION
  // Combines vitals and benchmarks
  // ───────────────────────────────────────

  const computeSpeedScore = (
    vitalsData,
    benchmarkScore
  ) => {
    let vitalScore = 0
    let vitalCount = 0

    // Rate each vital 0-100
    const vitalScores = {}

    const vitalMetrics = [
      { key: 'lcp', metric: 'lcp', good: 2500, poor: 4000 },
      { key: 'fcp', metric: 'fcp', good: 1800, poor: 3000 },
      { key: 'cls', metric: 'cls', good: 0.1, poor: 0.25 },
      { key: 'inp', metric: 'inp', good: 200, poor: 500 },
      { key: 'fid', metric: 'fid', good: 100, poor: 300 }
    ]

    for (const { key, metric, good, poor } of
      vitalMetrics
    ) {
      const value = vitalsData[key]
      if (value !== null && value !== undefined) {
        let score
        if (metric === 'cls') {
          score = value <= 0.1 ? 100
            : value <= 0.25 ? 50
            : 0
        } else {
          score = value <= good ? 100
            : value >= poor ? 0
            : Math.round(
                100 - ((value - good) /
                  (poor - good)) * 100
              )
        }
        vitalScores[key] = score
        vitalScore += score
        vitalCount++
      }
    }

    const avgVitalScore = vitalCount > 0
      ? Math.round(vitalScore / vitalCount)
      : 0

    // Weight vitals 60%, benchmarks 40%
    const speedScore = Math.round(
      avgVitalScore * 0.6 +
      benchmarkScore * 0.4
    )

    return Math.min(100, Math.max(0, speedScore))
  }

  // ───────────────────────────────────────
  // MAIN COLLECTION FUNCTION
  // ───────────────────────────────────────

  const collect = async () => {
    logSystem('INFO', 'Speed engine collecting')

    // Start vital observers early
    // They need time to collect data
    const [lcpPromise, fcpPromise, clsPromise] = [
      observeLCP(),
      observeFCP(),
      observeCLS()
    ]
    // INP and FID only exist once someone clicks, taps or types. They are
    // not waited for (that held the whole scan for up to 15 seconds when
    // nobody interacted). What they have when the scan finishes is shown,
    // and the panel updates when they arrive.
    let published = false
    let lateTimer = null
    const interactionState = watchInteractions(() => {
      if (!published) return
      clearTimeout(lateTimer)
      lateTimer = setTimeout(applyLateVitals, 300)
    })
    const applyLateVitals = () => {
      const sp = STATE.speed || {}
      const inp = interactionState.inp
      const fid = interactionState.fid
      const patch = {
        inp: inp,
        inpRating: rateVital('inp', inp),
        fid: fid,
        fidRating: rateVital('fid', fid)
      }
      patch.speedScore = computeSpeedScore(
        {
          lcp: sp.lcp, fcp: sp.fcp, cls: sp.cls,
          inp: inp, fid: fid
        },
        sp.benchmarkScore || 0
      )
      updateSpeed(patch)
      if (typeof Canvas10 !== 'undefined' && Canvas10.render) {
        try { Canvas10.render() } catch { /* panel not ready */ }
      }
      if (typeof ScoringEngine !== 'undefined' && ScoringEngine.compute) {
        try { ScoringEngine.compute() } catch { /* scores not ready */ }
      }
    }

    // Get TTFB immediately from navigation
    const ttfbValue = getTTFB()

    // Run synchronous benchmarks
    const jsResult = benchmarkJSExecution()
    const domResult = benchmarkDOMManipulation()
    const canvasResult = benchmarkCanvasRender()
    const memoryResult = benchmarkMemoryAccess()

    // Run async benchmarks in parallel
    // with vital collection
    const [
      lcpValue, fcpValue, clsValue,
      cssResult, eventLoopResult
    ] = await Promise.all([
      lcpPromise,
      fcpPromise,
      clsPromise,
      whenIdle().then(() => benchmarkCSSAnimation()),
      whenIdle().then(() => benchmarkEventLoop())
    ])
    const inpValue = interactionState.inp
    const fidValue = interactionState.fid

    // Compute vital ratings
    const lcpRating = rateVital('lcp', lcpValue)
    const fcpRating = rateVital('fcp', fcpValue)
    const clsRating = rateVital('cls', clsValue)
    const inpRating = rateVital('inp', inpValue)
    const ttfbRating = rateVital('ttfb', ttfbValue)
    const fidRating = rateVital('fid', fidValue)

    // Compute benchmark score
    const allBenchmarks = {
      jsExecutionScore: jsResult.jsExecutionScore,
      domManipulationScore:
        domResult.domManipulationScore,
      canvasRenderScore:
        canvasResult.canvasRenderScore,
      memoryAccessScore:
        memoryResult.memoryAccessScore,
      cssAnimationScore:
        cssResult.cssAnimationScore,
      eventLoopScore: eventLoopResult.eventLoopScore
    }

    const benchmarkScore =
      computeBenchmarkScore(allBenchmarks)

    // Device comparisons
    const comparisons =
      computeDeviceComparisons(benchmarkScore)

    // Vitals data object
    const vitalsData = {
      lcp: lcpValue,
      fcp: fcpValue,
      cls: clsValue,
      inp: inpValue,
      ttfb: ttfbValue,
      fid: fidValue
    }

    // Speed score
    const speedScore = computeSpeedScore(
      vitalsData,
      benchmarkScore
    )

    const speedData = {
      // Core Web Vitals
      lcp: lcpValue,
      lcpRating: lcpRating,
      fcp: fcpValue,
      fcpRating: fcpRating,
      cls: clsValue,
      clsRating: clsRating,
      inp: inpValue,
      inpRating: inpRating,
      ttfb: ttfbValue,
      ttfbRating: ttfbRating,
      fid: fidValue,
      fidRating: fidRating,

      // Browser benchmarks
      jsExecutionScore: jsResult.jsExecutionScore,
      jsExecutionMs: jsResult.jsExecutionMs,
      domManipulationScore:
        domResult.domManipulationScore,
      domManipulationMs: domResult.domManipulationMs,
      canvasRenderScore:
        canvasResult.canvasRenderScore,
      canvasRenderMs: canvasResult.canvasRenderMs,
      memoryAccessScore:
        memoryResult.memoryAccessScore,
      memoryAccessMs: memoryResult.memoryAccessMs,
      cssAnimationScore:
        cssResult.cssAnimationScore,
      cssAnimationFPS: cssResult.cssAnimationFPS,
      eventLoopScore: eventLoopResult.eventLoopScore,
      eventLoopAvgMs: eventLoopResult.eventLoopAvgMs,
      benchmarkScore: benchmarkScore,

      // Device comparisons
      vsAverageMobile: comparisons.vsAverageMobile,
      vsAverageDesktop:
        comparisons.vsAverageDesktop,
      vsTopTier: comparisons.vsTopTier,
      percentileRanking:
        comparisons.percentileRanking,

      // Speed score
      speedScore: speedScore
    }

    // Update STATE
    updateSpeed(speedData)
    published = true
    markEngineComplete('speed')

    logPerformance(
      'INFO',
      `Speed analysis complete — ` +
      `LCP: ${lcpValue}ms (${lcpRating}) — ` +
      `FCP: ${fcpValue}ms (${fcpRating}) — ` +
      `Benchmark: ${benchmarkScore} — ` +
      `Speed Score: ${speedScore}`
    )

    return speedData
  }

  // Cleanup observers
  const cleanup = () => {
    observers.forEach(obs => {
      try { obs.disconnect() } catch {}
    })
  }

  return {
    collect,
    cleanup,
    observeLCP,
    observeFCP,
    observeCLS,
    observeINP,
        observeFID,
        watchInteractions,
        whenIdle,
    computeDeviceComparisons,
    inpFromInteractions,
    rateVital,
    getTTFB,
    benchmarkJSExecution,
    benchmarkDOMManipulation,
    benchmarkCanvasRender,
    benchmarkMemoryAccess,
    benchmarkCSSAnimation,
    benchmarkEventLoop,
    computeBenchmarkScore,
    computeSpeedScore
  }

})()
