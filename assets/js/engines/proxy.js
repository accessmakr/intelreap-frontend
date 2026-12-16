// ─────────────────────────────────────────
// PROXY INTELLIGENCE ENGINE
// Powers Canvas 3 — VPN, Proxy & Routing
// Calls backend proxy-intelligence API
// enriched with frontend browser signals
// ─────────────────────────────────────────

const ProxyEngine = (() => {

  // ───────────────────────────────────────
  // BUILD BROWSER SIGNALS
  // Collects frontend signals that the
  // backend cannot detect on its own
  // ───────────────────────────────────────

  const buildBrowserSignals = () => {
    return {
      // Browser timezone
      tz: getBrowserTimezone(),

      // Browser language
      lang: getBrowserLanguage(),

      // ASN from STATE (set by IP engine)
      asn: STATE.network.asnNumber
        ? String(STATE.network.asnNumber)
        : null,

      // Org name from STATE
      org: STATE.network.asnOwner ||
        STATE.identity.org ||
        null,

      // Country code from STATE
      cc: STATE.identity.countryCode || null
    }
  }

  // ───────────────────────────────────────
  // BUILD QUERY STRING
  // Passes browser signals to backend
  // as query parameters
  // ───────────────────────────────────────

  const buildQueryString = (signals) => {
    const params = new URLSearchParams()

    if (signals.tz) {
      params.append('tz', signals.tz)
    }
    if (signals.lang) {
      params.append('lang', signals.lang)
    }
    if (signals.asn) {
      params.append('asn', signals.asn)
    }
    if (signals.org) {
      params.append('org', signals.org)
    }
    if (signals.cc) {
      params.append('cc', signals.cc)
    }

    const qs = params.toString()
    return qs ? `?${qs}` : ''
  }

  // ───────────────────────────────────────
  // WEBRTC ADDRESS MATCH
  // Compares the public addresses the browser
  // reports through WebRTC with the addresses
  // this site sees for the same device (the
  // main address and the other one, if any).
  //   PASS         every comparable address matches
  //   FAIL         WebRTC reports a different address
  //                of the same IP version
  //   INCONCLUSIVE nothing of the same version to
  //                compare with
  //   UNKNOWN      WebRTC gave no public address
  // ───────────────────────────────────────

  // Reverse DNS Match: what the backend found, in words the
  // value translator knows in every language
  const REVERSE_DNS_WORDS = {
    PASS: 'Matches',
    FAIL: 'Does not match',
    NO_RECORD: 'No record',
    NOT_CHECKED: 'Not Checked'
  }

  const WEBRTC_DIFF_FLAG =
    'WebRTC address differs from connection address'

  const ipVersionOf = (ip) =>
    String(ip).includes(':') ? 6 : 4

  // First 64 bits of an IPv6 address as a string,
  // or null when the form is not understood
  const ipv6Prefix64 = (ip) => {
    let v = String(ip).toLowerCase().replace(/%.*$/, '')
    if (v.includes('.')) return null
    const halves = v.split('::')
    if (halves.length > 2) return null
    const head = halves[0] ? halves[0].split(':') : []
    const tail = halves.length === 2 && halves[1]
      ? halves[1].split(':')
      : []
    let groups
    if (halves.length === 2) {
      const gap = 8 - head.length - tail.length
      if (gap < 0) return null
      groups = [...head, ...Array(gap).fill('0'), ...tail]
    } else {
      groups = head
    }
    if (groups.length !== 8) return null
    if (!groups.every(g => /^[0-9a-f]{1,4}$/.test(g))) {
      return null
    }
    return groups
      .slice(0, 4)
      .map(g => parseInt(g, 16).toString(16))
      .join(':')
  }

  // IPv4 must be identical. IPv6 is compared on the
  // first 64 bits, because a device can hold several
  // addresses inside the same network.
  const sameAddress = (a, b) => {
    if (ipVersionOf(a) !== ipVersionOf(b)) return false
    if (ipVersionOf(a) === 4) {
      return String(a).trim() === String(b).trim()
    }
    const pa = ipv6Prefix64(a)
    const pb = ipv6Prefix64(b)
    return pa !== null && pa === pb
  }

  const compareWebRTC = (webrtcIPs, knownIPs) => {
    const seen = Array.isArray(webrtcIPs)
      ? webrtcIPs.filter(Boolean)
      : []
    const known = Array.isArray(knownIPs)
      ? knownIPs.filter(Boolean)
      : []

    if (seen.length === 0) {
      return { result: 'UNKNOWN', comparisons: [] }
    }

    const comparisons = seen.map((w) => {
      const sameVersion = known.filter(
        k => ipVersionOf(k) === ipVersionOf(w)
      )
      let outcome = 'no-reference'
      if (sameVersion.length > 0) {
        outcome = sameVersion.some(k => sameAddress(w, k))
          ? 'match'
          : 'differ'
      }
      return {
        address: w,
        version: ipVersionOf(w),
        outcome: outcome
      }
    })

    let result = 'INCONCLUSIVE'
    if (comparisons.some(c => c.outcome === 'differ')) {
      result = 'FAIL'
    } else if (comparisons.some(c => c.outcome === 'match')) {
      result = 'PASS'
    }
    return { result, comparisons }
  }

  const checkWebRTCMismatch = () => {
    const sec = STATE.security || {}
    const localIP = sec.localIp || null
    const webrtcPublicIPs = Array.isArray(sec.webrtcPublicIPs)
      ? sec.webrtcPublicIPs
      : []

    const knownIPs = [
      STATE.identity.ip,
      STATE.identity.alt && STATE.identity.alt.ip
    ].filter(Boolean)

    const cmp = compareWebRTC(webrtcPublicIPs, knownIPs)

    // Kept from the earlier check: whether the local
    // address (when the browser exposes one) is in a
    // standard private range
    const isStandardPrivate = localIP
      ? localIP.startsWith('192.168.') ||
        localIP.startsWith('10.') ||
        localIP.startsWith('172.16.') ||
        localIP.startsWith('172.17.') ||
        localIP.startsWith('172.18.') ||
        localIP.startsWith('172.19.') ||
        localIP.startsWith('172.2') ||
        localIP.startsWith('172.3')
      : null

    return {
      webrtcMatch: cmp.result,
      webrtcMismatchDetails: {
        localIP: localIP,
        isStandardPrivate: isStandardPrivate,
        webrtcPublicIPs: webrtcPublicIPs,
        knownIPs: knownIPs,
        comparisons: cmp.comparisons
      }
    }
  }

  // The other address of the device can arrive after
  // the proxy scan finished, so the match is worked
  // out again when it does.
  const refreshWebrtcMatch = () => {
    if (
      !STATE.meta ||
      !STATE.meta.enginesComplete ||
      !STATE.meta.enginesComplete.proxy
    ) {
      return
    }
    const previous = STATE.vpn.webrtcMatch
    const check = checkWebRTCMismatch()
    if (check.webrtcMatch === previous) return

    const flags = (STATE.vpn.detectionFlags || [])
      .filter(f => f !== WEBRTC_DIFF_FLAG)
    if (check.webrtcMatch === 'FAIL') {
      flags.push(WEBRTC_DIFF_FLAG)
    }

    updateVPN({
      webrtcMatch: check.webrtcMatch,
      webrtcDetails: check.webrtcMismatchDetails,
      detectionFlags: flags
    })

    if (check.webrtcMatch === 'FAIL' && previous !== 'FAIL') {
      logSecurity(
        'WARNING',
        'WebRTC address differs from the address ' +
        'this site sees for the connection'
      )
    }
    triggerRender()
  }

  // ───────────────────────────────────────
  // FETCH PROXY INTELLIGENCE
  // Calls backend with browser signals
  // ───────────────────────────────────────

  const fetchProxyIntelligence = async () => {
    logAPI(
      'INFO',
      'Fetching proxy intelligence from backend'
    )

    try {
      const signals = buildBrowserSignals()
      const queryString = buildQueryString(signals)

      const url =
        NDIC_CONFIG.BACKEND_URL +
        NDIC_CONFIG.ENDPOINTS.proxyIntelligence +
        queryString

      const controller = new AbortController()
      const timeout = setTimeout(
        () => controller.abort(),
        NDIC_CONFIG.LIMITS.apiTimeoutMs
      )

      STATE.meta.apiCallCount++

      const response = await fetch(url, {
        method: 'GET',
        signal: controller.signal
      })

      clearTimeout(timeout)

      if (!response.ok) {
        throw new Error(
          `Proxy intelligence error: ` +
          `${response.status}`
        )
      }

      const result = await response.json()

      if (!result.success || !result.data) {
        throw new Error(
          'Proxy intelligence response invalid'
        )
      }

      return result.data

    } catch (error) {
      STATE.meta.errorCount++
      logBackendError(
        'proxy-intelligence',
        error.message
      )
      return null
    }
  }

  // ───────────────────────────────────────
  // MERGE BACKEND AND FRONTEND DATA
  // Combines API response with
  // frontend browser signals
  // ───────────────────────────────────────

  const mergeProxyData = (apiData) => {
    const webrtcCheck = checkWebRTCMismatch()

    // Use API data as base
    // Fill gaps with our own signals
    return {
      // Core detection results
      vpnDetected: apiData?.vpnDetected ||
        'unknown',
      proxyDetected: apiData?.proxyDetected ||
        'unknown',
      torDetected: apiData?.torDetected ||
        'no',
      datacenterDetected:
        apiData?.datacenterDetected || 'no',
      ipClassification:
        apiData?.ipClassification ||
        'Unknown',

      // ASN ownership
      asnOwnershipType:
        apiData?.asnOwnershipType ||
        STATE.network.asnType ||
        'Unknown',

      // Mismatch signals
      // Backend provides timezone and language
      // Frontend provides WebRTC
      timezoneMatch: apiData?.timezoneMatch ||
        'UNKNOWN',
      languageMatch: apiData?.languageMatch ||
        'UNKNOWN',
      webrtcMatch: webrtcCheck.webrtcMatch,

      // Reverse DNS match (looked up by the backend; not
      // possible from the browser). Older answers without it
      // stay "Not Checked"
      reverseDnsMatch:
        REVERSE_DNS_WORDS[apiData?.reverseDnsMatch] ||
        'Not Checked',

      // Scores
      fraudScore: apiData?.fraudScore ?? null,
      abuseScore: apiData?.abuseScore ?? null,
      botDetected: apiData?.botDetected || 'no',
      trustScore: apiData?.trustScore ?? null,

      // Route classification
      routeClassification:
        apiData?.routeClassification ||
        'Unknown',

      // Detection flags
      detectionFlags: [
        ...(apiData?.detectionFlags || []),
        ...(webrtcCheck.webrtcMismatchDetails
          ?.isStandardPrivate === false
          ? ['non-standard WebRTC local IP']
          : []),
        ...(webrtcCheck.webrtcMatch === 'FAIL'
          ? [WEBRTC_DIFF_FLAG]
          : [])
      ],

      // Confidence
      confidence: apiData?.confidence ||
        'low',

      // Sources
      primarySource: apiData?.primarySource ||
        'unknown',
      engineSource: apiData?.engineSource ||
        'unknown',

      // Org analysis
      orgAnalysis: apiData?.orgAnalysis || null,

      // Mismatch analysis from backend
      mismatchAnalysis:
        apiData?.mismatchAnalysis || null,

      // Whether paid API was consulted
      paidAPIConsulted:
        apiData?.paidAPIConsulted || false,

      // WebRTC details
      webrtcDetails:
        webrtcCheck.webrtcMismatchDetails
    }
  }

  // ───────────────────────────────────────
  // LOG VPN STATUS TO FEED
  // ───────────────────────────────────────

  const logVPNStatus = (vpnData) => {
    if (vpnData.torDetected === 'yes') {
      logVPNDetected('TOR network')
      logSecurity(
        'CRITICAL',
        'TOR exit node detected on connection'
      )
    } else if (vpnData.vpnDetected === 'yes') {
      logVPNDetected('VPN')
    } else if (
      vpnData.vpnDetected === 'maybe' ||
      vpnData.routeClassification === 'Suspect'
    ) {
      logVPN(
        'WARNING',
        `VPN suspicion — Trust score: ` +
        `${vpnData.trustScore}/100`
      )
    } else {
      logVPN(
        'INFO',
        `Route classification: ` +
        `${vpnData.routeClassification} — ` +
        `Trust: ${vpnData.trustScore}/100`
      )
    }

    // Log mismatch signals
    if (vpnData.timezoneMatch === 'FAIL') {
      logSecurity(
        'WARNING',
        'Timezone mismatch detected — ' +
        'IP location does not match ' +
        'browser timezone'
      )
    }

    if (vpnData.webrtcMatch === 'FAIL') {
      logSecurity(
        'WARNING',
        'WebRTC address differs from the address ' +
        'this site sees for the connection'
      )
    }

    if (vpnData.languageMatch === 'FAIL') {
      logSecurity(
        'WARNING',
        'Language mismatch detected — ' +
        'IP location does not match ' +
        'browser language'
      )
    }
  }

  // ───────────────────────────────────────
  // TRIGGER CANVAS RENDER
  // ───────────────────────────────────────

  const triggerRender = () => {
    if (typeof Canvas3 !== 'undefined') {
      Canvas3.render()
    }
    if (typeof Canvas7 !== 'undefined' && Canvas7.render) {
      try { Canvas7.render() } catch (e) { /* the panel may not be ready */ }
    }
  }

  // ───────────────────────────────────────
  // MAIN COLLECTION FUNCTION
  // ───────────────────────────────────────

  const collect = async () => {
    logSystem(
      'INFO',
      'Proxy intelligence engine collecting'
    )

    // Wait for IP engine to complete
    // We need country code and ASN
    // before calling proxy backend
    let waitAttempts = 0
    while (
      !STATE.meta.enginesComplete.ip &&
      waitAttempts < 20
    ) {
      await sleep(500)
      waitAttempts++
    }

    // Fetch from backend
    const apiData = await fetchProxyIntelligence()

    // Merge with frontend signals
    const proxyData = mergeProxyData(apiData)

    // Update STATE.vpn
    updateVPN(proxyData)

    // Mark engine complete
    markEngineComplete('proxy')

    // Log VPN status to feed
    logVPNStatus(proxyData)

    // Log backend response
    if (apiData) {
      logBackendResponse(
        'proxy-intelligence',
        apiData.responseTime,
        apiData.fromCache
      )
    }

    // Trigger canvas render
    triggerRender()

    logSystem(
      'INFO',
      `Proxy scan complete — ` +
      `VPN: ${proxyData.vpnDetected} — ` +
      `Trust: ${proxyData.trustScore} — ` +
      `Route: ${proxyData.routeClassification}`
    )

    return proxyData
  }

  return {
    collect,
    fetchProxyIntelligence,
    buildBrowserSignals,
    checkWebRTCMismatch,
    compareWebRTC,
    refreshWebrtcMatch,
    mergeProxyData
  }

})()
