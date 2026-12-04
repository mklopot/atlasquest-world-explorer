/**
 * Interactive scrollable & zoomable vector World Map powered by D3 + TopoJSON.
 * Uses Natural Earth I projection (visually accurate proportions for students).
 */

import { escapeHtml, formatPopulation } from './formatters.js?v=1.12.0';

const REGION_PALETTES = {
  Americas: ['#34d399', '#2dd4bf', '#10b981', '#5eead4', '#6ee7b7'],
  Europe: ['#a78bfa', '#818cf8', '#c084fc', '#93c5fd', '#a5b4fc'],
  Africa: ['#fbbf24', '#fb923c', '#f59e0b', '#fcd34d', '#fdba74'],
  Asia: ['#38bdf8', '#22d3ee', '#60a5fa', '#67e8f9', '#7dd3fc'],
  Oceania: ['#f472b6', '#fb7185', '#f9a8d4', '#fda4af', '#e879f9'],
  Antarctic: ['#cbd5e1', '#e2e8f0'],
  World: ['#94a3b8'],
};

function hashCode(str) {
  let h = 0;
  for (let i = 0; i < str.length; i += 1) {
    h = ((h << 5) - h + str.charCodeAt(i)) | 0;
  }
  return Math.abs(h);
}

function getCountryColor(entry) {
  if (!entry) return '#64748b';
  if (entry.iso3 === 'CRM') return 'url(#crimea-disputed-pattern)';
  if (entry.iso3 === 'PMR') return 'url(#transnistria-disputed-pattern)';
  const pal = REGION_PALETTES[entry.region] || REGION_PALETTES.World;
  return pal[hashCode(entry.iso3 || entry.name || '') % pal.length];
}

function getRingBounds(ring) {
  let minLon = Infinity;
  let maxLon = -Infinity;
  let minLat = Infinity;
  let maxLat = -Infinity;
  for (const pt of ring) {
    if (pt[0] < minLon) minLon = pt[0];
    if (pt[0] > maxLon) maxLon = pt[0];
    if (pt[1] < minLat) minLat = pt[1];
    if (pt[1] > maxLat) maxLat = pt[1];
  }
  return { minLon, maxLon, minLat, maxLat };
}

function ringSignedArea(ring) {
  let area = 0;
  for (let i = 0; i < ring.length; i += 1) {
    const a = ring[i];
    const b = ring[(i + 1) % ring.length];
    area += a[0] * b[1] - b[0] * a[1];
  }
  return area * 0.5;
}

/**
 * Split bundled MultiPolygons so students can click & distinguish:
 *  - French Guiana (GUF) & other French Overseas Regions (GLP, MTQ, REU, MYT) separately from Metropolitan France
 *  - Crimea (CRM) separately from Russia as a disputed territory between Ukraine & Russia
 *  - Transnistria (PMR) along Moldova's eastern bank of the Dniester River
 */
function augmentDisputedAndOverseasFeatures(geo) {
  const extraFeatures = [];
  let moldovaRing = null;

  for (const feat of geo.features) {
    const rawId = feat.id !== undefined && feat.id !== null ? String(feat.id).padStart(3, '0') : '';
    const propName = (feat.properties && feat.properties.name ? feat.properties.name : '').trim().toLowerCase();

    // 1. Split France's Overseas Departments & Regions (GUF, GLP, MTQ, REU, MYT) out of France's MultiPolygon
    if ((rawId === '250' || propName === 'france') && feat.geometry?.type === 'MultiPolygon') {
      const metroPolys = [];
      const buckets = { GUF: [], GLP: [], MTQ: [], REU: [], MYT: [] };
      for (const poly of feat.geometry.coordinates) {
        const b = getRingBounds(poly[0]);
        if (b.minLon > -58 && b.maxLon < -48 && b.minLat > 0 && b.maxLat < 8) {
          buckets.GUF.push(poly);
        } else if (b.minLon > -63 && b.maxLon < -60 && b.minLat > 15.5 && b.maxLat < 17) {
          buckets.GLP.push(poly);
        } else if (b.minLon > -62 && b.maxLon < -60 && b.minLat > 14 && b.maxLat < 15.2) {
          buckets.MTQ.push(poly);
        } else if (b.minLon > 54 && b.maxLon < 57 && b.minLat > -22 && b.maxLat < -20) {
          buckets.REU.push(poly);
        } else if (b.minLon > 44 && b.maxLon < 46 && b.minLat > -14 && b.maxLat < -12) {
          buckets.MYT.push(poly);
        } else {
          metroPolys.push(poly);
        }
      }
      feat.geometry.coordinates = metroPolys;
      const metaMap = {
        GUF: { id: '254', name: 'French Guiana' },
        GLP: { id: '312', name: 'Guadeloupe' },
        MTQ: { id: '474', name: 'Martinique' },
        REU: { id: '638', name: 'Réunion' },
        MYT: { id: '175', name: 'Mayotte' },
      };
      for (const [iso, polys] of Object.entries(buckets)) {
        if (polys.length > 0) {
          extraFeatures.push({
            type: 'Feature',
            id: metaMap[iso].id,
            properties: { name: metaMap[iso].name },
            geometry: polys.length === 1
              ? { type: 'Polygon', coordinates: polys[0] }
              : { type: 'MultiPolygon', coordinates: polys },
          });
        }
      }
    }

    // 2. Split Crimea out of Russia's MultiPolygon so it displays as disputed between Ukraine & Russia
    if ((rawId === '643' || propName === 'russia') && feat.geometry?.type === 'MultiPolygon') {
      const remainingRussia = [];
      const crimeaPolys = [];
      for (const poly of feat.geometry.coordinates) {
        const b = getRingBounds(poly[0]);
        if (b.minLon >= 32.0 && b.maxLon <= 37.0 && b.minLat >= 44.0 && b.maxLat <= 46.5) {
          crimeaPolys.push(poly);
        } else {
          remainingRussia.push(poly);
        }
      }
      if (crimeaPolys.length > 0) {
        feat.geometry.coordinates = remainingRussia;
        extraFeatures.push({
          type: 'Feature',
          id: 'CRM',
          properties: { name: 'Crimea' },
          geometry: crimeaPolys.length === 1
            ? { type: 'Polygon', coordinates: crimeaPolys[0] }
            : { type: 'MultiPolygon', coordinates: crimeaPolys },
        });
      }
    }

    // Capture Moldova's ring to build an exact, gap-free eastern-Dniester polygon for Transnistria (PMR)
    if ((rawId === '498' || propName === 'moldova') && feat.geometry?.type === 'Polygon') {
      moldovaRing = feat.geometry.coordinates[0];
    }
  }

  // 3. Construct Transnistria (PMR) along Moldova's exact eastern border + Dniester River western boundary
  if (moldovaRing && moldovaRing.length > 50) {
    let startIdx = -1;
    let endIdx = -1;
    let maxLon = -Infinity;
    for (let i = 0; i < moldovaRing.length; i += 1) {
      const [lon, lat] = moldovaRing[i];
      if (startIdx === -1 && lon >= 28.50 && lat >= 48.05 && lat <= 48.25) {
        startIdx = i;
      }
      if (lon > maxLon) {
        maxLon = lon;
        endIdx = i;
      }
    }
    if (startIdx !== -1 && endIdx > startIdx) {
      const eastEdge = moldovaRing.slice(startIdx, endIdx + 1).map((p) => [p[0], p[1]]);
      // Western boundary following the Dniester River back north (Slobozia -> Bender -> Dubăsari -> Rîbnița -> Camenca)
      const dniesterNorth = [
        [29.90, 46.52],
        [29.74, 46.66],
        [29.60, 46.77],
        [29.46, 46.83],
        [29.39, 46.97],
        [29.27, 47.14],
        [29.14, 47.27],
        [29.04, 47.48],
        [28.98, 47.76],
        [28.81, 47.92],
        [28.68, 48.03],
        [eastEdge[0][0], eastEdge[0][1]],
      ];
      let ring = [...eastEdge, ...dniesterNorth];
      // Ensure clockwise exterior ring matching Natural Earth / d3-geo spherical winding
      if (ringSignedArea(ring) > 0) {
        ring = ring.reverse();
      }
      extraFeatures.push({
        type: 'Feature',
        id: 'PMR',
        properties: { name: 'Transnistria' },
        geometry: { type: 'Polygon', coordinates: [ring] },
      });
    }
  }

  geo.features.push(...extraFeatures);
  return geo;
}

export class WorldMap {
  constructor({ svgEl, tooltipEl, onSelectCountry }) {
    this.svgEl = svgEl;
    this.tooltipEl = tooltipEl;
    this.onSelectCountry = onSelectCountry;

    this.width = window.innerWidth;
    this.height = window.innerHeight;
    this.selectedIso3 = null;
    this.activeFilter = 'ALL';
    this.visitedSet = new Set();

    this.featuresByIso3 = new Map();
    this.indexByIso3 = new Map();
    this.currentTransform = window.d3.zoomIdentity;
  }

  init(topoData, countryIndex) {
    const d3 = window.d3;
    const topojson = window.topojson;

    // Lookup tables from countries-index.json
    const byCcn3 = new Map();
    const byTopoName = new Map();
    const byNameLow = new Map();
    for (const c of countryIndex) {
      this.indexByIso3.set(c.iso3, c);
      if (c.ccn3) byCcn3.set(String(c.ccn3).padStart(3, '0'), c);
      if (c.topoName) byTopoName.set(c.topoName.toLowerCase(), c);
      byNameLow.set(c.name.toLowerCase(), c);
    }

    const geo = augmentDisputedAndOverseasFeatures(
      topojson.feature(topoData, topoData.objects.countries)
    );

    // Attach matched AtlasQuest metadata to every TopoJSON feature
    for (const feat of geo.features) {
      const rawId = feat.id !== undefined && feat.id !== null ? String(feat.id).padStart(3, '0') : '';
      const propName = (feat.properties && feat.properties.name ? feat.properties.name : '').trim();
      const propLow = propName.toLowerCase();

      let entry = this.indexByIso3.get(String(feat.id || '')) || byCcn3.get(rawId) || byTopoName.get(propLow) || byNameLow.get(propLow);
      // Graceful fallback aliases for Natural Earth naming quirks
      if (!entry && propLow === 'indian ocean ter.') entry = this.indexByIso3.get('IOT');
      if (!entry && propLow === 'siachen glacier') entry = this.indexByIso3.get('IND');
      if (!entry && propLow === 'w. sahara') entry = this.indexByIso3.get('ESH');
      if (!entry && propLow === 'falkland is.') entry = this.indexByIso3.get('FLK');
      if (!entry && propLow === 'fr. s. antarctic lands') entry = this.indexByIso3.get('ATF');

      feat.atlasEntry = entry || null;
      if (entry && !this.featuresByIso3.has(entry.iso3)) {
        this.featuresByIso3.set(entry.iso3, feat);
      }
    }

    this.geo = geo;
    this.microstateEntries = countryIndex.filter(
      (c) => c.isMicrostatePin && Array.isArray(c.coordinates) && c.coordinates.length === 2
    );

    this.svg = d3.select(this.svgEl);
    this.svg.selectAll('*').remove();

    // Subtle ocean radial gradient + diagonal hatch patterns for disputed territories (Crimea & Transnistria)
    const defs = this.svg.append('defs');
    const grad = defs.append('radialGradient').attr('id', 'ocean-grad').attr('cx', '50%').attr('cy', '45%').attr('r', '65%');
    grad.append('stop').attr('offset', '0%').attr('stop-color', '#1a5a85');
    grad.append('stop').attr('offset', '60%').attr('stop-color', '#113c5d');
    grad.append('stop').attr('offset', '100%').attr('stop-color', '#0a253d');

    const ukrColor = getCountryColor(this.indexByIso3.get('UKR')) || '#c084fc';
    const rusColor = getCountryColor(this.indexByIso3.get('RUS')) || '#93c5fd';
    const crimeaPat = defs
      .append('pattern')
      .attr('id', 'crimea-disputed-pattern')
      .attr('patternUnits', 'userSpaceOnUse')
      .attr('width', 4)
      .attr('height', 4)
      .attr('patternTransform', 'rotate(45)');
    crimeaPat.append('rect').attr('width', 4).attr('height', 4).attr('fill', ukrColor);
    crimeaPat.append('rect').attr('width', 2).attr('height', 4).attr('fill', rusColor);

    const mdaColor = getCountryColor(this.indexByIso3.get('MDA')) || '#a78bfa';
    const pmrPat = defs
      .append('pattern')
      .attr('id', 'transnistria-disputed-pattern')
      .attr('patternUnits', 'userSpaceOnUse')
      .attr('width', 3.2)
      .attr('height', 3.2)
      .attr('patternTransform', 'rotate(45)');
    pmrPat.append('rect').attr('width', 3.2).attr('height', 3.2).attr('fill', mdaColor);
    pmrPat.append('rect').attr('width', 1.4).attr('height', 3.2).attr('fill', '#fbbf24');

    this.rootGroup = this.svg.append('g').attr('class', 'map-root');
    this.sphereLayer = this.rootGroup.append('g').attr('class', 'layer-ocean');
    this.countriesLayer = this.rootGroup.append('g').attr('class', 'layer-countries');
    this.pinsLayer = this.rootGroup.append('g').attr('class', 'layer-pins');

    this.setupProjectionAndPaths();
    this.setupZoom();

    window.addEventListener('resize', () => this.handleResize());
  }

  setupProjectionAndPaths() {
    const d3 = window.d3;
    this.width = window.innerWidth;
    this.height = window.innerHeight;

    this.svg.attr('viewBox', `0 0 ${this.width} ${this.height}`);

    // Fit Natural Earth I nicely below the floating top bar
    const topPad = this.width < 980 ? 115 : 80;
    const padX = Math.max(20, this.width * 0.03);
    const padBottom = 34;

    this.projection = d3.geoNaturalEarth1().fitExtent(
      [
        [padX, topPad],
        [this.width - padX, this.height - padBottom],
      ],
      { type: 'Sphere' }
    );
    this.path = d3.geoPath(this.projection);

    // Render ocean sphere, graticule & Equator
    this.sphereLayer.selectAll('*').remove();
    this.sphereLayer.append('path').datum({ type: 'Sphere' }).attr('class', 'ocean-sphere').attr('d', this.path);

    const graticule = d3.geoGraticule().step([20, 20]);
    this.sphereLayer.append('path').datum(graticule()).attr('class', 'graticule').attr('d', this.path);

    const equator = {
      type: 'LineString',
      coordinates: [[-180, 0], [-90, 0], [0, 0], [90, 0], [180, 0]],
    };
    this.sphereLayer.append('path').datum(equator).attr('class', 'equator-line').attr('d', this.path);

    // Render country polygons
    this.countryPaths = this.countriesLayer
      .selectAll('path.country-path')
      .data(this.geo.features)
      .join('path')
      .attr('class', (d) => this.buildCountryClass(d.atlasEntry))
      .attr('d', this.path)
      .attr('fill', (d) => getCountryColor(d.atlasEntry))
      .attr('tabindex', (d) => (d.atlasEntry ? '0' : null))
      .attr('role', (d) => (d.atlasEntry ? 'button' : null))
      .attr('aria-label', (d) => (d.atlasEntry ? `Explore ${d.atlasEntry.name}` : null))
      .on('mousemove', (event, d) => {
        if (d.atlasEntry) this.showTooltip(event, d.atlasEntry);
      })
      .on('mouseleave', () => this.hideTooltip())
      .on('click', (event, d) => {
        event.stopPropagation();
        if (d.atlasEntry) {
          this.hideTooltip();
          this.onSelectCountry(d.atlasEntry.iso3);
        }
      })
      .on('keydown', (event, d) => {
        if ((event.key === 'Enter' || event.key === ' ') && d.atlasEntry) {
          event.preventDefault();
          this.onSelectCountry(d.atlasEntry.iso3);
        }
      });

    // Render clickable pins for tiny microstates & island nations
    this.pinGroups = this.pinsLayer
      .selectAll('g.microstate-pin')
      .data(this.microstateEntries, (d) => d.iso3)
      .join((enter) => {
        const g = enter.append('g').attr('class', 'microstate-pin');
        g.append('circle').attr('class', 'pin-halo').attr('r', 6);
        g.append('circle').attr('class', 'pin-dot').attr('r', 3.1);
        return g;
      })
      .attr('class', (d) => this.buildPinClass(d))
      .attr('transform', (d) => {
        const pt = this.projection([d.coordinates[1], d.coordinates[0]]);
        return pt ? `translate(${pt[0]},${pt[1]})` : 'translate(-9999,-9999)';
      })
      .on('mousemove', (event, d) => this.showTooltip(event, d))
      .on('mouseleave', () => this.hideTooltip())
      .on('click', (event, d) => {
        event.stopPropagation();
        this.hideTooltip();
        this.onSelectCountry(d.iso3);
      });

    this.applyZoomStrokeScaling(this.currentTransform.k);
  }

  setupZoom() {
    const d3 = window.d3;
    this.zoom = d3
      .zoom()
      .scaleExtent([0.85, 28])
      .translateExtent([
        [-this.width * 0.4, -this.height * 0.35],
        [this.width * 1.4, this.height * 1.35],
      ])
      .on('zoom', (event) => {
        this.currentTransform = event.transform;
        this.rootGroup.attr('transform', event.transform);
        this.applyZoomStrokeScaling(event.transform.k);
      });

    this.svg.call(this.zoom);
  }

  applyZoomStrokeScaling(k) {
    const inv = 1 / Math.pow(Math.max(1, k), 0.85);
    if (this.rootGroup) {
      this.rootGroup.style('--zoom-inv', String(inv));
    }
    if (this.pinGroups) {
      const dotR = Math.max(0.85, 2.8 / Math.pow(k, 0.82));
      const haloR = Math.max(1.6, 5.4 / Math.pow(k, 0.82));
      this.pinGroups.select('circle.pin-dot').attr('r', dotR).style('stroke-width', `${0.85 * inv}px`);
      this.pinGroups.select('circle.pin-halo').attr('r', haloR);
      // When zoomed in close, hide pins for places that have real clickable polygons so they never cover neighbors
      this.pinGroups
        .style('pointer-events', (d) => (k >= 6 && this.featuresByIso3.has(d.iso3) ? 'none' : 'auto'))
        .style('opacity', (d) => (k >= 6 && this.featuresByIso3.has(d.iso3) ? 0 : null));
    }
  }

  handleResize() {
    const prevK = this.currentTransform.k;
    this.setupProjectionAndPaths();
    if (prevK === 1) {
      this.svg.call(this.zoom.transform, window.d3.zoomIdentity);
    }
  }

  matchesFilter(entry) {
    if (!entry) return false;
    if (this.activeFilter === 'ALL') return true;
    if (this.activeFilter === 'LIMITED') return Boolean(entry.limitedRecognition);
    return entry.region === this.activeFilter;
  }

  buildCountryClass(entry) {
    const cls = ['country-path'];
    if (!entry) return cls.join(' ');
    if (entry.limitedRecognition && entry.recognitionCategory !== 'un_member_partial') {
      cls.push('limited-rec');
    }
    if (entry.sovereignParent) {
      cls.push('overseas-region');
    }
    if (this.visitedSet.has(entry.iso3)) cls.push('visited');
    if (this.selectedIso3 === entry.iso3) cls.push('selected');
    if (!this.matchesFilter(entry)) cls.push('dimmed');
    return cls.join(' ');
  }

  buildPinClass(entry) {
    const cls = ['microstate-pin'];
    if (entry.limitedRecognition) cls.push('limited-pin');
    if (this.selectedIso3 === entry.iso3) cls.push('selected');
    if (!this.matchesFilter(entry)) cls.push('dimmed');
    return cls.join(' ');
  }

  refreshStyles() {
    if (this.countryPaths) {
      this.countryPaths.attr('class', (d) => this.buildCountryClass(d.atlasEntry));
    }
    if (this.pinGroups) {
      this.pinGroups.attr('class', (d) => this.buildPinClass(d));
    }
  }

  setFilter(regionKey) {
    this.activeFilter = regionKey;
    this.refreshStyles();
  }

  setVisitedSet(isoSet) {
    this.visitedSet = new Set(isoSet);
    this.refreshStyles();
  }

  setSelectedCountry(iso3, { fly = true, drawerOpen = true } = {}) {
    this.selectedIso3 = iso3;
    this.refreshStyles();
    if (iso3 && fly) {
      this.flyToCountry(iso3, drawerOpen);
    }
  }

  flyToCountry(iso3, drawerOpen = true) {
    const d3 = window.d3;
    const feat = this.featuresByIso3.get(iso3);
    const entry = this.indexByIso3.get(iso3);

    // Center inside the visible map area (leaving room for the right drawer on desktop)
    const drawerW = drawerOpen && this.width > 760 ? Math.min(580, this.width * 0.45) : 0;
    const targetCenterX = (this.width - drawerW) / 2;
    const targetCenterY = this.height / 2 + 24;

    let cx;
    let cy;
    let scale = 4.5;

    if (feat) {
      const [[x0, y0], [x1, y1]] = this.path.bounds(feat);
      const dx = Math.abs(x1 - x0);
      const dy = Math.abs(y1 - y0);

      // Antimeridian-spanning nations (USA, Russia, Fiji, NZ, Antarctica) have ultra-wide projected bounds;
      // center cleanly on their primary lat/lng coordinate instead!
      if (dx > this.width * 0.55 && entry && Array.isArray(entry.coordinates)) {
        const pt = this.projection([entry.coordinates[1], entry.coordinates[0]]);
        if (pt) {
          [cx, cy] = pt;
          scale = iso3 === 'ATA' ? 1.5 : iso3 === 'RUS' ? 2.1 : iso3 === 'USA' ? 2.6 : 4.2;
        }
      } else if (dx > 0 && dy > 0) {
        cx = (x0 + x1) / 2;
        cy = (y0 + y1) / 2;
        const usableW = Math.max(260, this.width - drawerW - 90);
        const usableH = Math.max(240, this.height - 170);
        scale = Math.max(1.6, Math.min(9.5, 0.58 / Math.max(dx / usableW, dy / usableH)));
      }
    }

    if ((cx === undefined || cy === undefined) && entry && Array.isArray(entry.coordinates)) {
      const pt = this.projection([entry.coordinates[1], entry.coordinates[0]]);
      if (pt) {
        [cx, cy] = pt;
        scale = entry.isMicrostatePin ? 8.5 : 4.5;
      }
    }

    if (cx === undefined || cy === undefined) return;

    const transform = d3.zoomIdentity
      .translate(targetCenterX, targetCenterY)
      .scale(scale)
      .translate(-cx, -cy);

    this.svg.transition().duration(720).ease(d3.easeCubicInOut).call(this.zoom.transform, transform);
  }

  zoomBy(factor) {
    this.svg.transition().duration(260).call(this.zoom.scaleBy, factor);
  }

  resetZoom() {
    this.svg.transition().duration(550).ease(window.d3.easeCubicInOut).call(this.zoom.transform, window.d3.zoomIdentity);
  }

  showTooltip(event, entry) {
    let recBadge = '';
    if (entry.limitedRecognition) {
      if (entry.recognitionCategory === 'disputed_territory') {
        recBadge = `<div class="tooltip-rec-tag">⚖️ Disputed Territory (Ukraine / Russia)</div>`;
      } else if (entry.recognizingCount !== null && entry.recognizingCount !== undefined) {
        recBadge = `<div class="tooltip-rec-tag">⚖️ Recognized by ${escapeHtml(entry.recognizingCount)} / 193 UN states</div>`;
      }
    } else if (entry.sovereignParent?.label) {
      recBadge = `<div class="tooltip-overseas-tag">🇫🇷 ${escapeHtml(entry.sovereignParent.label)}</div>`;
    }
    const popStr = entry.population !== null && entry.population !== undefined
      ? ` • Pop. ${escapeHtml(formatPopulation(entry.population))}`
      : '';
    this.tooltipEl.innerHTML = `
      ${entry.flagSvg ? `<img class="tooltip-flag" src="${escapeHtml(entry.flagSvg)}" alt="" referrerpolicy="no-referrer" />` : ''}
      <div>
        <div class="tooltip-title">${escapeHtml(entry.name)}</div>
        <div class="tooltip-meta">${escapeHtml(entry.subregion || entry.region)}${popStr}</div>
        ${recBadge}
      </div>
    `;
    this.tooltipEl.hidden = false;

    const offset = 16;
    const tipRect = this.tooltipEl.getBoundingClientRect();
    let left = event.clientX + offset;
    let top = event.clientY + offset;
    if (left + tipRect.width > window.innerWidth - 12) {
      left = event.clientX - tipRect.width - offset;
    }
    if (top + tipRect.height > window.innerHeight - 12) {
      top = event.clientY - tipRect.height - offset;
    }
    this.tooltipEl.style.left = `${Math.max(8, left)}px`;
    this.tooltipEl.style.top = `${Math.max(8, top)}px`;
  }

  hideTooltip() {
    this.tooltipEl.hidden = true;
  }
}
