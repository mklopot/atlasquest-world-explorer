/**
 * AtlasQuest — Main Client-Side Application Controller.
 * Zero-backend static web app optimized for S3 + CloudFront delivery.
 */

import { renderCountryPanel, stopAllAudio } from './countryPanel.js?v=1.17.1';
import { escapeHtml, formatFriendlyDate, getExplorerRank } from './formatters.js?v=1.16.0';
import { WorldMap } from './map.js?v=1.16.0';

const STORAGE_KEYS = {
  VISITED: 'atlasquest_visited_iso3_v1',
  UNITS: 'atlasquest_unit_system_v1',
  HINT_DISMISSED: 'atlasquest_hint_dismissed_v1',
  ASSISTIVE: 'atlasquest_assistive_colors_v1',
};

function getInitialAssistiveColors() {
  const params = new URLSearchParams(window.location.search);
  if (params.get('assistive') === '1') return true;
  if (params.get('assistive') === '0') return false;
  return localStorage.getItem(STORAGE_KEYS.ASSISTIVE) === '1';
}

const state = {
  manifest: null,
  dataVersion: '1.5.0',
  countryIndex: [],
  indexByIso3: new Map(),
  sharedMedia: null,
  countryCache: new Map(),
  selectedIso3: null,
  selectedCountry: null,
  unitSystem: localStorage.getItem(STORAGE_KEYS.UNITS) || 'metric',
  assistiveColors: getInitialAssistiveColors(),
  visitedIso3: new Set(JSON.parse(localStorage.getItem(STORAGE_KEYS.VISITED) || '[]')),
  activeRegion: 'ALL',
};

const dom = {
  mapSvg: document.getElementById('world-map'),
  mapTooltip: document.getElementById('map-tooltip'),
  mapLoading: document.getElementById('map-loading'),
  drawer: document.getElementById('country-drawer'),
  drawerContent: document.getElementById('drawer-content'),
  searchInput: document.getElementById('country-search'),
  searchResults: document.getElementById('search-results'),
  regionButtons: document.querySelectorAll('.region-filters .chip'),
  randomBtn: document.getElementById('random-country-btn'),
  assistiveBtn: document.getElementById('assistive-colors-btn'),
  assistiveLabel: document.getElementById('assistive-colors-label'),
  unitBtn: document.getElementById('unit-toggle-btn'),
  unitLabel: document.getElementById('unit-toggle-label'),
  passportBtn: document.getElementById('passport-btn'),
  passportCount: document.getElementById('passport-count'),
  passportModal: document.getElementById('passport-modal'),
  passportBody: document.getElementById('passport-body'),
  freshnessPill: document.getElementById('freshness-pill'),
  freshnessText: document.getElementById('freshness-text'),
  freshnessModal: document.getElementById('freshness-modal'),
  freshnessBody: document.getElementById('freshness-body'),
  lightboxModal: document.getElementById('lightbox-modal'),
  lightboxImg: document.getElementById('lightbox-img'),
  lightboxCaption: document.getElementById('lightbox-caption'),
  lightboxSource: document.getElementById('lightbox-source'),
  welcomeHint: document.getElementById('welcome-hint'),
  dismissHintBtn: document.getElementById('dismiss-hint-btn'),
  brandResetBtn: document.getElementById('brand-reset-btn'),
  zoomInBtn: document.getElementById('zoom-in-btn'),
  zoomOutBtn: document.getElementById('zoom-out-btn'),
  zoomResetBtn: document.getElementById('zoom-reset-btn'),
};

let worldMap = null;

async function fetchJson(url, options = undefined) {
  const res = await fetch(url, options);
  if (!res.ok) throw new Error(`HTTP ${res.status} loading ${url}`);
  return res.json();
}

function saveVisited() {
  try {
    localStorage.setItem(STORAGE_KEYS.VISITED, JSON.stringify([...state.visitedIso3]));
  } catch {
    // Ignore storage quota errors in private browsing
  }
}

function updatePassportBadge() {
  dom.passportCount.textContent = String(state.visitedIso3.size);
}

function updateUnitToggleUi() {
  dom.unitLabel.textContent = state.unitSystem === 'imperial' ? 'ft / sq mi' : 'm / km²';
}

function applyAssistiveColors() {
  const on = Boolean(state.assistiveColors);
  document.body.classList.toggle('assistive-colors', on);
  if (dom.assistiveBtn) {
    dom.assistiveBtn.classList.toggle('active', on);
    dom.assistiveBtn.setAttribute('aria-pressed', String(on));
    dom.assistiveBtn.title = on
      ? 'High-Contrast Colorblind Mode is ON (Okabe–Ito palette) — click to switch back to Classic Atlas colors'
      : 'Switch to colorblind-friendly high-contrast map colors (Okabe–Ito palette)';
  }
  if (dom.assistiveLabel) {
    dom.assistiveLabel.textContent = on ? 'Contrast: On' : 'Contrast';
  }
  if (worldMap) {
    worldMap.setAssistiveColors(on);
  }
}

function updateFreshnessPill() {
  if (!state.manifest) return;
  const dateStr = formatFriendlyDate(state.manifest.lastRefreshedAt);
  dom.freshnessText.textContent = `Updated ${dateStr} • Auto-Refreshes Weekly`;
}

async function selectCountry(iso3, { updateHash = true, fly = true } = {}) {
  const code = String(iso3 || '').toUpperCase();
  if (!state.indexByIso3.has(code)) return;

  state.selectedIso3 = code;
  state.visitedIso3.add(code);
  saveVisited();
  updatePassportBadge();

  if (worldMap) {
    worldMap.setVisitedSet(state.visitedIso3);
    worldMap.setSelectedCountry(code, { fly, drawerOpen: true });
  }

  dom.drawer.classList.add('open');
  dom.drawer.setAttribute('aria-hidden', 'false');
  document.body.classList.add('drawer-open');
  dom.welcomeHint.hidden = true;

  if (updateHash && window.location.hash !== `#country=${code}`) {
    history.replaceState(null, '', `#country=${code}`);
  }

  // Show loading placeholder briefly if not yet cached in browser memory
  if (!state.countryCache.has(code)) {
    const entry = state.indexByIso3.get(code);
    dom.drawerContent.innerHTML = `
      <div class="drawer-hero">
        <div class="drawer-hero-top">
          <div class="hero-identity">
            <div class="hero-titles">
              <h1>${escapeHtml(entry.name)}</h1>
              <p class="hero-official">Loading extended country facts&hellip;</p>
            </div>
          </div>
          <button id="drawer-close-loading" class="drawer-close-btn" aria-label="Close">&times;</button>
        </div>
      </div>
      <div style="padding: 40px; display: grid; place-items: center;">
        <div class="spinner"></div>
      </div>
    `;
    dom.drawerContent.querySelector('#drawer-close-loading')?.addEventListener('click', closeDrawer);
  }

  try {
    let country = state.countryCache.get(code);
    if (!country) {
      country = await fetchJson(`data/countries/${encodeURIComponent(code)}.json?v=${encodeURIComponent(state.dataVersion)}`);
      state.countryCache.set(code, country);
    }
    // Guard against rapid clicks
    if (state.selectedIso3 !== code) return;

    state.selectedCountry = country;
    renderCurrentCountryPanel(true);
  } catch (err) {
    dom.drawerContent.innerHTML = `
      <div class="drawer-body">
        <div class="stat-card">
          <h3>Could not load facts for ${escapeHtml(code)}</h3>
          <p class="stat-sub">${escapeHtml(err.message)}</p>
        </div>
      </div>
    `;
  }
}

function renderCurrentCountryPanel(resetScroll = false) {
  if (!state.selectedCountry) return;
  const prevScroll = dom.drawerContent.scrollTop;
  renderCountryPanel({
    container: dom.drawerContent,
    country: state.selectedCountry,
    sharedMedia: state.sharedMedia,
    allIndex: state.countryIndex,
    unitSystem: state.unitSystem,
    onClose: closeDrawer,
    onOpenLightbox: openLightbox,
    onSelectCountry: (iso3) => selectCountry(iso3, { updateHash: true, fly: true }),
  });
  dom.drawerContent.scrollTop = resetScroll ? 0 : prevScroll;
}

function closeDrawer() {
  stopAllAudio();
  state.selectedIso3 = null;
  state.selectedCountry = null;
  dom.drawer.classList.remove('open');
  dom.drawer.setAttribute('aria-hidden', 'true');
  document.body.classList.remove('drawer-open');
  if (worldMap) {
    worldMap.setSelectedCountry(null, { fly: false });
  }
  if (window.location.hash.startsWith('#country=')) {
    history.replaceState(null, '', window.location.pathname + window.location.search);
  }
}

function openLightbox({ url, caption, sourceUrl }) {
  dom.lightboxImg.src = url;
  dom.lightboxImg.alt = caption || 'Country photograph';
  dom.lightboxCaption.textContent = caption || '';
  if (sourceUrl && sourceUrl !== '#') {
    dom.lightboxSource.href = sourceUrl;
    dom.lightboxSource.hidden = false;
  } else {
    dom.lightboxSource.hidden = true;
  }
  dom.lightboxModal.hidden = false;
}

function openPassportModal() {
  const total = state.countryIndex.length || 252;
  const visitedList = [...state.visitedIso3]
    .map((iso) => state.indexByIso3.get(iso))
    .filter(Boolean)
    .sort((a, b) => a.name.localeCompare(b.name));
  const rank = getExplorerRank(visitedList.length);
  const pct = Math.min(100, Math.round((visitedList.length / total) * 100));

  dom.passportBody.innerHTML = `
    <div class="passport-rank-box">
      <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;">
        <strong style="font-family:var(--font-display);font-size:1.15rem;">${rank.icon} Rank: ${escapeHtml(rank.title)}</strong>
        <span style="font-family:var(--font-mono);font-weight:700;color:#047857;">${visitedList.length} / ${total} (${pct}%)</span>
      </div>
      <div class="passport-bar"><div class="passport-bar-fill" style="width:${pct}%"></div></div>
      <div style="font-size:0.82rem;color:#334155;">
        ${visitedList.length < rank.nextAt ? `Explore ${rank.nextAt - visitedList.length} more countries to level up your rank!` : 'You have explored the world like a true cartographer!'}
      </div>
    </div>
    ${
      visitedList.length === 0
        ? `<p style="color:var(--ink-muted);">Click any country on the map to earn your first passport stamp!</p>`
        : `
          <div style="font-weight:800;font-size:0.85rem;color:var(--ink-muted);margin-bottom:4px;">YOUR COLLECTED STAMPS (CLICK TO REVISIT):</div>
          <div class="passport-stamps">
            ${visitedList
              .map(
                (c) => `
                  <button class="stamp-btn" data-stamp-iso="${escapeHtml(c.iso3)}">
                    ${c.flagSvg ? `<img src="${escapeHtml(c.flagSvg)}" alt="" referrerpolicy="no-referrer" />` : ''}
                    <span>${escapeHtml(c.name)}</span>
                  </button>
                `
              )
              .join('')}
          </div>
          <div style="margin-top:18px;text-align:right;">
            <button id="clear-passport-btn" style="background:none;border:1px solid #cbd5e1;padding:6px 11px;border-radius:8px;font-size:0.78rem;font-weight:700;color:#64748b;cursor:pointer;">Reset Passport</button>
          </div>
        `
    }
  `;

  dom.passportBody.querySelectorAll('.stamp-btn[data-stamp-iso]').forEach((btn) => {
    btn.addEventListener('click', () => {
      dom.passportModal.hidden = true;
      selectCountry(btn.getAttribute('data-stamp-iso'));
    });
  });

  dom.passportBody.querySelector('#clear-passport-btn')?.addEventListener('click', () => {
    state.visitedIso3.clear();
    saveVisited();
    updatePassportBadge();
    if (worldMap) worldMap.setVisitedSet(state.visitedIso3);
    openPassportModal();
  });

  dom.passportModal.hidden = false;
}

function openFreshnessModal() {
  const m = state.manifest || {};
  const sources = m.sources || {};
  dom.freshnessBody.innerHTML = `
    <p style="margin-top:0;">
      <strong>AtlasQuest</strong> keeps country leaders, populations, GDPs, international airports, and imagery fresh automatically via a low-cost serverless <strong>AWS EventBridge Scheduler + AWS Lambda</strong> pipeline that updates static JSON files on <strong>Amazon S3 + CloudFront</strong>.
    </p>
    <table class="freshness-table">
      <tr><th>Last Refreshed</th><td>${escapeHtml(formatFriendlyDate(m.lastRefreshedAt))} (${escapeHtml(m.lastRefreshedAt || 'N/A')})</td></tr>
      <tr><th>Next Scheduled Refresh</th><td>${escapeHtml(formatFriendlyDate(m.nextScheduledRefresh))}</td></tr>
      <tr><th>Refresh Schedule</th><td>${escapeHtml(m.refreshSchedule || 'Weekly')}</td></tr>
      <tr><th>Mapped Countries &amp; Regions</th><td>${escapeHtml(m.countryCount || 252)} total (${escapeHtml(m.limitedRecognitionCount || 14)} with recognition notes)</td></tr>
    </table>
    <div style="font-weight:800;font-size:0.84rem;color:var(--ink-muted);margin:14px 0 6px;">OPEN AUTHORITATIVE DATA SOURCES</div>
    <ul style="margin:0;padding-left:18px;font-size:0.85rem;color:var(--ink-muted);display:flex;flex-direction:column;gap:4px;">
      ${Object.values(sources).map((s) => `<li>${escapeHtml(s)}</li>`).join('')}
    </ul>
  `;
  dom.freshnessModal.hidden = false;
}

function setupSearch() {
  let activeIdx = -1;
  let matches = [];

  function renderMatches(query) {
    const q = query.trim().toLowerCase();
    if (!q) {
      dom.searchResults.hidden = true;
      matches = [];
      activeIdx = -1;
      return;
    }

    matches = state.countryIndex
      .map((c) => {
        const nameLow = c.name.toLowerCase();
        const capLow = (c.capital || '').toLowerCase();
        const iataHit = (c.topAirports || []).find((code) => code.toLowerCase() === q || code.toLowerCase().startsWith(q));
        let score = 99;
        if (nameLow === q || c.iso3.toLowerCase() === q) score = 0;
        else if (iataHit && q.length === 3 && iataHit.toLowerCase() === q) score = 1;
        else if (nameLow.startsWith(q)) score = 2;
        else if (capLow.startsWith(q)) score = 3;
        else if (nameLow.includes(q)) score = 4;
        else if (capLow.includes(q)) score = 5;
        else if (iataHit) score = 6;
        else if ((c.subregion || '').toLowerCase().includes(q)) score = 7;
        return { c, score, iataHit };
      })
      .filter((x) => x.score < 99)
      .sort((a, b) => a.score - b.score || a.c.name.localeCompare(b.c.name))
      .slice(0, 10);

    if (!matches.length) {
      dom.searchResults.innerHTML = `<li style="padding:10px 12px;color:#64748b;font-size:0.86rem;">No matching country, capital, or IATA airport code found.</li>`;
      dom.searchResults.hidden = false;
      activeIdx = -1;
      return;
    }

    activeIdx = 0;
    dom.searchResults.innerHTML = matches
      .map(
        ({ c, iataHit }, idx) => `
          <li class="search-item ${idx === 0 ? 'active' : ''}" data-search-iso="${escapeHtml(c.iso3)}" role="option">
            ${c.flagSvg ? `<img src="${escapeHtml(c.flagSvg)}" alt="" referrerpolicy="no-referrer" />` : ''}
            <div class="search-item-info">
              <div class="search-item-name">${escapeHtml(c.name)}</div>
              <div class="search-item-sub">${escapeHtml(c.capital || c.region)} • ${escapeHtml(c.subregion || c.region)}</div>
            </div>
            ${iataHit ? `<span class="search-item-iata">✈️ ${escapeHtml(iataHit)}</span>` : ''}
          </li>
        `
      )
      .join('');
    dom.searchResults.hidden = false;

    dom.searchResults.querySelectorAll('.search-item[data-search-iso]').forEach((li) => {
      li.addEventListener('click', () => {
        const iso = li.getAttribute('data-search-iso');
        dom.searchInput.value = '';
        dom.searchResults.hidden = true;
        selectCountry(iso);
      });
    });
  }

  dom.searchInput.addEventListener('input', (e) => renderMatches(e.target.value));

  dom.searchInput.addEventListener('keydown', (e) => {
    if (dom.searchResults.hidden || !matches.length) return;
    const items = dom.searchResults.querySelectorAll('.search-item');
    if (e.key === 'ArrowDown') {
      e.preventDefault();
      activeIdx = (activeIdx + 1) % matches.length;
      items.forEach((el, i) => el.classList.toggle('active', i === activeIdx));
    } else if (e.key === 'ArrowUp') {
      e.preventDefault();
      activeIdx = (activeIdx - 1 + matches.length) % matches.length;
      items.forEach((el, i) => el.classList.toggle('active', i === activeIdx));
    } else if (e.key === 'Enter' && activeIdx >= 0 && matches[activeIdx]) {
      e.preventDefault();
      const iso = matches[activeIdx].c.iso3;
      dom.searchInput.value = '';
      dom.searchResults.hidden = true;
      selectCountry(iso);
    } else if (e.key === 'Escape') {
      dom.searchResults.hidden = true;
    }
  });

  document.addEventListener('click', (e) => {
    if (!e.target.closest('.search-wrap')) {
      dom.searchResults.hidden = true;
    }
  });
}

function wireControls() {
  // Region & Limited Recognition filter chips
  dom.regionButtons.forEach((btn) => {
    btn.addEventListener('click', () => {
      const region = btn.getAttribute('data-region');
      state.activeRegion = region;
      dom.regionButtons.forEach((b) => b.classList.toggle('active', b === btn));
      if (worldMap) worldMap.setFilter(region);
    });
  });

  // Surprise Me! random country picker (prefers unvisited curated countries first!)
  dom.randomBtn.addEventListener('click', () => {
    const pool = state.countryIndex.filter((c) => {
      if (state.activeRegion === 'LIMITED') return c.limitedRecognition;
      if (state.activeRegion !== 'ALL') return c.region === state.activeRegion;
      return true;
    });
    const unvisitedCurated = pool.filter((c) => c.dataQuality === 'curated' && !state.visitedIso3.has(c.iso3));
    const unvisitedAny = pool.filter((c) => !state.visitedIso3.has(c.iso3));
    const choices = unvisitedCurated.length ? unvisitedCurated : unvisitedAny.length ? unvisitedAny : pool;
    if (!choices.length) return;
    const pick = choices[Math.floor(Math.random() * choices.length)];
    selectCountry(pick.iso3);
  });

  // Colorblind-safe High Contrast toggle
  dom.assistiveBtn?.addEventListener('click', () => {
    state.assistiveColors = !state.assistiveColors;
    try {
      localStorage.setItem(STORAGE_KEYS.ASSISTIVE, state.assistiveColors ? '1' : '0');
    } catch {
      // Ignore storage quota errors in private browsing
    }
    applyAssistiveColors();
  });

  // Unit system toggle (Metric <-> Imperial)
  dom.unitBtn.addEventListener('click', () => {
    state.unitSystem = state.unitSystem === 'metric' ? 'imperial' : 'metric';
    localStorage.setItem(STORAGE_KEYS.UNITS, state.unitSystem);
    updateUnitToggleUi();
    if (state.selectedCountry) {
      renderCurrentCountryPanel(false);
    }
  });

  // Passport & Freshness modals
  dom.passportBtn.addEventListener('click', openPassportModal);
  dom.freshnessPill.addEventListener('click', openFreshnessModal);

  // Zoom controls
  dom.zoomInBtn.addEventListener('click', () => worldMap?.zoomBy(1.55));
  dom.zoomOutBtn.addEventListener('click', () => worldMap?.zoomBy(0.65));
  dom.zoomResetBtn.addEventListener('click', () => worldMap?.resetZoom());
  dom.brandResetBtn.addEventListener('click', () => {
    closeDrawer();
    worldMap?.resetZoom();
  });

  // Dismiss hint
  if (localStorage.getItem(STORAGE_KEYS.HINT_DISMISSED) === '1') {
    dom.welcomeHint.hidden = true;
  }
  dom.dismissHintBtn.addEventListener('click', () => {
    dom.welcomeHint.hidden = true;
    localStorage.setItem(STORAGE_KEYS.HINT_DISMISSED, '1');
  });

  // Close modals via close buttons, backdrop click, or Escape key
  document.querySelectorAll('[data-close-modal]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const id = btn.getAttribute('data-close-modal');
      const modal = document.getElementById(id);
      if (modal) modal.hidden = true;
    });
  });

  [dom.passportModal, dom.freshnessModal, dom.lightboxModal].forEach((modal) => {
    modal.addEventListener('click', (e) => {
      if (e.target === modal) modal.hidden = true;
    });
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (!dom.lightboxModal.hidden) dom.lightboxModal.hidden = true;
      else if (!dom.passportModal.hidden) dom.passportModal.hidden = true;
      else if (!dom.freshnessModal.hidden) dom.freshnessModal.hidden = true;
      else if (state.selectedIso3) closeDrawer();
    }
  });

  // Deep-link hash navigation
  window.addEventListener('hashchange', () => {
    const m = window.location.hash.match(/^#country=([A-Za-z0-9_-]{2,5})$/);
    if (m) selectCountry(m[1].toUpperCase(), { updateHash: false });
  });
}

async function bootstrap() {
  updatePassportBadge();
  updateUnitToggleUi();
  applyAssistiveColors();
  wireControls();
  setupSearch();

  try {
    // Always revalidate tiny manifest.json first so browser caches automatically pick up new data versions
    const manifest = await fetchJson('data/manifest.json', { cache: 'no-cache' });
    state.manifest = manifest;
    state.dataVersion = `${manifest.schemaVersion || '1'}-${manifest.lastRefreshedAt || 'latest'}`;
    const vq = encodeURIComponent(state.dataVersion);

    const [topoData, countryIndex, sharedMedia] = await Promise.all([
      fetchJson('data/world-50m.topojson'),
      fetchJson(`data/countries-index.json?v=${vq}`),
      fetchJson(`data/shared-media.json?v=${vq}`),
    ]);

    state.countryIndex = countryIndex;
    state.sharedMedia = sharedMedia;
    countryIndex.forEach((c) => state.indexByIso3.set(c.iso3, c));
    updateFreshnessPill();

    worldMap = new WorldMap({
      svgEl: dom.mapSvg,
      tooltipEl: dom.mapTooltip,
      onSelectCountry: (iso3) => selectCountry(iso3),
    });
    worldMap.setVisitedSet(state.visitedIso3);
    worldMap.init(topoData, countryIndex);
    applyAssistiveColors();

    dom.mapLoading.hidden = true;

    // Support direct deep links like #country=JPN or #country=TWN
    const hashMatch = window.location.hash.match(/^#country=([A-Za-z0-9_-]{2,5})$/);
    if (hashMatch) {
      selectCountry(hashMatch[1].toUpperCase(), { updateHash: false });
    }
  } catch (err) {
    dom.mapLoading.innerHTML = `
      <div style="text-align:center;max-width:440px;padding:24px;">
        <h2 style="margin:0 0 8px;">Unable to load map data</h2>
        <p style="font-size:0.95rem;opacity:0.85;">${escapeHtml(err.message)}</p>
        <p style="font-size:0.82rem;opacity:0.7;">Tip: Serve this app via a local HTTP server (<code>py scripts/serve_local.py</code>) rather than opening <code>file://</code> directly.</p>
      </div>
    `;
  }
}

bootstrap();
