// ─────────────────────────────────────────
// SECURITY INTELLIGENCE ENGINE
// Powers Canvas 7 — Security & Privacy Panel
// Complete browser security, privacy and
// exposure detection
// ─────────────────────────────────────────

const SecurityEngine = (() => {

  // ───────────────────────────────────────
  // HTTPS AND SECURE CONTEXT
  // ───────────────────────────────────────

  const detectHTTPS = () => {
    const protocol = window.location.protocol
    const isHTTPS = protocol === 'https:'
    const isSecureContext =
      window.isSecureContext === true
    const isLocalhost =
      window.location.hostname === 'localhost' ||
      window.location.hostname === '127.0.0.1' ||
      window.location.hostname === '::1'

    return {
      httpsStatus: isHTTPS
        ? 'Secure'
        : 'Not Secure',
      protocol: protocol,
      secureContext: isSecureContext
        ? 'Yes'
        : 'No',
      isSecureContext: isSecureContext,
      isLocalhost: isLocalhost
    }
  }

  // ───────────────────────────────────────
  // MIXED CONTENT DETECTION
  // ───────────────────────────────────────

  const detectMixedContent = () => {
    const isHTTPS =
      window.location.protocol === 'https:'

    if (!isHTTPS) {
      return {
        mixedContent: 'N/A — Not on HTTPS',
        mixedContentRisk: 'none'
      }
    }

    // Check for HTTP resources loaded
    // on HTTPS page
    const resources =
      performance.getEntriesByType('resource')

    const httpResources = resources.filter(r =>
      r.name.startsWith('http://')
    )

    return {
      mixedContent: httpResources.length > 0
        ? `${httpResources.length} HTTP resources detected`
        : 'None detected',
      mixedContentRisk: httpResources.length > 0
        ? 'medium'
        : 'none',
      httpResourceCount: httpResources.length
    }
  }

  // ───────────────────────────────────────
  // WEBRTC IP EXPOSURE DETECTION
  // Attempts to extract local IP via WebRTC
  // This is the most important privacy leak
  // ───────────────────────────────────────

  // Reads the address of one ICE candidate line:
  // "candidate:<id> <comp> <proto> <prio> <address> <port> typ <type> ..."
  // Returns the address only when it is a public one
  // (not private, link-local, unique-local, loopback,
  // carrier-grade NAT, unspecified or a .local name).
  const parseWebRTCPublicAddress = (candidate) => {
    if (typeof candidate !== 'string') return null
    const parts = candidate.trim().split(/\s+/)
    if (parts.length < 8 || parts[6] !== 'typ') return null
    const type = parts[7]
    if (type !== 'srflx' && type !== 'host' && type !== 'prflx') {
      return null
    }
    const ip = parts[4].replace(/%.*$/, '').toLowerCase()

    if (/^(\d{1,3}\.){3}\d{1,3}$/.test(ip)) {
      const o = ip.split('.').map(Number)
      if (o.some(n => n > 255)) return null
      if (o[0] === 0 || o[0] === 10 || o[0] === 127) return null
      if (o[0] === 169 && o[1] === 254) return null
      if (o[0] === 172 && o[1] >= 16 && o[1] <= 31) return null
      if (o[0] === 192 && o[1] === 168) return null
      if (o[0] === 100 && o[1] >= 64 && o[1] <= 127) return null
      if (o[0] >= 224) return null
      return ip
    }

    if (/^[0-9a-f:]+$/.test(ip) && ip.includes(':')) {
      if (ip === '::' || ip === '::1') return null
      if (/^fe[89ab]/.test(ip)) return null
      if (/^f[cd]/.test(ip)) return null
      if (/^ff/.test(ip)) return null
      return ip
    }

    return null
  }

  const detectWebRTCExposure = () => {
    return new Promise((resolve) => {
      const result = {
        webrtcExposure: 'Safe',
        localIp: null,
        publicIpViaWebRTC: null,
        webrtcIpMatch: null,
        localIPs: [],
        publicIPs: [],
        webrtcPublicIPs: []
      }

      // Check if WebRTC is available
      const RTCPeer =
        window.RTCPeerConnection ||
        window.webkitRTCPeerConnection ||
        window.mozRTCPeerConnection

      if (!RTCPeer) {
        result.webrtcExposure = 'Safe'
        result.webrtcIpMatch = 'N/A'
        resolve(result)
        return
      }

      let pc = null
      const timeout = setTimeout(() => {
        try { pc?.close() } catch {}
        resolve(result)
      }, 5000)

      try {
        pc = new RTCPeer({
          iceServers: [
            {
              urls: 'stun:stun.l.google.com:19302'
            }
          ]
        })

        pc.createDataChannel('')

        pc.onicecandidate = (event) => {
          if (!event || !event.candidate) {
            clearTimeout(timeout)
            try { pc?.close() } catch {}

            // Analyze found IPs
            if (result.localIPs.length > 0) {
              result.localIp = result.localIPs[0]
              result.webrtcExposure = 'Exposed'
            }

            resolve(result)
            return
          }

          const candidate =
            event.candidate.candidate

          // Public address as the browser reports it.
          // Read from the candidate's own address field
          // so compressed IPv6 addresses are kept too.
          const pub = parseWebRTCPublicAddress(candidate)
          if (
            pub &&
            !result.webrtcPublicIPs.includes(pub)
          ) {
            result.webrtcPublicIPs.push(pub)
          }

          // Extract IP addresses from
          // ICE candidate string
          const ipRegex =
            /([0-9]{1,3}(\.[0-9]{1,3}){3}|[a-f0-9]{1,4}(:[a-f0-9]{1,4}){7})/g

          const matches =
            candidate.match(ipRegex) || []

          for (const ip of matches) {
            // Classify the IP
            if (isPrivateIP(ip)) {
              if (!result.localIPs.includes(ip)) {
                result.localIPs.push(ip)
              }
            } else if (
              !ip.startsWith('0.') &&
              !ip.startsWith('127.')
            ) {
              if (!result.publicIPs.includes(ip)) {
                result.publicIPs.push(ip)
              }
            }
          }
        }

        pc.createOffer()
          .then(offer => pc.setLocalDescription(offer))
          .catch(() => {
            clearTimeout(timeout)
            resolve(result)
          })

      } catch {
        clearTimeout(timeout)
        try { pc?.close() } catch {}
        resolve(result)
      }
    })
  }

  // ───────────────────────────────────────
  // STORAGE ACCESS DETECTION
  // ───────────────────────────────────────

  // A page cannot test third-party cookies without loading something from
  // another site, which this panel does not do. So the answer comes from
  // the browser's own default: Safari and every iPhone browser (WebKit)
  // block them, Brave blocks them, and Firefox gives each site its own
  // separate cookie jar so they cannot follow you. Chrome, Edge and the
  // others allow them unless you changed the setting (Chrome blocks them in
  // Incognito, which a page cannot see).
  const inferThirdPartyCookies = () => {
    if (!navigator.cookieEnabled) return 'Blocked'
    const ua = navigator.userAgent || ''
    const isBrave = typeof navigator.brave !== 'undefined'
    const isFirefox = /Firefox\/|FxiOS\//.test(ua)
    const isWebKitOnly = /Safari\//.test(ua) &&
      !/Chrome\/|Chromium\/|CriOS\/|Edg\/|EdgA\/|OPR\/|SamsungBrowser\//.test(ua)
    const isIOS = /iPhone|iPad|iPod/.test(ua) ||
      (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1)
    if (isBrave || isFirefox || isWebKitOnly || isIOS) return 'Blocked'
    return 'Likely Enabled'
  }

  // IndexedDB: opening a database is the real test. The API existing is not
  // enough, because with cookies blocked or in some private modes it exists
  // but refuses to open.
  const probeIndexedDB = () => new Promise((resolve) => {
    if (!('indexedDB' in window)) return resolve('Unavailable')
    let done = false
    const finish = (v) => { if (!done) { done = true; resolve(v) } }
    const timer = setTimeout(() => finish('Blocked'), 2000)
    try {
      const req = indexedDB.open('__ndic_idb_test')
      req.onsuccess = () => {
        clearTimeout(timer)
        try { req.result.close(); indexedDB.deleteDatabase('__ndic_idb_test') } catch (e) { /* ignore */ }
        finish('Available')
      }
      req.onerror = () => { clearTimeout(timer); finish('Blocked') }
      req.onblocked = () => { clearTimeout(timer); finish('Blocked') }
    } catch (e) {
      clearTimeout(timer); finish('Blocked')
    }
  })

  // The page's own response headers. JavaScript cannot read the headers of
  // the page it is running on, but one same-origin HEAD request for the page
  // returns them, so Referrer Policy and Content Security Policy can be
  // reported as the site really sends them. Fails quietly to the old checks.
  const readOwnHeaders = async () => {
    try {
      const ctl = new AbortController()
      const timer = setTimeout(() => ctl.abort(), 2500)
      const res = await fetch(window.location.href, {
        method: 'HEAD',
        credentials: 'omit',
        signal: ctl.signal
      })
      clearTimeout(timer)
      return {
        read: true,
        referrerPolicy: res.headers.get('referrer-policy'),
        csp: res.headers.get('content-security-policy')
      }
    } catch (e) {
      return { read: false }
    }
  }

  const detectStorageAccess = () => {
    // localStorage
    let localStorageAccess = 'Unavailable'
    try {
      const testKey = '__ndic_ls_test'
      localStorage.setItem(testKey, '1')
      localStorage.removeItem(testKey)
      localStorageAccess = 'Available'
    } catch {
      localStorageAccess = 'Blocked'
    }

    // sessionStorage
    let sessionStorageAccess = 'Unavailable'
    try {
      const testKey = '__ndic_ss_test'
      sessionStorage.setItem(testKey, '1')
      sessionStorage.removeItem(testKey)
      sessionStorageAccess = 'Available'
    } catch {
      sessionStorageAccess = 'Blocked'
    }

    // IndexedDB
    let indexedDbAccess = 'Unavailable'
    try {
      if ('indexedDB' in window) {
        indexedDbAccess = 'Available'
      }
    } catch {
      indexedDbAccess = 'Blocked'
    }

    // Cookie access
    let cookieAccess = 'Unavailable'
    try {
      document.cookie =
        '__ndic_test=1; SameSite=Strict'
      if (
        document.cookie.includes('__ndic_test')
      ) {
        cookieAccess = 'Available'
        // Clean up
        document.cookie =
          '__ndic_test=; expires=Thu, 01 Jan 1970 00:00:00 GMT'
      } else {
        cookieAccess = 'Blocked'
      }
    } catch {
      cookieAccess = 'Blocked'
    }

    // Third-party cookie support
    // Cannot directly test without
    // cross-origin iframe
    // We infer from browser/context
    const thirdPartyCookies = inferThirdPartyCookies()

    return {
      localStorageAccess,
      sessionStorageAccess,
      indexedDbAccess,
      cookieAccess,
      thirdPartyCookies
    }
  }

  // ───────────────────────────────────────
  // PERMISSIONS DETECTION
  // ───────────────────────────────────────

  const detectPermissions = async () => {
    const permissionNames = [
      'camera',
      'microphone',
      'geolocation',
      'notifications',
      'push',
      'midi',
      'ambient-light-sensor',
      'accelerometer',
      'gyroscope',
      'magnetometer',
      'clipboard-read',
      'clipboard-write',
      'payment-handler',
      'idle-detection',
      'periodic-background-sync',
      'screen-wake-lock',
      'nfc',
      'bluetooth'
    ]

    const permissions = {}

    if (!navigator.permissions) {
      return {
        cameraPermission: 'API Unavailable',
        microphonePermission: 'API Unavailable',
        locationPermission: 'API Unavailable',
        notificationPermission:
          'Notification' in window
            ? Notification.permission
            : 'API Unavailable',
        allPermissions: {}
      }
    }

    for (const name of permissionNames) {
      try {
        const status =
          await navigator.permissions.query({
            name: name
          })
        permissions[name] = status.state
      } catch {
        permissions[name] = 'unavailable'
      }
    }

    return {
      cameraPermission:
        permissions['camera'] || 'Unknown',
      microphonePermission:
        permissions['microphone'] || 'Unknown',
      locationPermission:
        permissions['geolocation'] || 'Unknown',
      notificationPermission:
        permissions['notifications'] ||
        ('Notification' in window
          ? Notification.permission
          : 'Unknown'),
      clipboardReadPermission:
        permissions['clipboard-read'] ||
        'Unknown',
      clipboardWritePermission:
        permissions['clipboard-write'] ||
        'Unknown',
      pushPermission:
        permissions['push'] || 'Unknown',
      allPermissions: permissions
    }
  }

  // ───────────────────────────────────────
  // DO NOT TRACK DETECTION
  // ───────────────────────────────────────

  const detectDoNotTrack = () => {
    const dnt =
      navigator.doNotTrack ||
      window.doNotTrack ||
      navigator.msDoNotTrack

    let status = 'Not Set'
    if (dnt === '1' || dnt === 'yes') {
      status = 'Enabled'
    } else if (dnt === '0' || dnt === 'no') {
      status = 'Disabled'
    }

    return { doNotTrack: status }
  }

  // ───────────────────────────────────────
  // REFERRER POLICY DETECTION
  // ───────────────────────────────────────

  const detectReferrerPolicy = (headers) => {
    // The header the page was served with comes first
    if (headers && headers.read && headers.referrerPolicy) {
      return { referrerPolicy: headers.referrerPolicy }
    }
    // Check meta tag
    const metaReferrer = document.querySelector(
      'meta[name="referrer"]'
    )

    if (metaReferrer) {
      return {
        referrerPolicy: metaReferrer.content ||
          'Set but empty'
      }
    }

    // Check document referrerPolicy
    if (document.referrerPolicy) {
      return {
        referrerPolicy: document.referrerPolicy
      }
    }

    return {
      referrerPolicy: 'Not Set'
    }
  }

  // ───────────────────────────────────────
  // CSP DETECTION
  // ───────────────────────────────────────

  const detectCSP = (headers) => {
    if (headers && headers.read && headers.csp) {
      return { cspPresence: 'Present (Header)', cspType: 'header' }
    }
    // Check meta tag CSP
    const metaCSP = document.querySelector(
      'meta[http-equiv="Content-Security-Policy"]'
    )

    if (metaCSP) {
      return {
        cspPresence: 'Present (Meta Tag)',
        cspType: 'meta'
      }
    }

    // The headers were read and none is a CSP: the page sends none.
    // If they could not be read, say so.
    if (headers && headers.read) {
      return { cspPresence: 'Not Set', cspType: null }
    }
    return {
      cspPresence: 'Not Detectable via JS',
      cspType: null
    }
  }

  // ───────────────────────────────────────
  // FINGERPRINTING SURFACE DETECTION
  // Measures how much data browser exposes
  // ───────────────────────────────────────

  const detectFingerprintSurface = () => {
    const surfaces = []

    if (navigator.hardwareConcurrency) {
      surfaces.push('CPU cores exposed')
    }
    if (navigator.deviceMemory) {
      surfaces.push('RAM estimate exposed')
    }
    if (window.devicePixelRatio > 1) {
      surfaces.push('High DPI screen exposed')
    }
    if (navigator.plugins?.length > 0) {
      surfaces.push(
        `${navigator.plugins.length} plugins exposed`
      )
    }
    if (navigator.languages?.length > 1) {
      surfaces.push(
        `${navigator.languages.length} languages exposed`
      )
    }
    if (screen.colorDepth) {
      surfaces.push('Color depth exposed')
    }

    return {
      fingerprintSurfaces: surfaces,
      fingerprintSurfaceCount: surfaces.length
    }
  }

  // ───────────────────────────────────────
  // SECURITY SCORE COMPUTATION
  // ───────────────────────────────────────

  const computeSecurityScore = (data) => {
    let score = 0
    // Points that could be earned on this browser. A check the browser
    // cannot answer is left out of both sides, so it neither helps nor hurts.
    let possible = 20 + 10 + 20 + 10 + 5 + 5
    const decided = (v) => v === 'granted' || v === 'denied' || v === 'prompt'
    if (decided(data.cameraPermission)) possible += 5
    if (decided(data.microphonePermission)) possible += 5
    if (decided(data.locationPermission)) possible += 5
    const flags = []
    const warnings = []

    // HTTPS (20 points)
    // Uses the page protocol, separate from
    // the secure-context check below
    if (data.isHTTPS) {
      score += 20
    } else {
      flags.push('Connection is not secure')
    }

    // Secure Context (10 points)
    if (data.isSecureContext) {
      score += 10
    }

    // WebRTC not exposed (20 points)
    if (data.webrtcExposure === 'Safe') {
      score += 20
    } else if (data.webrtcExposure === 'Exposed') {
      flags.push(
        'Local IP exposed via WebRTC'
      )
    }

    // No mixed content (10 points)
    if (data.mixedContentRisk === 'none') {
      score += 10
    } else {
      warnings.push('Mixed content detected')
    }

    // Do Not Track (5 points)
    if (data.doNotTrack === 'Enabled') {
      score += 5
    }

    // Storage access is shown on its own rows but does not score:
    // blocking cookies or storage is not a security weakness, and it
    // used to cost 10 points.


    // Camera not granted (5 points)
    if (
      data.cameraPermission === 'denied' ||
      data.cameraPermission === 'prompt'
    ) {
      score += 5
    } else if (
      data.cameraPermission === 'granted'
    ) {
      warnings.push('Camera access granted')
    }

    // Microphone not granted (5 points)
    if (
      data.microphonePermission === 'denied' ||
      data.microphonePermission === 'prompt'
    ) {
      score += 5
    } else if (
      data.microphonePermission === 'granted'
    ) {
      warnings.push('Microphone access granted')
    }

    // Location not granted (5 points)
    if (
      data.locationPermission === 'denied' ||
      data.locationPermission === 'prompt'
    ) {
      score += 5
    } else if (
      data.locationPermission === 'granted'
    ) {
      warnings.push('Location access granted')
    }

    // Low fingerprint surface (5 points)
    if (data.fingerprintSurfaceCount <= 3) {
      score += 5
    }

    // Scale the points earned to the points that could be earned
    // here, so a clean scan can reach 100.
    score = Math.round((score / possible) * 100)

    // Determine risk level
    let riskLevel = 'Low'
    if (score < 40) riskLevel = 'Critical'
    else if (score < 60) riskLevel = 'High'
    else if (score < 75) riskLevel = 'Medium'

    return {
      securityScore: Math.min(100, score),
      riskLevel: riskLevel,
      securityFlags: flags,
      securityWarnings: warnings
    }
  }

  // ───────────────────────────────────────
  // MAIN COLLECTION FUNCTION
  // ───────────────────────────────────────

  const collect = async () => {
    logSystem(
      'INFO',
      'Security engine collecting'
    )

    // Run synchronous checks immediately
    const httpsData = detectHTTPS()
    const mixedContentData = detectMixedContent()
    const storageData = detectStorageAccess()
    const dntData = detectDoNotTrack()
    const ownHeaders = await readOwnHeaders()
    const referrerData = detectReferrerPolicy(ownHeaders)
    const cspData = detectCSP(ownHeaders)
    const fingerprintData =
      detectFingerprintSurface()
    storageData.indexedDbAccess = await probeIndexedDB()


    // Run async checks in parallel
    const [webrtcData, permissionsData] =
      await Promise.all([
        detectWebRTCExposure(),
        detectPermissions()
      ])

    // Flatten all data
    const allData = {
      ...httpsData,
      ...mixedContentData,
      ...webrtcData,
      ...storageData,
      ...permissionsData,
      ...dntData,
      ...referrerData,
      ...cspData,
      ...fingerprintData
    }

    // Compute security score
    const scoreData = computeSecurityScore({
      isHTTPS: httpsData.protocol === 'https:',
      isSecureContext: httpsData.isSecureContext,
      webrtcExposure: webrtcData.webrtcExposure,
      mixedContentRisk:
        mixedContentData.mixedContentRisk,
      doNotTrack: dntData.doNotTrack,
      localStorageAccess:
        storageData.localStorageAccess,
      cookieAccess: storageData.cookieAccess,
      cameraPermission:
        permissionsData.cameraPermission,
      microphonePermission:
        permissionsData.microphonePermission,
      locationPermission:
        permissionsData.locationPermission,
      fingerprintSurfaceCount:
        fingerprintData.fingerprintSurfaceCount
    })

    const securityData = {
      ...allData,
      ...scoreData
    }

    // Update STATE
    updateSecurity(securityData)
    markEngineComplete('security')

    // Log any security flags
    if (
      webrtcData.webrtcExposure === 'Exposed'
    ) {
      logWebRTCExposure(
        webrtcData.localIp || 'unknown'
      )
    }

    if (scoreData.securityFlags.length > 0) {
      scoreData.securityFlags.forEach(flag => {
        logSecurityFlag(flag)
      })
    }

    logSystem(
      'INFO',
      `Security scan complete — ` +
      `Score: ${scoreData.securityScore} — ` +
      `Risk: ${scoreData.riskLevel} — ` +
      `Flags: ${scoreData.securityFlags.length}`
    )

    return securityData
  }

  return {
    collect,
    detectHTTPS,
    detectWebRTCExposure,
    parseWebRTCPublicAddress,
        detectStorageAccess,
    probeIndexedDB,
    readOwnHeaders,
    inferThirdPartyCookies,
    computeSecurityScore,
    detectPermissions,
    detectMixedContent,
    detectDoNotTrack,
    computeSecurityScore
  }

})()
