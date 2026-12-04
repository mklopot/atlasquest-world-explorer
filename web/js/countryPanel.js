/**
 * Renders the extended middle-school Country Fact Sheet inside the slide-over drawer.
 * Displays all 21 required facts, interactive elevation & recognition meters,
 * clickable photo lightbox galleries, IATA airport boarding-pass cards, and Quick Quiz.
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
} from './formatters.js';
import { buildCountryQuiz } from './quiz.js';

function renderPhotoCard({ url, title, subtitle, caption, sourceUrl, emojiFallback = '🖼️' }) {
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
        <h4 class="photo-card-title">${escapeHtml(title)}</h4>
        <p class="photo-card-desc">${escapeHtml(subtitle)}</p>
      </div>
    </article>
  `;
}

export function renderCountryPanel({
  container,
  country,
  sharedMedia,
  allIndex,
  unitSystem,
  onClose,
  onOpenLightbox,
}) {
  const rec = country.recognition || { limited: false };
  const pop = country.population || {};
  const gdp = country.gdp || {};
  const elev = country.elevation || {};
  const hi = elev.highest || {};
  const lo = elev.lowest || {};
  const airports = country.airports || { list: [], hasDomesticAirport: false, note: null };

  // Compute visual elevation bar width relative to Mount Everest (8,849 m)
  const hiMeters = typeof hi.meters === 'number' ? hi.meters : null;
  const everestPct = hiMeters !== null ? Math.max(4, Math.min(100, Math.round((hiMeters / 8849) * 100))) : 25;

  // Build limited international recognition callout when applicable
  let recognitionHtml = '';
  if (rec.limited) {
    const pct = typeof rec.recognizingCount === 'number'
      ? Math.max(2, Math.min(100, Math.round((rec.recognizingCount / (rec.totalUnMembers || 193)) * 100)))
      : 10;
    recognitionHtml = `
      <section id="sec-recognition" class="fact-section">
        <div class="recognition-card">
          <div class="recognition-header">
            <div class="recognition-title">⚖️ ${escapeHtml(rec.statusLabel || 'Limited International Recognition')}</div>
            <span class="recognition-count-pill">${escapeHtml(rec.recognizingCount)} / ${escapeHtml(rec.totalUnMembers || 193)} UN States Recognize</span>
          </div>
          <div class="recognition-meter" aria-label="Recognized by ${escapeHtml(rec.recognizingCount)} out of 193 UN member states">
            <div class="recognition-meter-fill" style="width: ${pct}%"></div>
          </div>
          <div class="recognition-un-status">🏛️ UN Status: ${escapeHtml(rec.unStatus || 'Non-UN Entity')}</div>
          ${rec.summary ? `<p class="recognition-summary">${escapeHtml(rec.summary)}</p>` : ''}
          ${rec.history ? `<p class="recognition-history"><strong>Why is recognition limited?</strong> ${escapeHtml(rec.history)}</p>` : ''}
        </div>
      </section>
    `;
  }

  // Biomes & wild animals resolved from shared-media.json
  const biomes = (country.biomeIds || [])
    .map((id) => sharedMedia?.biomes?.[id])
    .filter(Boolean);
  const animals = (country.wildAnimalIds || [])
    .map((id) => sharedMedia?.animals?.[id])
    .filter(Boolean);

  // Cities photo gallery
  const capPhoto = country.capital?.photo || {};
  const lgPhoto = country.largestCity?.photo || {};
  const sameCapAndLargest = Boolean(country.largestCity?.sameAsCapital);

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
        title: sameCapAndLargest ? `Iconic View of ${country.name}` : `${country.largestCity.name} (Largest City)`,
        subtitle: sameCapAndLargest
          ? `${country.capital.name} is BOTH the capital and the largest city of ${country.name}!`
          : (lgPhoto.caption || `Largest city of ${country.name}`),
        caption: lgPhoto.caption || `${country.largestCity.name}, ${country.name}`,
        sourceUrl: lgPhoto.sourceUrl,
        emojiFallback: '🏙️',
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

  // Leaders block
  const hosName = country.headOfState?.name || 'Not listed';
  const hogName = country.headOfState?.headOfGovernment;

  container.innerHTML = `
    <!-- Hero Header with Flag -->
    <div class="drawer-hero">
      <div class="drawer-hero-top">
        <div class="hero-identity">
          <div class="hero-flag-wrap">
            ${
              country.flag?.svg
                ? `<img class="hero-flag" src="${escapeHtml(country.flag.svg)}" alt="Flag of ${escapeHtml(country.name)}" referrerpolicy="no-referrer" />`
                : `<div class="hero-flag" style="display:grid;place-items:center;font-size:2rem;">${escapeHtml(country.flag?.emoji || '🏳️')}</div>`
            }
          </div>
          <div class="hero-titles">
            <h1>${escapeHtml(country.name)}</h1>
            <p class="hero-official">${escapeHtml(country.officialName || country.name)}</p>
            <div class="hero-badges">
              <span class="hero-badge">🌎 ${escapeHtml(country.subregion || country.region)}</span>
              <span class="hero-badge badge-visited">✓ Stamped in Passport</span>
              ${rec.limited ? `<span class="hero-badge badge-limited">⚖️ ${escapeHtml(rec.recognizingCount)}/193 UN</span>` : ''}
            </div>
          </div>
        </div>
        <button id="drawer-close-btn" class="drawer-close-btn" aria-label="Close country panel">&times;</button>
      </div>
      ${
        country.flag?.description
          ? `<div class="flag-meaning-bar">🚩 <strong>Flag:</strong> ${escapeHtml(country.flag.description)}</div>`
          : ''
      }
    </div>

    <!-- Sticky Section Jump Navigation -->
    <nav class="section-nav" aria-label="Jump to country fact section">
      <button class="sec-pill" data-jump="sec-overview">📊 Overview</button>
      <button class="sec-pill" data-jump="sec-civics">🏛️ Gov &amp; Land</button>
      <button class="sec-pill" data-jump="sec-cities">✈️ Cities &amp; Flights</button>
      <button class="sec-pill" data-jump="sec-nature">🌿 Biomes &amp; Wildlife</button>
      <button class="sec-pill" data-jump="sec-culture">🎨 Culture &amp; People</button>
      <button class="sec-pill" data-jump="sec-history">📜 History</button>
      <button class="sec-pill quiz-pill" data-jump="sec-quiz">⚡ Quick Quiz</button>
    </nav>

    <div class="drawer-body">
      ${recognitionHtml}

      <!-- 1. At-a-Glance Overview (Population, GDP, Languages, Capital, Largest City, Area) -->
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

          <div class="stat-card">
            <div class="stat-label"><span>🏛️ Capital City</span></div>
            <div class="stat-value">${escapeHtml(country.capital?.name || 'None')}</div>
            <div class="stat-sub">${sameCapAndLargest ? 'Also the country\'s largest city!' : `Seat of national government`}</div>
          </div>

          <div class="stat-card">
            <div class="stat-label"><span>🏙️ Largest City</span></div>
            <div class="stat-value">${escapeHtml(country.largestCity?.name || country.capital?.name || 'N/A')}</div>
            <div class="stat-sub">Area: ${escapeHtml(formatArea(country.areaKm2, unitSystem))}</div>
          </div>

          <div class="stat-card full-span">
            <div class="stat-label"><span>🗣️ Languages Spoken</span></div>
            <div class="pill-list">
              ${(country.languages || []).map((lang) => `<span class="tag-pill">${escapeHtml(lang)}</span>`).join('')}
            </div>
          </div>
        </div>
      </section>

      <!-- 2. Head of State, System of Government + Explanation, Highest & Lowest Elevation -->
      <section id="sec-civics" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">🏛️</span> Leadership &amp; System of Government</h2>
        <div class="leaders-row">
          <div class="stat-card">
            <div class="stat-label"><span>👑 Head of State</span></div>
            <div class="stat-value" style="font-size: 1.06rem;">${escapeHtml(hosName)}</div>
            <div class="stat-sub">Official national leader (${escapeHtml(country.headOfState?.source || 'Wikidata')})</div>
          </div>
          ${
            hogName
              ? `<div class="stat-card">
                   <div class="stat-label"><span>📋 Head of Government</span></div>
                   <div class="stat-value" style="font-size: 1.06rem;">${escapeHtml(hogName)}</div>
                   <div class="stat-sub">Leads day-to-day national government</div>
                 </div>`
              : ''
          }
        </div>
        <div class="civics-card">
          <h3 class="civics-system">${escapeHtml(country.government?.system || 'Constitutional Government')}</h3>
          <p class="civics-expl">${escapeHtml(country.government?.explanation || '')}</p>
        </div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">⛰️</span> Lowest &amp; Highest Points Above Sea Level</h2>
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

      <!-- 4. Common Biomes, Wild Animals & Crops Grown -->
      <section id="sec-nature" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">🌍</span> Common Biomes</h2>
        <div class="photo-grid single-col-wide">
          ${biomes
            .map((b) =>
              renderPhotoCard({
                url: b.photoUrl,
                title: b.name,
                subtitle: b.description,
                caption: `${b.name} — ${b.description}`,
                sourceUrl: b.sourceUrl,
                emojiFallback: '🌿',
              })
            )
            .join('')}
        </div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">🦁</span> Common Wild Animals</h2>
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

      <!-- 5. Famous People, Famous Inventions, Iconic Cultural Items & Foods, Way of Life Tidbits -->
      <section id="sec-culture" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">⭐</span> Famous People</h2>
        <div class="item-cards">
          ${(country.famousPeople || [])
            .map(
              (p) => `
                <article class="item-card">
                  <div class="item-card-head">
                    <span class="item-card-title">${escapeHtml(p.name)}</span>
                    ${p.role ? `<span class="item-badge">${escapeHtml(p.role)}</span>` : ''}
                  </div>
                  <p class="item-card-note">${escapeHtml(p.note)}</p>
                </article>
              `
            )
            .join('')}
        </div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">💡</span> Famous Inventions &amp; Innovations</h2>
        <div class="item-cards">
          ${(country.famousInventions || [])
            .map(
              (inv) => `
                <article class="item-card">
                  <div class="item-card-head">
                    <span class="item-card-title">${escapeHtml(inv.name)}</span>
                    ${inv.year ? `<span class="item-badge badge-year">${escapeHtml(inv.year)}</span>` : ''}
                  </div>
                  <p class="item-card-note">${escapeHtml(inv.note)}</p>
                </article>
              `
            )
            .join('')}
        </div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">🍜</span> Iconic Cultural Items &amp; Foods</h2>
        <div class="item-cards">
          ${(country.culturalItemsAndFoods || [])
            .map(
              (item) => `
                <article class="item-card">
                  <div class="item-card-head">
                    <span class="item-card-title">${escapeHtml(item.name)}</span>
                    ${item.type ? `<span class="item-badge badge-culture">${escapeHtml(item.type)}</span>` : ''}
                  </div>
                  <p class="item-card-note">${escapeHtml(item.note)}</p>
                </article>
              `
            )
            .join('')}
        </div>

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

      <!-- 6. History of Founding & Major Wars / Historical Events -->
      <section id="sec-history" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">🏛️</span> History of Founding</h2>
        <div class="story-card">${escapeHtml(country.foundingHistory || '')}</div>

        <h2 class="section-heading" style="margin-top: 18px;"><span class="sec-emoji">📜</span> Major Wars &amp; Historical Events</h2>
        <div class="timeline">
          ${(country.majorEvents || [])
            .map(
              (ev) => `
                <article class="timeline-event">
                  <span class="timeline-year">${escapeHtml(ev.year)}</span>
                  <h4 class="timeline-title">${escapeHtml(ev.title)}</h4>
                  <p class="timeline-summary">${escapeHtml(ev.summary)}</p>
                </article>
              `
            )
            .join('')}
        </div>
      </section>

      <!-- 7. Bonus Interactive Middle-School Quick Country Quiz -->
      <section id="sec-quiz" class="fact-section">
        <h2 class="section-heading"><span class="sec-emoji">⚡</span> Quick Country Challenge</h2>
        <div id="country-quiz-root" class="quiz-card"></div>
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

  // Wire close button
  container.querySelector('#drawer-close-btn')?.addEventListener('click', onClose);

  // Wire smooth jump-pills
  container.querySelectorAll('.sec-pill[data-jump]').forEach((btn) => {
    btn.addEventListener('click', () => {
      const targetId = btn.getAttribute('data-jump');
      const el = container.querySelector(`#${targetId}`);
      if (el) el.scrollIntoView({ behavior: 'smooth', block: 'start' });
    });
  });

  // Wire photo lightbox clicks & keyboard enter
  container.querySelectorAll('.photo-frame[data-lightbox-url]').forEach((frame) => {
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

  // Mount interactive Quick Quiz
  mountQuiz(container.querySelector('#country-quiz-root'), buildCountryQuiz(country, allIndex, sharedMedia), country.name);
}

function mountQuiz(rootEl, questions, countryName) {
  if (!rootEl || !questions.length) {
    if (rootEl) rootEl.innerHTML = `<p class="quiz-question">Explore more countries to unlock trivia challenges!</p>`;
    return;
  }

  let idx = 0;
  let score = 0;

  function renderStep() {
    if (idx >= questions.length) {
      const cheer = score === questions.length ? '🏆 Perfect Explorer Score!' : score >= 2 ? '🌟 Awesome Geography Skills!' : '🧭 Good Try — Explore Again!';
      rootEl.innerHTML = `
        <p class="quiz-question">${cheer} You got ${score} out of ${questions.length} right about ${escapeHtml(countryName)}!</p>
        <button class="quiz-next-btn" id="quiz-replay-btn">Play Again ↻</button>
      `;
      rootEl.querySelector('#quiz-replay-btn')?.addEventListener('click', () => {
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
