/**
 * Renders the extended middle-school Country Fact Sheet inside the slide-over drawer.
 * Features: Flag, National Anthem audio link & preview, Languages with Language Family
 * & playable audio samples, International Organizations & Alliances with explanations,
 * Elevation profile, Capital/City photos, IATA Airports, Biomes, Wild Animals, Crops,
 * Famous People, Photos of Famous Inventions & National Foods/Cultural Items,
 * Daily Life Tidbits, Founding History, Historical Events timeline, and Quick Quiz.
 */

import {
  escapeHtml,
  formatArea,
  formatElevation,
  formatFriendlyDate,
  formatGdp,
  formatPopulation,
  formatPopulationExact,
  formatUsdPerCapita,
} from './formatters.js?v=1.18.0';
import { buildCountryQuiz } from './quiz.js?v=1.18.0';
import { mountTravelPlanner } from './travelPlanner.js?v=1.22.1';

// Shared audio playback state so switching countries or playing another clip stops the previous one cleanly
let activeAudio = null;
let activePlayBtn = null;

export function stopAllAudio() {
  if (activeAudio) {
    try {
      activeAudio.pause();
      activeAudio.currentTime = 0;
    } catch {
      // Ignore audio cleanup errors
    }
    activeAudio = null;
  }
  if (activePlayBtn) {
    const defaultLabel = activePlayBtn.getAttribute('data-idle-label') || '🔊 Listen';
    activePlayBtn.textContent = defaultLabel;
    activePlayBtn.classList.remove('playing');
    activePlayBtn = null;
  }
}

function playAudioSample({ btn, audioUrl }) {
  const wasSame = activePlayBtn === btn;
  stopAllAudio();
  if (wasSame || !audioUrl) return;

  const audio = new Audio(audioUrl);
  activeAudio = audio;
  activePlayBtn = btn;
  btn.textContent = '⏳ Loading…';
  btn.classList.add('playing');

  audio.addEventListener('playing', () => {
    if (activePlayBtn === btn) btn.textContent = '⏹ Stop';
  });
  audio.addEventListener('ended', () => {
    if (activePlayBtn === btn) stopAllAudio();
  });
  audio.addEventListener('error', () => {
    if (activePlayBtn === btn) stopAllAudio();
  });

  const playPromise = audio.play();
  if (playPromise && typeof playPromise.catch === 'function') {
    playPromise.catch(() => {
      if (activePlayBtn === btn) stopAllAudio();
    });
  }
}

function renderPhotoCard({ url, title, subtitle, badge = null, badgeClass = '', location = null, caption, sourceUrl, emojiFallback = '🖼️' }) {
  const safeCaption = escapeHtml(caption || title);
  const safeSrc = escapeHtml(sourceUrl || '#');
  const frameHtml = url
    ? `<div class="photo-frame" data-lightbox-url="${escapeHtml(url)}" data-lightbox-caption="${safeCaption}" data-lightbox-source="${safeSrc}" role="button" tabindex="0" aria-label="Enlarge photo: ${escapeHtml(title)}">
         <img src="${escapeHtml(url)}" alt="${escapeHtml(title)}" loading="lazy" referrerpolicy="no-referrer"
              onerror="this.parentElement.innerHTML='<div class=\\'photo-fallback\\'><span>${emojiFallback}</span><span>${escapeHtml(title)}</span></div>'" />
         <span class="photo-zoom-badge">🔍 Zoom</span>
       </div>`
    : `<div class="photo-frame"><div class="photo-fallback"><span>${emojiFallback}</span><span>${escapeHtml(title)}</span></div></div>`;

  return `
    <article class="photo-card">
      ${frameHtml}
      <div class="photo-card-body">
        <div class="photo-card-head">
          <h4 class="photo-card-title">${escapeHtml(title)}</h4>
          ${badge ? `<span class="item-badge ${escapeHtml(badgeClass)}">${escapeHtml(badge)}</span>` : ''}
        </div>
        ${location ? `<div class="biome-location-tag">📍 ${escapeHtml(location)}</div>` : ''}
        <p class="photo-card-desc">${escapeHtml(subtitle)}</p>
      </div>
    </article>
  `;
}

function parseEventYearNum(yearStr) {
  const s = String(yearStr || '').trim();
  if (!s) return 9999;
  const mMillion = s.match(/(\d+(?:\.\d+)?)\s*million\s*bce/i);
  if (mMillion) return -Math.round(parseFloat(mMillion[1]) * 1000000);
  const mBce = s.match(/(\d{1,5})\s*(?:bce|bc)\b/i);
  if (mBce) return -parseInt(mBce[1], 10);
  const mYr = s.match(/(\d{1,4})/);
  if (mYr) return parseInt(mYr[1], 10);
  if (/ancient|prehistoric/i.test(s)) return -5000;
  return 9999;
}

export function renderCountryPanel({
  container,
  country,
  sharedMedia,
  allIndex,
  unitSystem,
  onClose,
  onOpenLightbox,
  onSelectCountry,
}) {
  stopAllAudio();

  const rec = country.recognition || { limited: false };
  const pop = country.population || {};
  const gdp = country.gdp || {};
  const elev = country.elevation || {};
  const hi = elev.highest || {};
  const lo = elev.lowest || {};
  const airports = country.airports || { list: [], hasDomesticAirport: false, note: null };
  const anthem = country.nationalAnthem || null;

  // Visual elevation bar width relative to Mount Everest (8,849 m)
  const hiMeters = typeof hi.meters === 'number' ? hi.meters : null;
  const everestPct = hiMeters !== null ? Math.max(4, Math.min(100, Math.round((hiMeters / 8849) * 100))) : 25;

  // Limited International Recognition / Disputed Territory callout card
  let recognitionHtml = '';
  if (rec.limited) {
    const isDisputed = rec.category === 'disputed_territory';
    const hasCount = typeof rec.recognizingCount === 'number';
    const pct = hasCount
      ? Math.max(2, Math.min(100, Math.round((rec.recognizingCount / (rec.totalUnMembers || 193)) * 100)))
      : 0;
    const disputeLinksHtml = Array.isArray(rec.disputedBetween) && rec.disputedBetween.length > 0
      ? `<div class="dispute-links">
           ${rec.disputedBetween
             .map(
               (p) => `
                 <button type="button" class="dispute-jump-btn" data-jump-iso3="${escapeHtml(p.iso3)}">
                   Compare: <strong>${escapeHtml(p.name)}</strong> (${escapeHtml(p.role)}) →
                 </button>
               `
             )
             .join('')}
         </div>`
      : '';

    recognitionHtml = `
      <section id="sec-recognition" class="fact-section">
        <div class="recognition-card">
          <div class="recognition-header">
            <div class="recognition-title">⚖️ ${escapeHtml(rec.statusLabel || 'Limited International Recognition')}</div>
            ${
              hasCount
                ? `<span class="recognition-count-pill">${escapeHtml(rec.recognizingCount)} / ${escapeHtml(rec.totalUnMembers || 193)} UN States Recognize</span>`
                : `<span class="recognition-count-pill">Disputed Sovereignty</span>`
            }
          </div>
          ${
            hasCount
              ? `<div class="recognition-meter" aria-label="Recognized by ${escapeHtml(rec.recognizingCount)} out of 193 UN member states">
                   <div class="recognition-meter-fill" style="width: ${pct}%"></div>
                 </div>`
              : ''
          }
          <div class="recognition-un-status">🏛️ UN Status: ${escapeHtml(rec.unStatus || 'Non-UN Entity')}</div>
          ${rec.summary ? `<p class="recognition-summary">${escapeHtml(rec.summary)}</p>` : ''}
          ${rec.history ? `<p class="recognition-history"><strong>${isDisputed ? 'Why is this territory disputed?' : 'Why is recognition limited?'}</strong> ${escapeHtml(rec.history)}</p>` : ''}
          ${disputeLinksHtml}
        </div>
      </section>
    `;
  }

  // Resolve ALL spoken languages (official, regional, widely spoken %, and indigenous/heritage)
  // with exact Language Family and playable audio samples from shared-media.json
  const spokenList = Array.isArray(country.languagesSpoken) && country.languagesSpoken.length > 0
    ? country.languagesSpoken
    : (country.languages || []).map((name) => ({ name, status: 'Official', percent: null }));

  const INITIAL_LANG_LIMIT = 6;
  let hasAnyLangAudio = false;
  const languagesHtml = spokenList
    .map((entry, idx) => {
      const langName = entry.name;
      const meta = sharedMedia?.languages?.[langName] || {
        name: langName,
        family: 'Regional Language Family',
        bcp47: null,
        isSign: false,
        greeting: null,
        meaning: null,
        audioUrl: null,
        audioPageUrl: null,
        wikiUrl: null,
      };
      const statusText = entry.percent !== null && entry.percent !== undefined
        ? `${entry.status} · ${entry.percent >= 1 ? Math.round(entry.percent * 10) / 10 : entry.percent}%`
        : entry.status;
      const statusCls = entry.status === 'Official'
        ? 'lang-status-official'
        : entry.status && (entry.status.includes('Indigenous') || entry.status.includes('Heritage'))
          ? 'lang-status-heritage'
          : 'lang-status-spoken';

      if (meta.audioUrl && !meta.isSign) hasAnyLangAudio = true;

      // Only show the Listen button when a verified native spoken passage recording exists
      const audioControls = meta.isSign
        ? `<a class="lang-sign-badge" href="${escapeHtml(meta.wikiUrl || '#')}" target="_blank" rel="noopener noreferrer">🤟 Sign Language</a>`
        : meta.audioUrl
          ? `<div class="lang-audio-actions">
               <button
                 type="button"
                 class="audio-play-btn"
                 data-audio-url="${escapeHtml(meta.audioUrl)}"
                 data-idle-label="🔊 Listen"
                 title="Play native speaker audio recording"
               >🔊 Listen</button>
               ${
                 meta.audioPageUrl
                   ? `<a class="audio-ext-link" href="${escapeHtml(meta.audioPageUrl)}" target="_blank" rel="noopener noreferrer" title="Open native recording on Wikimedia Commons">↗</a>`
                   : ''
               }
             </div>`
          : '';

      const extraClass = idx >= INITIAL_LANG_LIMIT ? ' lang-row-extra' : '';
      return `
        <div class="lang-row${extraClass}"${idx >= INITIAL_LANG_LIMIT ? ' hidden' : ''}>
          <div class="lang-info">
            <div class="lang-name-line">
              <span class="lang-name">${escapeHtml(langName)}</span>
              ${statusText ? `<span class="lang-status-tag ${statusCls}">${escapeHtml(statusText)}</span>` : ''}
              <span class="lang-family-badge">${escapeHtml(meta.family)}</span>
            </div>
            ${
              meta.greeting
                ? `<div class="lang-greeting">“${escapeHtml(meta.greeting)}”${meta.meaning && !meta.isSign ? ` <span>— ${escapeHtml(meta.meaning)}</span>` : ''}</div>`
                : ''
            }
          </div>
          ${audioControls}
        </div>
      `;
    })
    .join('');

  const extraLangsCount = Math.max(0, spokenList.length - INITIAL_LANG_LIMIT);
  const expandLangsBtnHtml = extraLangsCount > 0
    ? `<button type="button" id="toggle-extra-langs" class="lang-more-btn">+ Show ${extraLangsCount} more spoken languages (${spokenList.length} total)</button>`
    : '';

  // Internet Top-Level Domain (ccTLD) card — ONLY rendered when an official delegated TLD exists
  const tlds = Array.isArray(country.tld) ? country.tld.filter(Boolean) : [];
  const TLD_FUN_NOTES = {
    '.tv': 'Originally assigned to Tuvalu, .tv became famous worldwide for television and live-streaming websites!',
    '.ai': 'Assigned to Anguilla, .ai is now one of the most sought-after web addresses for Artificial Intelligence startups!',
    '.io': 'Assigned to the British Indian Ocean Territory, .io is wildly popular with tech startups and browser games!',
    '.ch': 'Stands for Confoederatio Helvetica—Switzerland’s official Latin name so none of its four national languages is favored.',
    '.de': 'Comes from Deutschland, the German name for Germany.',
    '.es': 'Comes from España, the Spanish name for Spain.',
    '.aq': 'Reserved strictly for research stations, scientists, and organizations working in Antarctica.',
    '.co': 'Assigned to Colombia and also widely used worldwide as a short domain for companies.',
    '.gg': 'Assigned to Guernsey and famously popular among esports teams ("good game!").',
    '.me': 'Assigned to Montenegro and used globally for personal websites and portfolios.',
    '.fm': 'Assigned to Micronesia and widely used by FM radio stations and podcasts worldwide.',
  };
  const primaryTld = tlds[0] || '';
  const tldNote = TLD_FUN_NOTES[primaryTld]
    || `Official country web address ending for websites registered in ${country.name} (example: visit.${primaryTld.replace(/^\./, '')}).`;
  const tldCardHtml = tlds.length > 0
    ? `
        <div class="stat-card full-span tld-card">
          <div class="stat-label"><span>🌐 Internet Top-Level Domain</span><span>Web Ending (ccTLD)</span></div>
          <div class="tld-row">
            <div class="tld-pills">
              ${tlds.map((d) => `<span class="tld-pill">${escapeHtml(d)}</span>`).join('')}
            </div>
            <div class="tld-note">${escapeHtml(tldNote)}</div>
          </div>
        </div>
      `
    : '';

  // National Anthem audio card
  let anthemHtml = '';
  if (anthem && anthem.name) {
    const audioLinkUrl = anthem.pageUrl || anthem.audioUrl || anthem.wikiUrl;
    anthemHtml = `
      <div class="stat-card full-span anthem-card">
        <div class="stat-label"><span>🎵 National Anthem</span></div>
        <div class="anthem-row">
          <div class="anthem-info">
            <div class="anthem-title">${escapeHtml(anthem.name)}</div>
            <div class="anthem-links">
              ${
                audioLinkUrl
                  ? `<a class="anthem-audio-link" href="${escapeHtml(audioLinkUrl)}" target="_blank" rel="noopener noreferrer">🎧 Open National Anthem Audio ↗</a>`
                  : ''
              }
              ${
                anthem.wikiUrl && anthem.wikiUrl !== audioLinkUrl
                  ? `<a class="anthem-wiki-link" href="${escapeHtml(anthem.wikiUrl)}" target="_blank" rel="noopener noreferrer">About anthem →</a>`
                  : ''
              }
            </div>
          </div>
          ${
            anthem.audioUrl
              ? `<button
                   type="button"
                   class="audio-play-btn anthem-play-btn"
                   data-audio-url="${escapeHtml(anthem.audioUrl)}"
                   data-idle-label="▶ Play"
                   title="Play National Anthem audio preview"
                 >▶ Play</button>`
              : ''
          }
        </div>
      </div>
    `;
  }

  // International Organizations & Alliances resolved from shared-media.json
  const orgs = (country.organizationIds || [])
    .map((id) => sharedMedia?.organizations?.[id])
    .filter(Boolean);

  const orgsSectionHtml = `
    <section id="sec-orgs" class="fact-section">
      <h2 class="section-heading"><span class="sec-emoji">🌐</span> International Organizations &amp; Alliances</h2>
      ${
        orgs.length > 0
          ? `<div class="org-cards">
               ${orgs
                 .map(
                   (org) => `
                     <article class="org-card">
                       ${
                         org.logoUrl
                           ? `<div class="org-logo-wrap">
                                <img class="org-logo" src="${escapeHtml(org.logoUrl)}" alt="${escapeHtml(org.fullName)} flag or logo" loading="lazy" referrerpolicy="no-referrer" />
                              </div>`
                           : `<div class="org-logo-wrap org-logo-monogram" aria-hidden="true">${escapeHtml(org.shortName)}</div>`
                       }
                       <div class="org-card-body">
                         <div class="org-card-head">
                           <span class="org-acronym">${escapeHtml(org.shortName)}</span>
                           <span class="org-fullname">${escapeHtml(org.fullName)}</span>
                           <span class="org-cat-badge">${escapeHtml(org.category)}</span>
                         </div>
                         <p class="org-expl">${escapeHtml(org.explanation)}</p>
                       </div>
                     </article>
                   `
                 )
                 .join('')}
             </div>`
          : `<div class="stat-card">
               <p class="stat-sub" style="margin:0;">${escapeHtml(country.name)} is not a full member of the major sovereign international alliances listed (many non-sovereign territories or partially recognized states participate through partner countries or specialized regional forums).</p>
             </div>`
      }
    </section>
  `;

  // Local Currency, Live Exchange Rate & Middle-School-Friendly Everyday Buying Power
  const curObj = country.currency || {};
  const curCode = curObj.code || '';
  const curMeta = (curCode && sharedMedia?.currencies?.[curCode]) || {};
  const curName = curObj.name || curMeta.name || (country.currencies || [])[0] || 'Local Currency';
  const curSym = curObj.symbol || curMeta.symbol || '';
  const curRate = typeof curObj.usdRate === 'number' ? curObj.usdRate : (typeof curMeta.usdRate === 'number' ? curMeta.usdRate : null);
  const curPhotoUrl = curMeta.photoUrl || null;
  const curSourceUrl = curMeta.sourceUrl || null;
  const priceRatio = typeof curObj.priceLevelRatio === 'number' ? curObj.priceLevelRatio : null;

  function fmtFx(val) {
    if (val === null || val === undefined || Number.isNaN(val)) return 'N/A';
    if (val >= 100) return Math.round(val).toLocaleString('en-US');
    if (val >= 10) return val.toFixed(2);
    if (val >= 0.1) return val.toFixed(3);
    return val.toFixed(4);
  }

  // Round local shop prices cleanly the way real price tags look in each currency
  function fmtShopPrice(localVal, code, sym) {
    let numStr;
    if (localVal >= 10000) {
      numStr = (Math.round(localVal / 1000) * 1000).toLocaleString('en-US');
    } else if (localVal >= 1000) {
      numStr = (Math.round(localVal / 100) * 100).toLocaleString('en-US');
    } else if (localVal >= 100) {
      numStr = (Math.round(localVal / 10) * 10).toLocaleString('en-US');
    } else if (localVal >= 15) {
      numStr = String(Math.round(localVal));
    } else if (localVal >= 1) {
      numStr = (Math.round(localVal * 10) / 10).toFixed(2);
    } else {
      numStr = (Math.round(localVal * 20) / 20).toFixed(2);
    }
    const shortSym = sym && sym.length <= 3 ? sym : '';
    return shortSym ? `${shortSym}${numStr}` : `${numStr} ${code}`;
  }

  function describeUsdBasket(usdAmt, ratio) {
    const breadUsd = 3.5 * ratio;
    const busUsd = 2.75 * ratio;
    const lunchUsd = 14.0 * ratio;
    const movieUsd = 15.0 * ratio;
    if (usdAmt <= 0) return 'Enter an amount above to see what it can buy!';
    const lunches = Math.floor(usdAmt / lunchUsd);
    const movies = Math.floor(usdAmt / movieUsd);
    const breads = Math.max(1, Math.round(usdAmt / breadUsd));
    const rides = Math.max(1, Math.round(usdAmt / busUsd));
    if (lunches >= 2 && movies >= 2) {
      return `Enough for about ${lunches} casual lunches or ${movies} movie tickets!`;
    }
    if (lunches >= 1) {
      return `Enough for about ${lunches} casual ${lunches === 1 ? 'lunch' : 'lunches'} or ${breads} loaves of bread!`;
    }
    if (usdAmt >= busUsd) {
      return `Enough for about ${rides} city bus ${rides === 1 ? 'ride' : 'rides'} or ${breads} ${breads === 1 ? 'loaf' : 'loaves'} of bread!`;
    }
    return `Almost enough for a local bus ride (about $${busUsd.toFixed(2)} USD)!`;
  }

  let buyingPowerHtml = '';
  if (priceRatio !== null && curRate !== null) {
    const everydayItems = [
      { emoji: '🥖', label: 'Loaf of Bread', usd: 3.5 * priceRatio },
      { emoji: '🚌', label: 'City Bus Ride', usd: 2.75 * priceRatio },
      { emoji: '🍽️', label: 'Casual Lunch', usd: 14.0 * priceRatio },
      { emoji: '🎬', label: 'Movie Ticket', usd: 15.0 * priceRatio },
    ];
    const itemsGridHtml = everydayItems
      .map((item) => {
        const localPrice = fmtShopPrice(item.usd * curRate, curCode, curSym);
        const usdNote = curCode !== 'USD' ? `<span class="bp-item-usd">≈ $${item.usd < 10 ? item.usd.toFixed(2) : Math.round(item.usd)} USD</span>` : '';
        return `
          <div class="bp-item-card">
            <span class="bp-item-emoji" aria-hidden="true">${item.emoji}</span>
            <div class="bp-item-info">
              <div class="bp-item-label">${escapeHtml(item.label)}</div>
              <div class="bp-item-price">~${escapeHtml(localPrice)} ${usdNote}</div>
            </div>
          </div>
        `;
      })
      .join('');

    buyingPowerHtml = `
      <div class="currency-bp-box">
        <div class="currency-bp-head">
          <span>🛒 What Everyday Things Cost in ${escapeHtml(country.name)}</span>
        </div>
        <div class="bp-items-grid">
          ${itemsGridHtml}
        </div>
        <div class="currency-ppp-note">Approximate everyday prices estimated from World Bank cost-of-living data &amp; live exchange rates.</div>
      </div>
    `;
  }

  const invRate = curRate && curRate > 0 ? 1 / curRate : null;
  const currencySectionHtml = `
    <section id="sec-currency" class="fact-section">
      <h2 class="section-heading"><span class="sec-emoji">💵</span> Local Currency &amp; Buying Power</h2>
      <div class="currency-card">
        <div class="currency-top">
          ${
            curPhotoUrl
              ? `<div class="currency-photo-frame" data-lightbox-url="${escapeHtml(curPhotoUrl)}" data-lightbox-caption="${escapeHtml(`${curName} (${curCode}) — Local banknotes & coins`)}" data-lightbox-source="${escapeHtml(curSourceUrl || '')}" role="button" tabindex="0" aria-label="Enlarge ${escapeHtml(curName)} picture">
                   <img src="${escapeHtml(curPhotoUrl)}" alt="${escapeHtml(curName)} banknotes and coins" loading="lazy" referrerpolicy="no-referrer" />
                   <span class="photo-zoom-hint">🔍</span>
                 </div>`
              : `<div class="currency-photo-frame currency-photo-fallback" aria-hidden="true"><span>${escapeHtml(curSym || '💵')}</span></div>`
          }
          <div class="currency-meta">
            <div class="currency-name-row">
              <span class="currency-name">${escapeHtml(curName)}</span>
              ${curCode ? `<span class="currency-code-badge">${escapeHtml(curCode)}${curSym ? ` · ${escapeHtml(curSym)}` : ''}</span>` : ''}
            </div>
            ${
              curRate !== null
                ? `<div class="currency-rate-box">
                     <div class="currency-rate-main"><strong>1 USD</strong> = <strong>${escapeHtml(fmtFx(curRate))} ${escapeHtml(curCode)}</strong></div>
                     ${curCode !== 'USD' && invRate ? `<div class="currency-rate-sub">1 ${escapeHtml(curCode)} ≈ $${escapeHtml(fmtFx(invRate))} USD</div>` : '<div class="currency-rate-sub">Reference currency for global exchange rates</div>'}
                   </div>`
                : `<div class="currency-rate-box"><div class="currency-rate-sub">Not freely traded on international currency exchanges</div></div>`
            }
            ${
              curRate !== null
                ? `<div class="currency-converter">
                     <label for="fx-usd-input" class="fx-label">Try converting:</label>
                     <div class="fx-input-wrap">
                       <span>$</span>
                       <input id="fx-usd-input" type="number" min="1" max="100000" step="1" value="10" inputmode="decimal" aria-label="US Dollars to convert" />
                       <span>USD =</span>
                       <strong id="fx-local-out">${escapeHtml(fmtFx(10 * curRate))} ${escapeHtml(curCode)}</strong>
                     </div>
                     ${priceRatio ? `<div class="fx-power-out" id="fx-power-out">${escapeHtml(describeUsdBasket(10, priceRatio))}</div>` : ''}
                   </div>`
                : ''
            }
          </div>
        </div>
        ${buyingPowerHtml}
      </div>
    </section>
  `;

  // Biomes & wild animals resolved from shared-media.json
  const biomes = (country.biomeIds || [])
    .map((id) => sharedMedia?.biomes?.[id])
    .filter(Boolean);
  const animals = (country.wildAnimalIds || [])
    .map((id) => sharedMedia?.animals?.[id])
    .filter(Boolean);

  // Optional Automotive Industry section (ONLY rendered when this country produces/assembles cars)
  const auto = country.automotive || null;
  let automotiveSectionHtml = '';
  if (auto && Array.isArray(auto.cars) && auto.cars.length > 0) {
    const brandsHtml = (auto.brands || [])
      .map((b) => `<span class="auto-brand-pill">🏭 ${escapeHtml(b)}</span>`)
      .join('');
    const carsGridHtml = auto.cars
      .map((car) =>
        renderPhotoCard({
          url: car.photoUrl,
          title: car.name,
          subtitle: car.note,
          badge: car.type || car.maker || null,
          badgeClass: 'badge-auto',
          caption: `${car.name}${car.maker ? ` (${car.maker})` : ''} — ${car.note}`,
          sourceUrl: car.sourceUrl,
          emojiFallback: '🚗',
        })
      )
      .join('');

    automotiveSectionHtml = `
      <div id="sec-auto" style="margin-top: 18px;">
        <h2 class="section-heading"><span class="sec-emoji">🚗</span> Automotive Industry &amp; Cars Produced</h2>
        <div class="auto-card">
          <p class="auto-summary">${escapeHtml(auto.summary || '')}</p>
          ${
            brandsHtml
              ? `<div class="auto-brands-row">
                   <span class="auto-brands-label">Major Automakers:</span>
                   ${brandsHtml}
                 </div>`
              : ''
          }
          <div class="photo-grid auto-cars-grid">
            ${carsGridHtml}
          </div>
        </div>
      </div>
    `;
  }

  // Optional Popular Children's TV Programs card (ONLY rendered for countries with curated kids' TV shows)
  const tvShows = Array.isArray(country.childrensTv) ? country.childrensTv : [];
  const childrensTvHtml = tvShows.length > 0
    ? `
        <h2 id="sec-tv" class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">📺</span> Popular Children&rsquo;s TV Programs</h2>
        <div class="tv-card-wrap">
          <div class="photo-grid">
            ${tvShows
              .map((show) =>
                renderPhotoCard({
                  url: show.photoUrl,
                  title: show.name,
                  subtitle: show.note,
                  badge: show.years || 'Kids TV',
                  badgeClass: 'badge-tv',
                  caption: `${show.name}${show.years ? ` (${show.years})` : ''} — ${show.note}`,
                  sourceUrl: show.sourceUrl,
                  emojiFallback: '📺',
                })
              )
              .join('')}
          </div>
        </div>
      `
    : '';

  // Cities & Iconic View photo gallery
  const capPhoto = country.capital?.photo || {};
  const lgPhoto = country.largestCity?.photo || {};
  const sameCapAndLargest = Boolean(country.largestCity?.sameAsCapital);

  const iconicTitle = lgPhoto.title
    ? `Iconic View: ${lgPhoto.title}`
    : `Iconic View of ${country.name}`;
  const iconicSubtitle = lgPhoto.description
    || lgPhoto.caption
    || `Signature landmark and scenic view of ${country.name}.`;

  const citiesGalleryHtml = `
    <div class="photo-grid">
      ${renderPhotoCard({
        url: capPhoto.url,
        title: sameCapAndLargest ? `${country.capital.name} (Capital & Largest City)` : `${country.capital.name} (Capital)`,
        subtitle: capPhoto.caption || `Capital city of ${country.name}`,
        caption: capPhoto.caption || `${country.capital.name}, ${country.name}`,
        sourceUrl: capPhoto.sourceUrl,
        emojiFallback: '🏛️',
      })}
      ${renderPhotoCard({
        url: lgPhoto.url,
        title: sameCapAndLargest ? iconicTitle : `${country.largestCity.name} (Largest City)`,
        subtitle: sameCapAndLargest
          ? iconicSubtitle
          : (lgPhoto.description || lgPhoto.caption || `Largest city of ${country.name}`),
        caption: sameCapAndLargest
          ? (lgPhoto.title && lgPhoto.description ? `${lgPhoto.title} — ${lgPhoto.description}` : iconicSubtitle)
          : (lgPhoto.caption || `${country.largestCity.name}, ${country.name}`),
        sourceUrl: lgPhoto.sourceUrl,
        emojiFallback: sameCapAndLargest ? '🏞️' : '🏙️',
      })}
    </div>
  `;

  // Major international airports with IATA codes
  const airportsListHtml = (airports.list || []).length > 0
    ? `<div class="airports-grid">
         ${airports.list
           .map(
             (ap) => `
               <div class="airport-card">
                 <span class="airport-iata" title="IATA Airport Code">${escapeHtml(ap.iata)}</span>
                 <div class="airport-info">
                   <div class="airport-name">${escapeHtml(ap.name)}</div>
                   ${ap.city ? `<div class="airport-city">📍 ${escapeHtml(ap.city)}</div>` : ''}
                 </div>
               </div>
             `
           )
           .join('')}
       </div>`
    : '';

  const gdpPerCapStr = formatUsdPerCapita(gdp.perCapitaUsd);
  const hosName = country.headOfState?.name || 'Not listed';
  const hosTitle = country.headOfState?.title || 'Head of State';
  const hogName = country.headOfState?.headOfGovernment;
  const hogTitle = country.headOfState?.headOfGovernmentTitle || 'Head of Government';

  container.innerHTML = `
    <!-- Hero Header with Flag (no red flag emoji!) -->
    <div class="drawer-hero">
      <div class="drawer-hero-top">
        <div class="hero-identity">
          <div class="hero-flag-wrap">
            ${
              country.flag?.svg
                ? `<img class="hero-flag" src="${escapeHtml(country.flag.svg)}" alt="Flag of ${escapeHtml(country.name)}" referrerpolicy="no-referrer" />`
                : `<div class="hero-flag" style="display:grid;place-items:center;font-size:2rem;">${escapeHtml(country.flag?.emoji || '🌐')}</div>`
            }
          </div>
          <div class="hero-titles">
            <h1>${escapeHtml(country.name)}</h1>
            <p class="hero-official">${escapeHtml(country.officialName || country.name)}</p>
            <div class="hero-badges">
              <span class="hero-badge">🌎 ${escapeHtml(country.subregion || country.region)}</span>
              ${
                country.sovereignParent
                  ? `<button type="button" class="hero-badge badge-overseas" data-jump-iso3="${escapeHtml(country.sovereignParent.iso3)}" title="View ${escapeHtml(country.sovereignParent.name)}">🇫🇷 ${escapeHtml(country.sovereignParent.label)} ↗</button>`
                  : ''
              }
              ${
                rec.limited
                  ? `<span class="hero-badge badge-limited">⚖️ ${
                      typeof rec.recognizingCount === 'number'
                        ? `${escapeHtml(rec.recognizingCount)}/193 UN`
                        : 'Disputed Territory'
                    }</span>`
                  : ''
              }
            </div>
          </div>
        </div>
        <button id="drawer-close-btn" class="drawer-close-btn" aria-label="Close country panel">&times;</button>
      </div>
      ${
        country.flag?.description
          ? `<div class="flag-meaning-bar">
               <strong>National Flag${country.flag.adopted ? ` <span class="flag-adopted-tag">(Adopted ${escapeHtml(country.flag.adopted)})</span>` : ''}:</strong>
               ${escapeHtml(country.flag.description)}
             </div>`
          : ''
      }
    </div>

    <!-- Sticky Section Jump Navigation -->
    <nav class="section-nav" aria-label="Jump to country fact section">
      <button class="sec-pill" data-jump="sec-intro">📖 Overview</button>
      <button class="sec-pill" data-jump="sec-overview">📊 Facts</button>
      <button class="sec-pill" data-jump="sec-civics">🏛️ Gov</button>
      <button class="sec-pill" data-jump="sec-currency">💵 Currency</button>
      <button class="sec-pill" data-jump="sec-orgs">🌐 Alliances</button>
      <button class="sec-pill" data-jump="sec-cities">✈️ Cities</button>
      <button class="sec-pill" data-jump="sec-nature">🌿 Wildlife</button>
      <button class="sec-pill" data-jump="sec-culture">⭐ People &amp; Culture</button>
      ${childrensTvHtml ? '<button class="sec-pill" data-jump="sec-tv">📺 Kids TV</button>' : ''}
      ${automotiveSectionHtml ? '<button class="sec-pill" data-jump="sec-auto">🚗 Cars</button>' : ''}
      <button class="sec-pill" data-jump="sec-history">📜 History</button>
      <button class="sec-pill quiz-pill" data-jump="sec-quiz">⚡ Quiz</button>
      <button class="sec-pill travel-pill" data-jump="sec-travel">🧭 Travel</button>
    </nav>

    <div class="drawer-body">
      ${recognitionHtml}

      <!-- 0. Country Overview (positioned above Quick Country Facts) -->
      ${
        country.overview
          ? `<section id="sec-intro" class="fact-section">
               <h2 class="section-heading"><span class="sec-emoji">📖</span> Overview</h2>
               <div class="story-card overview-card">${escapeHtml(country.overview)}</div>
             </section>`
          : ''
      }

      <!-- 1. At-a-Glance Quick Country Facts -->
      <section id="sec-overview" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">📊</span> Quick Country Facts</h2>
        <div class="stats-grid">
          <div class="stat-card">
            <div class="stat-label"><span>👥 Population</span>${pop.year ? `<span>${escapeHtml(pop.year)}</span>` : ''}</div>
            <div class="stat-value">${escapeHtml(formatPopulation(pop.value))}</div>
            <div class="stat-sub">${pop.value ? `Exact: ${escapeHtml(formatPopulationExact(pop.value))} (${escapeHtml(pop.source || 'World Bank')})` : escapeHtml(pop.source || '')}</div>
          </div>

          <div class="stat-card">
            <div class="stat-label"><span>💰 GDP (Economy)</span>${gdp.year ? `<span>${escapeHtml(gdp.year)}</span>` : ''}</div>
            <div class="stat-value">${escapeHtml(formatGdp(gdp.nominalUsd))}</div>
            <div class="stat-sub">${gdpPerCapStr ? `${escapeHtml(gdpPerCapStr)} • ` : ''}Total goods &amp; services produced in a year</div>
          </div>

          ${
            Array.isArray(country.topExports) && country.topExports.length > 0
              ? `<div class="stat-card full-span exports-card">
                   <div class="stat-label"><span>🚢 Largest Exports</span><span>Sold to the World</span></div>
                   <div class="pill-list exports-pills">
                     ${country.topExports.map((ex) => `<span class="export-pill">${escapeHtml(ex)}</span>`).join('')}
                   </div>
                 </div>`
              : ''
          }

          <div class="stat-card">
            <div class="stat-label"><span>🏛️ Capital City</span></div>
            <div class="stat-value">${escapeHtml(country.capital?.name || 'None')}</div>
            <div class="stat-sub">${sameCapAndLargest ? "Also the country's largest city!" : 'Seat of national government'}</div>
          </div>

          <div class="stat-card">
            <div class="stat-label"><span>🏙️ Largest City</span></div>
            <div class="stat-value">${escapeHtml(country.largestCity?.name || country.capital?.name || 'N/A')}</div>
            <div class="stat-sub">Area: ${escapeHtml(formatArea(country.areaKm2, unitSystem))}</div>
          </div>

          ${tldCardHtml}

          ${anthemHtml}

          <div class="stat-card full-span">
            <div class="stat-label"><span>🗣️ Languages Spoken &amp; Language Families</span>${hasAnyLangAudio ? '<span>Native Audio</span>' : ''}</div>
            <div class="lang-list">
              ${languagesHtml}
            </div>
            ${expandLangsBtnHtml}
          </div>
        </div>
      </section>

      <!-- 2. Head of State, System of Government + Explanation (above Currency) -->
      <section id="sec-civics" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">🏛️</span> Leadership &amp; System of Government</h2>
        <div class="leaders-row">
          <div class="stat-card">
            <div class="stat-label"><span>👑 ${hogName ? 'Head of State' : 'Head of State &amp; Government'}</span></div>
            <div class="stat-value" style="font-size: 1.06rem;">${escapeHtml(hosName)}</div>
            <div class="stat-sub leader-official-title">${escapeHtml(hosTitle)}</div>
          </div>
          ${
            hogName
              ? `<div class="stat-card">
                   <div class="stat-label"><span>📋 Head of Government</span></div>
                   <div class="stat-value" style="font-size: 1.06rem;">${escapeHtml(hogName)}</div>
                   <div class="stat-sub leader-official-title">${escapeHtml(hogTitle)}</div>
                 </div>`
              : ''
          }
        </div>
        <div class="civics-card">
          <h3 class="civics-system">${escapeHtml(country.government?.system || 'Constitutional Government')}</h3>
          <p class="civics-expl">${escapeHtml(country.government?.explanation || '')}</p>
        </div>
      </section>

      ${currencySectionHtml}

      ${orgsSectionHtml}

      <section id="sec-elevation" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">⛰️</span> Lowest &amp; Highest Points Above Sea Level</h2>
        <div class="elevation-card">
          <div class="elev-columns">
            <div class="elev-box elev-low">
              <div class="elev-tag">🌊 Lowest Point</div>
              <div class="elev-num">${escapeHtml(formatElevation(lo.meters, unitSystem))}</div>
              <div class="elev-name">${escapeHtml(lo.name || 'Sea Level')}</div>
            </div>
            <div class="elev-box elev-high">
              <div class="elev-tag">🏔️ Highest Point</div>
              <div class="elev-num">${escapeHtml(formatElevation(hi.meters, unitSystem))}</div>
              <div class="elev-name">${escapeHtml(hi.name || 'Highest Peak')}</div>
            </div>
          </div>
          <div class="elev-bar-track" aria-hidden="true">
            <div class="elev-bar-fill" style="width: ${everestPct}%"></div>
          </div>
          <div class="elev-scale-note">
            <span>Sea Level (0)</span>
            <span>${hiMeters !== null ? `${everestPct}% as tall as Mt. Everest (${formatElevation(8849, unitSystem)})` : 'Switch m / ft in top bar'}</span>
          </div>
        </div>
      </section>

      <!-- 3. Pictures of Capital & Largest City + Major International Airports (IATA codes) -->
      <section id="sec-cities" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">📸</span> Capital &amp; Largest City</h2>
        ${citiesGalleryHtml}

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">✈️</span> Major International Airports &amp; Codes</h2>
        ${airports.note ? `<div class="airport-note">🛫 ${escapeHtml(airports.note)}</div>` : ''}
        ${airportsListHtml}
      </section>

      <!-- 4. Common Biomes (using actual in-country photos whenever available!), Wild Animals & Crops Grown -->
      <section id="sec-nature" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">🌍</span> Common Biomes</h2>
        <div class="photo-grid single-col-wide">
          ${biomes
            .map((b) => {
              const localPhoto = country.biomePhotos?.[b.id];
              const photoUrl = localPhoto?.url || b.photoUrl;
              const locLabel = localPhoto?.location || null;
              const srcUrl = localPhoto?.sourceUrl || b.sourceUrl;
              return renderPhotoCard({
                url: photoUrl,
                title: b.name,
                location: locLabel,
                subtitle: b.description,
                caption: locLabel ? `${b.name} (${locLabel}) — ${b.description}` : `${b.name} — ${b.description}`,
                sourceUrl: srcUrl,
                emojiFallback: '🌿',
              });
            })
            .join('')}
        </div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">🦁</span> Wild Animals</h2>
        ${country.wildlifeNote ? `<div class="airport-note">🌿 ${escapeHtml(country.wildlifeNote)}</div>` : ''}
        <div class="photo-grid single-col-wide">
          ${animals
            .map((a) =>
              renderPhotoCard({
                url: a.photoUrl,
                title: a.name,
                subtitle: a.fact,
                caption: `${a.name} — ${a.fact}`,
                sourceUrl: a.sourceUrl,
                emojiFallback: '🐾',
              })
            )
            .join('')}
        </div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">🌾</span> Major Crops Grown</h2>
        <div class="stat-card">
          <div class="pill-list" style="margin-top: 0;">
            ${(country.crops || []).map((crop) => `<span class="tag-pill crop-pill">🌱 ${escapeHtml(crop)}</span>`).join('')}
          </div>
        </div>
      </section>

      <!-- 5. Famous People (with Portraits!), Pictures of Inventions, Pictures of National Foods & Cultural Items, Tidbits -->
      <section id="sec-culture" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">⭐</span> Famous People</h2>
        <div class="people-cards">
          ${(country.famousPeople || [])
            .map(
              (p) => `
                <article class="person-card">
                  ${
                    p.photoUrl && p.photoUrl2
                      ? `<div class="person-portrait-pair">
                           <div class="person-portrait-wrap person-portrait-half" data-lightbox-url="${escapeHtml(p.photoUrl)}" data-lightbox-caption="${escapeHtml(`${p.photoName1 || p.name}${p.role ? ` (${p.role})` : ''} — ${p.note}`)}" data-lightbox-source="${escapeHtml(p.sourceUrl || '')}" role="button" tabindex="0" aria-label="Enlarge portrait of ${escapeHtml(p.photoName1 || p.name)}">
                             <img class="person-portrait" src="${escapeHtml(p.photoUrl)}" alt="Portrait of ${escapeHtml(p.photoName1 || p.name)}" loading="lazy" referrerpolicy="no-referrer" />
                           </div>
                           <div class="person-portrait-wrap person-portrait-half" data-lightbox-url="${escapeHtml(p.photoUrl2)}" data-lightbox-caption="${escapeHtml(`${p.photoName2 || p.name}${p.role ? ` (${p.role})` : ''} — ${p.note}`)}" data-lightbox-source="${escapeHtml(p.sourceUrl2 || p.sourceUrl || '')}" role="button" tabindex="0" aria-label="Enlarge portrait of ${escapeHtml(p.photoName2 || p.name)}">
                             <img class="person-portrait" src="${escapeHtml(p.photoUrl2)}" alt="Portrait of ${escapeHtml(p.photoName2 || p.name)}" loading="lazy" referrerpolicy="no-referrer" />
                           </div>
                         </div>`
                      : p.photoUrl
                        ? `<div class="person-portrait-wrap" data-lightbox-url="${escapeHtml(p.photoUrl)}" data-lightbox-caption="${escapeHtml(`${p.name}${p.role ? ` (${p.role})` : ''} — ${p.note}`)}" data-lightbox-source="${escapeHtml(p.sourceUrl || '')}" role="button" tabindex="0" aria-label="Enlarge portrait of ${escapeHtml(p.name)}">
                             <img class="person-portrait" src="${escapeHtml(p.photoUrl)}" alt="Portrait of ${escapeHtml(p.name)}" loading="lazy" referrerpolicy="no-referrer" />
                           </div>`
                        : `<div class="person-portrait-wrap person-portrait-fallback" aria-hidden="true"><span>${escapeHtml((p.name || '?').slice(0, 1))}</span></div>`
                  }
                  <div class="person-body">
                    <div class="item-card-head">
                      <span class="item-card-title">${escapeHtml(p.name)}</span>
                      ${p.role ? `<span class="item-badge">${escapeHtml(p.role)}</span>` : ''}
                    </div>
                    <p class="item-card-note">${escapeHtml(p.note)}</p>
                  </div>
                </article>
              `
            )
            .join('')}
        </div>

        ${
          Array.isArray(country.famousInventions) && country.famousInventions.length > 0
            ? `<h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">💡</span> Famous Inventions &amp; Innovations</h2>
               <div class="photo-grid">
                 ${country.famousInventions
                   .map((inv) =>
                     renderPhotoCard({
                       url: inv.photoUrl,
                       title: inv.name,
                       subtitle: inv.note,
                       badge: inv.year || null,
                       badgeClass: 'badge-year',
                       caption: `${inv.name}${inv.year ? ` (${inv.year})` : ''} — ${inv.note}`,
                       sourceUrl: inv.sourceUrl,
                       emojiFallback: '💡',
                     })
                   )
                   .join('')}
               </div>`
            : ''
        }

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">🍜</span> Iconic Cultural Items &amp; National Foods</h2>
        <div class="photo-grid">
          ${(country.culturalItemsAndFoods || [])
            .map((item) =>
              renderPhotoCard({
                url: item.photoUrl,
                title: item.name,
                subtitle: item.note,
                badge: item.type || null,
                badgeClass: 'badge-culture',
                caption: `${item.name} — ${item.note}`,
                sourceUrl: item.sourceUrl,
                emojiFallback: '🍽️',
              })
            )
            .join('')}
        </div>

        ${childrensTvHtml}

        ${automotiveSectionHtml}

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">✨</span> Interesting Tidbits About Daily Life</h2>
        <ul class="tidbits-list">
          ${(country.wayOfLifeTidbits || [])
            .map(
              (tip) => `
                <li class="tidbit-item">
                  <span class="tidbit-bullet" aria-hidden="true">🧭</span>
                  <span>${escapeHtml(tip)}</span>
                </li>
              `
            )
            .join('')}
        </ul>
      </section>

      <!-- 6. History of Founding & Historical Events -->
      <section id="sec-history" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">🏛️</span> History of Founding</h2>
        <div class="story-card">${escapeHtml(country.foundingHistory || '')}</div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">📜</span> Historical Events</h2>
        <div class="timeline">
          ${[...(country.majorEvents || [])]
            .sort((a, b) => parseEventYearNum(a.year) - parseEventYearNum(b.year))
            .map(
              (ev) => `
                <article class="timeline-event${ev.photoUrl ? ' timeline-event-with-photo' : ''}">
                  <div class="timeline-event-text">
                    <span class="timeline-year">${escapeHtml(ev.year)}</span>
                    <h4 class="timeline-title">${escapeHtml(ev.title)}</h4>
                    <p class="timeline-summary">${escapeHtml(ev.summary)}</p>
                  </div>
                  ${
                    ev.photoUrl
                      ? `<div class="timeline-photo-wrap" data-lightbox-url="${escapeHtml(ev.photoUrl)}" data-lightbox-caption="${escapeHtml(`${ev.year} — ${ev.title}: ${ev.summary}`)}" data-lightbox-source="${escapeHtml(ev.sourceUrl || '')}" role="button" tabindex="0" aria-label="Enlarge historical photo: ${escapeHtml(ev.title)}">
                           <img class="timeline-photo" src="${escapeHtml(ev.photoUrl)}" alt="${escapeHtml(ev.title)}" loading="lazy" referrerpolicy="no-referrer" />
                         </div>`
                      : ''
                  }
                </article>
              `
            )
            .join('')}
        </div>
      </section>

      <!-- 7. Interactive Middle-School Quick Country Quiz (6 Questions!) -->
      <section id="sec-quiz" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">⚡</span> Quick Country Challenge</h2>
        <div id="country-quiz-root" class="quiz-card"></div>
      </section>

      <!-- 8. Interactive "Travel There" Multi-Modal Route Planner -->
      <section id="sec-travel" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">🧭</span> Travel There</h2>
        <div id="country-travel-root" class="travel-card"></div>
      </section>

      <!-- Footer metadata -->
      <footer class="drawer-footer">
        <span>Updated ${escapeHtml(formatFriendlyDate(country.lastRefreshedAt))}</span>
        ${
          country.wikipediaUrl
            ? `<a href="${escapeHtml(country.wikipediaUrl)}" target="_blank" rel="noopener noreferrer">Keep exploring on Wikipedia &rarr;</a>`
            : ''
        }
      </footer>
    </div>
  `;

  // Wire close button (also stops any playing audio)
  container.querySelector('#drawer-close-btn')?.addEventListener('click', () => {
    stopAllAudio();
    onClose();
  });

  // Wire cross-country jump buttons (e.g. Overseas Region of France -> France, Crimea -> Ukraine / Russia)
  container.querySelectorAll('[data-jump-iso3]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const targetIso = btn.getAttribute('data-jump-iso3');
      if (targetIso && typeof onSelectCountry === 'function') {
        onSelectCountry(targetIso);
      }
    });
  });

  // Wire sticky section jump-pills
  container.querySelectorAll('.sec-pill[data-jump]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const targetId = btn.getAttribute('data-jump');
      const el = container.querySelector(`#${targetId}`);
      if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });

  // Wire "+ Show more spoken languages" toggle
  const extraLangBtn = container.querySelector('#toggle-extra-langs');
  if (extraLangBtn) {
    let expanded = false;
    extraLangBtn.addEventListener('click', () => {
      expanded = !expanded;
      container.querySelectorAll('.lang-row-extra').forEach((row) => {
        row.hidden = !expanded;
      });
      extraLangBtn.textContent = expanded
        ? '− Show fewer languages'
        : `+ Show ${extraLangsCount} more spoken languages (${spokenList.length} total)`;
    });
  }

  // Wire interactive mini USD -> local currency & buying power converter
  const fxInput = container.querySelector('#fx-usd-input');
  const fxOut = container.querySelector('#fx-local-out');
  const fxPower = container.querySelector('#fx-power-out');
  if (fxInput && fxOut && curRate !== null) {
    fxInput.addEventListener('input', () => {
      const amt = Math.max(0, parseFloat(fxInput.value) || 0);
      fxOut.textContent = `${fmtFx(amt * curRate)} ${curCode}`;
      if (fxPower && priceRatio) {
        fxPower.textContent = describeUsdBasket(amt, priceRatio);
      }
    });
  }

  // Wire audio playback buttons (verified native language recordings & national anthem)
  container.querySelectorAll('.audio-play-btn').forEach((btn) => {
    btn.addEventListener('click', () => {
      playAudioSample({
        btn,
        audioUrl: btn.getAttribute('data-audio-url') || '',
      });
    });
  });

  // Wire photo, currency & portrait lightbox clicks + keyboard enter
  container.querySelectorAll('[data-lightbox-url]').forEach((frame) => {
    const open = () => {
      onOpenLightbox({
        url: frame.getAttribute('data-lightbox-url'),
        caption: frame.getAttribute('data-lightbox-caption'),
        sourceUrl: frame.getAttribute('data-lightbox-source'),
      });
    };
    frame.addEventListener('click', open);
    frame.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        open();
      }
    });
  });

  // Mount interactive 6-Question Quick Quiz
  mountQuiz(
    container.querySelector('#country-quiz-root'),
    () => buildCountryQuiz(country, allIndex, sharedMedia),
    country.name
  );

  // Mount interactive "Travel There" Route Planner
  mountTravelPlanner({
    rootEl: container.querySelector('#country-travel-root'),
    country,
    unitSystem,
  });
}

function mountQuiz(rootEl, buildQuestionsFn, countryName) {
  let questions = typeof buildQuestionsFn === 'function' ? buildQuestionsFn() : buildQuestionsFn;
  if (!rootEl || !questions.length) {
    if (rootEl) rootEl.innerHTML = `<p class="quiz-question">Explore more countries to unlock trivia challenges!</p>`;
    return;
  }

  let idx = 0;
  let score = 0;

  function renderStep() {
    if (idx >= questions.length) {
      const cheer = score === questions.length
        ? '🏆 Perfect Explorer Score!'
        : score >= Math.ceil(questions.length * 0.65)
          ? '🌟 Awesome Geography Skills!'
          : '🧭 Good Try — Explore Again!';
      rootEl.innerHTML = `
        <p class="quiz-question">${cheer} You got ${score} out of ${questions.length} right about ${escapeHtml(countryName)}!</p>
        <button class="quiz-next-btn" id="quiz-replay-btn">Play Again ↻</button>
      `;
      rootEl.querySelector('#quiz-replay-btn')?.addEventListener('click', () => {
        if (typeof buildQuestionsFn === 'function') questions = buildQuestionsFn();
        idx = 0;
        score = 0;
        renderStep();
      });
      return;
    }

    const q = questions[idx];
    rootEl.innerHTML = `
      <div style="font-size:0.75rem;font-weight:800;color:#6d28d9;margin-bottom:5px;">QUESTION ${idx + 1} OF ${questions.length}</div>
      <p class="quiz-question">${escapeHtml(q.prompt)}</p>
      <div class="quiz-options">
        ${q.options
          .map((opt) => `<button class="quiz-opt-btn" data-opt="${escapeHtml(opt)}">${escapeHtml(opt)}</button>`)
          .join('')}
      </div>
      <div class="quiz-feedback" id="quiz-fb" hidden></div>
      <button class="quiz-next-btn" id="quiz-next-btn" hidden>${idx + 1 < questions.length ? 'Next Question →' : 'See Score 🏆'}</button>
    `;

    const buttons = rootEl.querySelectorAll('.quiz-opt-btn');
    const fb = rootEl.querySelector('#quiz-fb');
    const nextBtn = rootEl.querySelector('#quiz-next-btn');

    buttons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const picked = btn.getAttribute('data-opt');
        const isCorrect = picked === q.answer;
        if (isCorrect) score += 1;

        buttons.forEach((b) => {
          b.disabled = true;
          if (b.getAttribute('data-opt') === q.answer) b.classList.add('correct');
          else if (b === btn && !isCorrect) b.classList.add('wrong');
        });

        fb.textContent = `${isCorrect ? '✅ Correct! ' : '❌ Not quite! '}${q.explanation}`;
        fb.hidden = false;
        nextBtn.hidden = false;
      });
    });

    nextBtn.addEventListener('click', () => {
      idx += 1;
      renderStep();
    });
  }

  renderStep();
}
