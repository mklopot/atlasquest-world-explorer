/**
 * Interactive scrollable & zoomable vector World Map powered by D3 + TopoJSON.
 * Uses Natural Earth I projection (visually accurate proportions for students).
 */

import { escapeHtml, formatPopulation } from './formatters.js?v=1.18.0';

// Classic 7-color Political Atlas palette (distinct hues + luminance variation so
// bordering nations NEVER look alike; icy slate reserved for Antarctica)
const POLITICAL_PALETTE = [
  '#f6bd60', // Sunlit Gold
  '#38bdf8', // Sky Azure
  '#f28482', // Warm Coral
  '#a78bfa', // Lavender Violet
  '#34d399', // Mint Emerald
  '#fb923c', // Tangerine
  '#e5dec9', // Warm Parchment
];

// Okabe-Ito scientifically validated colorblind-safe high-contrast palette
// (distinct across deuteranopia, protanopia, tritanopia & low-vision luminance;
// Okabe-Ito deep blue #0072B2 is reserved exclusively for the selected country)
const ASSISTIVE_PALETTE = [
  '#E69F00', // Orange
  '#56B4E9', // Sky Blue
  '#009E73', // Bluish Green
  '#F0E442', // Bright Yellow
  '#CC79A7', // Reddish Purple
  '#D55E00', // Vermilion
  '#F1F5F9', // High-Contrast Ice White
];

const ANTARCTICA_STANDARD = '#cbd5e1';
const ANTARCTICA_ASSISTIVE = '#94a3b8';

// Concise atlas labels for overly long names so text fits cleanly inside country polygons
const SHORT_MAP_LABELS = {
  USA: 'United States',
  GBR: 'United Kingdom',
  COD: 'DR Congo',
  COG: 'Rep. of Congo',
  CAF: 'Central African Rep.',
  ARE: 'UAE',
  BIH: 'Bosnia & Herz.',
  DOM: 'Dominican Rep.',
  GNQ: 'Eq. Guinea',
  MKD: 'N. Macedonia',
  SSD: 'South Sudan',
  ESH: 'W. Sahara',
  TTO: 'Trinidad & Tobago',
  VCT: 'St. Vincent',
  ATG: 'Antigua & Barbuda',
  KNA: 'St. Kitts & Nevis',
  STP: 'São Tomé',
  SLB: 'Solomon Is.',
  MHL: 'Marshall Is.',
  FSM: 'Micronesia',
  MNP: 'N. Mariana Is.',
  VGB: 'British Virgin Is.',
  VIR: 'US Virgin Is.',
  CYM: 'Cayman Is.',
  TCA: 'Turks & Caicos',
  FLK: 'Falkland Is.',
  ATF: 'Fr. S. Antarctic Lands',
  IOT: 'BIOT',
  SHN: 'St. Helena',
  SPM: 'St. Pierre & Miquelon',
  WLF: 'Wallis & Futuna',
  SJM: 'Svalbard',
  BES: 'Caribbean Neth.',
  CUW: 'Curaçao',
  SXM: 'Sint Maarten',
  MAF: 'St. Martin',
  BLM: 'St. Barthélemy',
  NCY: 'N. Cyprus',
};

// Visual center [lon, lat] overrides for countries whose bounding-box/polygon centroid
// falls in water or an awkward spur (USA contiguous 48, Russia, Canada, Norway, Chile, etc.)
const LABEL_ANCHOR_LONLAT = {
  USA: [-98.5, 39.5],
  CAN: [-106.0, 58.0],
  RUS: [96.0, 62.5],
  FRA: [2.4, 46.6],
  NOR: [9.0, 61.2],
  SWE: [15.5, 62.5],
  FIN: [26.0, 63.0],
  CHL: [-71.2, -30.5],
  IDN: [113.5, -1.5],
  MYS: [102.0, 3.8],
  JPN: [138.3, 36.4],
  GBR: [-2.2, 54.0],
  ITA: [12.6, 42.8],
  HRV: [16.0, 45.2],
  VNM: [108.0, 15.6],
  GRC: [22.2, 39.2],
  NZL: [172.5, -42.5],
  PHL: [122.0, 12.8],
  ATA: [15.0, -80.5],
  GRL: [-42.0, 72.0],
  IND: [79.0, 22.5],
  CHN: [104.0, 35.5],
  BRA: [-52.0, -10.5],
  AUS: [134.0, -25.0],
  ZAF: [24.5, -29.0],
  MEX: [-102.0, 23.5],
  ARG: [-65.2, -37.2],
  PER: [-75.5, -9.8],
  DZA: [2.5, 28.0],
  SAU: [45.0, 24.0],
  KAZ: [67.0, 48.0],
  UKR: [31.5, 49.0],
  POL: [19.2, 52.1],
  DEU: [10.4, 51.1],
  ESP: [-3.7, 40.2],
  TUR: [35.0, 39.0],
  IRN: [54.0, 32.5],
  EGY: [30.0, 26.8],
  ETH: [39.5, 8.8],
  COD: [23.6, -2.8],
  TZA: [35.0, -6.4],
  NGA: [8.2, 9.2],
  MDG: [46.7, -19.2],
  PNG: [144.5, -6.2],
  CUB: [-79.5, 21.8],
  ISL: [-18.5, 64.9],
  IRL: [-8.0, 53.3],
  PRT: [-8.0, 39.6],
  NLD: [5.3, 52.2],
  BEL: [4.5, 50.6],
  CHE: [8.2, 46.8],
  AUT: [14.2, 47.6],
  CZE: [15.5, 49.8],
  SVK: [19.5, 48.7],
  HUN: [19.4, 47.2],
  ROU: [25.0, 45.9],
  BGR: [25.4, 42.7],
  LVA: [24.8, 56.9],
  EST: [25.3, 58.7],
  LTU: [23.9, 55.3],
  BLR: [28.0, 53.7],
  MDA: [28.5, 47.2],
  PMR: [29.4, 47.1],
  CRM: [34.2, 45.2],
  ISR: [34.9, 31.3],
  KOR: [127.8, 36.4],
  PRK: [127.0, 40.0],
  THA: [101.0, 15.4],
  MMR: [96.5, 21.2],
  PAK: [69.5, 30.2],
  AFG: [66.0, 33.8],
  COL: [-73.5, 3.8],
  VEN: [-66.5, 7.2],
  BOL: [-64.5, -16.6],
  ECU: [-78.4, -1.5],
  PRY: [-58.4, -23.4],
  URY: [-56.0, -32.8],
  GUF: [-53.1, 4.0],
  SUR: [-56.0, 4.2],
  GUY: [-59.0, 5.0],
};

function hashCode(str) {
  let h = 0;
  for (let i = 0; i < str.length; i += 1) {
    h = ((h << 5) - h + str.charCodeAt(i)) | 0;
  }
  return Math.abs(h);
}

function haversineKmFast(lon1, lat1, lon2, lat2) {
  const rad = Math.PI / 180;
  const p1 = lat1 * rad;
  const p2 = lat2 * rad;
  const dp = (lat2 - lat1) * rad;
  const dl = (lon2 - lon1) * rad;
  const a = Math.sin(dp / 2) ** 2 + Math.cos(p1) * Math.cos(p2) * Math.sin(dl / 2) ** 2;
  return 12742 * Math.asin(Math.min(1, Math.sqrt(a)));
}

/**
 * DSATUR dynamic-saturation graph coloring using BOTH exact TopoJSON land border
 * arcs AND close across-the-water maritime straits (e.g., Denmark <-> Norway,
 * Italy <-> Albania, Cuba <-> Jamaica, Spain <-> Morocco, Indonesia <-> Singapore)
 * so neither land-bordering NOR close across-the-water countries share the same color!
 * Returns Map<iso3, paletteSlotIndex> (0..6, or -1 for Antarctica) so standard
 * and colorblind-safe assistive palettes can swap instantaneously.
 */
function buildAdjacencyColorMap(topoData, geo) {
  const topojson = window.topojson;
  const colorIdxByIso3 = new Map();
  const landAdj = new Map(); // iso3 -> Set<iso3> (hard land border constraints)
  const fullAdj = new Map(); // iso3 -> Set<iso3> (land + close maritime straits)
  const paletteSize = POLITICAL_PALETTE.length;

  const ensureNode = (iso3) => {
    if (!landAdj.has(iso3)) landAdj.set(iso3, new Set());
    if (!fullAdj.has(iso3)) fullAdj.set(iso3, new Set());
  };
  const addLandEdge = (a, b) => {
    if (!a || !b || a === b) return;
    ensureNode(a);
    ensureNode(b);
    landAdj.get(a).add(b);
    landAdj.get(b).add(a);
    fullAdj.get(a).add(b);
    fullAdj.get(b).add(a);
  };
  const addSeaEdge = (a, b) => {
    if (!a || !b || a === b) return;
    ensureNode(a);
    ensureNode(b);
    fullAdj.get(a).add(b);
    fullAdj.get(b).add(a);
  };

  // Register all matched features
  for (const feat of geo.features) {
    if (feat.atlasEntry?.iso3) ensureNode(feat.atlasEntry.iso3);
  }

  // 1. Exact land-border neighbors directly from TopoJSON shared arcs
  const origGeoms = topoData?.objects?.countries?.geometries || [];
  const rawNeighbors = topojson.neighbors(origGeoms);
  for (let i = 0; i < origGeoms.length; i += 1) {
    const featA = geo.features[i];
    const isoA = featA?.atlasEntry?.iso3;
    if (!isoA) continue;
    for (const j of rawNeighbors[i] || []) {
      const featB = geo.features[j];
      const isoB = featB?.atlasEntry?.iso3;
      if (isoB && isoA !== isoB) {
        addLandEdge(isoA, isoB);
      }
    }
  }

  // 2. Explicit land borders for split/augmented territories
  const extraLandPairs = [
    ['GUF', 'BRA'], ['GUF', 'SUR'],
    ['CRM', 'UKR'], ['CRM', 'RUS'],
    ['PMR', 'MDA'], ['PMR', 'UKR'],
    ['UKR', 'RUS'], ['UKR', 'MDA'], ['UKR', 'ROU'], ['UKR', 'POL'], ['UKR', 'BLR'], ['UKR', 'HUN'], ['UKR', 'SVK'],
    ['ESP', 'PRT'], ['ESP', 'FRA'],
    ['FRA', 'DEU'], ['FRA', 'BEL'], ['FRA', 'ITA'], ['FRA', 'CHE'], ['FRA', 'LUX'],
    ['DEU', 'POL'], ['DEU', 'CZE'], ['DEU', 'AUT'], ['DEU', 'CHE'], ['DEU', 'NLD'], ['DEU', 'BEL'], ['DEU', 'DNK'], ['DEU', 'LUX'],
    ['LVA', 'EST'], ['LVA', 'LTU'], ['LVA', 'RUS'], ['LVA', 'BLR'], ['LTU', 'POL'], ['LTU', 'BLR'], ['LTU', 'RUS'],
    ['CYP', 'NCY'], ['ISR', 'PSE'], ['ISR', 'JOR'], ['ISR', 'EGY'], ['ISR', 'LBN'], ['ISR', 'SYR'],
    ['USA', 'CAN'], ['USA', 'MEX'], ['IND', 'PAK'], ['IND', 'CHN'], ['IND', 'NPL'], ['IND', 'BGD'], ['IND', 'MMR'], ['IND', 'BTN'],
    ['CHN', 'RUS'], ['CHN', 'MNG'], ['CHN', 'KAZ'], ['CHN', 'VNM'], ['CHN', 'MMR'], ['CHN', 'LAO'], ['CHN', 'PRK'],
    ['KOR', 'PRK'], ['IDN', 'MYS'], ['IDN', 'PNG'], ['IDN', 'TLS'], ['HTI', 'DOM'],
  ];
  for (const [a, b] of extraLandPairs) addLandEdge(a, b);

  // 3. Automatic spatial proximity detection for close across-the-water neighbors (<= 145 km)
  const grid = new Map();
  const sampleRing = (ring, iso, seenCell) => {
    for (let i = 0; i < ring.length; i += 2) {
      const [lon, lat] = ring[i];
      const ck = `${Math.round(lon * 2)},${Math.round(lat * 2)}`;
      if (seenCell.has(ck)) continue;
      seenCell.add(ck);
      const gk = `${Math.floor(lon / 3)},${Math.floor(lat / 3)}`;
      if (!grid.has(gk)) grid.set(gk, []);
      grid.get(gk).push([iso, lon, lat]);
    }
  };
  for (const feat of geo.features) {
    const iso = feat.atlasEntry?.iso3;
    const geom = feat.geometry;
    if (!iso || iso === 'ATA' || !geom) continue;
    const seenCell = new Set();
    if (geom.type === 'Polygon') {
      for (const ring of geom.coordinates) sampleRing(ring, iso, seenCell);
    } else if (geom.type === 'MultiPolygon') {
      for (const poly of geom.coordinates) {
        for (const ring of poly) sampleRing(ring, iso, seenCell);
      }
    }
  }

  for (const [gk, cellPts] of grid.entries()) {
    const [gx, gy] = gk.split(',').map(Number);
    const nbPts = [];
    for (let dx = -1; dx <= 1; dx += 1) {
      for (let dy = -1; dy <= 1; dy += 1) {
        const list = grid.get(`${gx + dx},${gy + dy}`);
        if (list) nbPts.push(...list);
      }
    }
    for (const [iso1, lon1, lat1] of cellPts) {
      const land1 = landAdj.get(iso1);
      for (const [iso2, lon2, lat2] of nbPts) {
        if (iso1 >= iso2 || land1.has(iso2) || fullAdj.get(iso1).has(iso2)) continue;
        // Skip 2-hop landlocked neighbors (already separated by a land neighbor) to keep maritime graph clean
        let sharesLandNb = false;
        const land2 = landAdj.get(iso2);
        for (const x of land1) {
          if (land2.has(x)) {
            sharesLandNb = true;
            break;
          }
        }
        if (sharesLandNb) continue;
        if (haversineKmFast(lon1, lat1, lon2, lat2) <= 145) {
          addSeaEdge(iso1, iso2);
        }
      }
    }
  }

  // 4. Explicit major sea straits, channels & close across-the-water neighbors worldwide
  const maritimeStraitPairs = [
    // Northern & Western Europe (Skagerrak, Kattegat, Baltic, North Sea, English Channel, Irish Sea)
    ['DNK', 'NOR'], ['DNK', 'SWE'], ['DNK', 'POL'], ['DNK', 'GBR'],
    ['NOR', 'GBR'], ['SWE', 'POL'], ['SWE', 'LVA'], ['SWE', 'EST'], ['FIN', 'EST'],
    ['GBR', 'IRL'], ['GBR', 'FRA'], ['GBR', 'NLD'], ['GBR', 'BEL'],
    // Mediterranean & Black Sea
    ['ESP', 'MAR'], ['PRT', 'MAR'], ['ITA', 'ALB'], ['ITA', 'HRV'], ['ITA', 'TUN'], ['ITA', 'MLT'], ['ITA', 'GRC'],
    ['GRC', 'TUR'], ['GRC', 'CYP'], ['TUR', 'CYP'], ['TUR', 'NCY'], ['LBN', 'CYP'],
    // Middle East, Red Sea, Persian Gulf & Caspian Sea
    ['ISR', 'SAU'], ['EGY', 'SAU'], ['IRN', 'QAT'], ['IRN', 'ARE'], ['IRN', 'BHR'], ['IRN', 'OMN'], ['SAU', 'BHR'],
    ['YEM', 'DJI'], ['YEM', 'ERI'], ['AZE', 'TKM'], ['AZE', 'KAZ'],
    // Americas & Caribbean straits
    ['CUB', 'JAM'], ['CUB', 'MEX'], ['CUB', 'HTI'], ['CUB', 'BHS'], ['BHS', 'TCA'], ['HTI', 'JAM'],
    ['ABW', 'CUW'], ['CUW', 'VEN'], ['TTO', 'VEN'], ['BLM', 'SXM'], ['AIA', 'SXM'], ['AIA', 'KNA'],
    // Asia, Pacific & Africa straits
    ['IDN', 'SGP'], ['MYS', 'SGP'], ['IDN', 'PHL'], ['PHL', 'TWN'], ['TWN', 'CHN'], ['TWN', 'JPN'],
    ['JPN', 'KOR'], ['JPN', 'RUS'], ['USA', 'RUS'], ['IND', 'LKA'], ['AUS', 'PNG'], ['AUS', 'IDN'],
    ['GNQ', 'STP'], ['MDG', 'MOZ'], ['MDG', 'COM'],
  ];
  for (const [a, b] of maritimeStraitPairs) addSeaEdge(a, b);

  // 5. DSATUR coloring: always color the most-constrained country next so BOTH land
  //    borders AND close maritime straits get distinct colors with balanced palette usage!
  const uncolored = new Set(fullAdj.keys());
  if (uncolored.has('ATA')) {
    colorIdxByIso3.set('ATA', -1);
    uncolored.delete('ATA');
  }
  const usageCount = new Array(paletteSize).fill(0);

  while (uncolored.size > 0) {
    let bestNode = null;
    let bestSat = -1;
    let bestDeg = -1;
    for (const iso of uncolored) {
      const nbColors = new Set();
      for (const nb of fullAdj.get(iso)) {
        const c = colorIdxByIso3.get(nb);
        if (c !== undefined && c >= 0) nbColors.add(c);
      }
      const sat = nbColors.size;
      const deg = fullAdj.get(iso).size;
      if (sat > bestSat || (sat === bestSat && deg > bestDeg) || (sat === bestSat && deg === bestDeg && iso < bestNode)) {
        bestSat = sat;
        bestDeg = deg;
        bestNode = iso;
      }
    }
    uncolored.delete(bestNode);

    const usedFull = new Set();
    for (const nb of fullAdj.get(bestNode)) {
      const c = colorIdxByIso3.get(nb);
      if (c !== undefined && c >= 0) usedFull.add(c);
    }
    const usedLand = new Set();
    for (const nb of landAdj.get(bestNode)) {
      const c = colorIdxByIso3.get(nb);
      if (c !== undefined && c >= 0) usedLand.add(c);
    }

    const startIdx = hashCode(bestNode) % paletteSize;
    let chosenIdx = -1;
    let bestScore = Infinity;
    for (let offset = 0; offset < paletteSize; offset += 1) {
      const idx = (startIdx + offset) % paletteSize;
      if (!usedFull.has(idx) && usageCount[idx] < bestScore) {
        bestScore = usageCount[idx];
        chosenIdx = idx;
      }
    }
    // Safety fallback: strictly honor all land borders even in ultra-dense micro-island clusters
    if (chosenIdx < 0) {
      for (let offset = 0; offset < paletteSize; offset += 1) {
        const idx = (startIdx + offset) % paletteSize;
        if (!usedLand.has(idx) && usageCount[idx] < bestScore) {
          bestScore = usageCount[idx];
          chosenIdx = idx;
        }
      }
    }
    if (chosenIdx < 0) chosenIdx = startIdx;
    usageCount[chosenIdx] += 1;
    colorIdxByIso3.set(bestNode, chosenIdx);
  }

  return colorIdxByIso3;
}

/** Find visual label anchor [x, y] and projected area/width for a GeoJSON feature */
function computeFeatureLabelAnchor(feat, projection, path) {
  const iso = feat.atlasEntry?.iso3;
  const geom = feat.geometry;

  // Measure true projected area & dimensions from the largest polygon ring so
  // distant islands/overseas parts (e.g., Caribbean Netherlands, Easter Island)
  // never inflate a country's bounding box or priority at world zoom!
  let bestRing = null;
  let bestArea = -1;
  let width = 0;
  let height = 0;
  let area = path.area(feat);

  if (geom && geom.type === 'MultiPolygon' && Array.isArray(geom.coordinates)) {
    for (const poly of geom.coordinates) {
      const single = { type: 'Polygon', coordinates: poly };
      const a = path.area(single);
      if (a > bestArea) {
        bestArea = a;
        bestRing = single;
      }
    }
    if (bestRing) {
      const sb = path.bounds(bestRing);
      width = Math.abs(sb[1][0] - sb[0][0]);
      height = Math.abs(sb[1][1] - sb[0][1]);
      area = bestArea;
    }
  } else {
    const bounds = path.bounds(feat);
    width = Math.abs(bounds[1][0] - bounds[0][0]);
    height = Math.abs(bounds[1][1] - bounds[0][1]);
  }
  if (width > 600) width = 180;

  if (iso && LABEL_ANCHOR_LONLAT[iso]) {
    const pt = projection(LABEL_ANCHOR_LONLAT[iso]);
    if (pt && Number.isFinite(pt[0]) && Number.isFinite(pt[1])) {
      return { x: pt[0], y: pt[1], width, height, area };
    }
  }

  const targetGeom = bestRing || feat;
  const c = path.centroid(targetGeom);
  if (c && Number.isFinite(c[0]) && Number.isFinite(c[1])) {
    return { x: c[0], y: c[1], width, height, area };
  }
  return null;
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
    this.assistiveColors = false;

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
    this.colorIdxByIso3 = buildAdjacencyColorMap(topoData, geo);
    this.microstateEntries = countryIndex.filter(
      (c) => c.isMicrostatePin && Array.isArray(c.coordinates) && c.coordinates.length === 2
    );

    this.svg = d3.select(this.svgEl);
    this.svg.selectAll('*').remove();

    // Subtle ocean radial gradient + diagonal hatch patterns for disputed territories (Crimea & Transnistria)
    const defs = this.svg.append('defs');
    const grad = defs.append('radialGradient').attr('id', 'ocean-grad').attr('cx', '50%').attr('cy', '45%').attr('r', '65%');
    this.oceanStop0 = grad.append('stop').attr('offset', '0%');
    this.oceanStop60 = grad.append('stop').attr('offset', '60%');
    this.oceanStop100 = grad.append('stop').attr('offset', '100%');

    const crimeaPat = defs
      .append('pattern')
      .attr('id', 'crimea-disputed-pattern')
      .attr('patternUnits', 'userSpaceOnUse')
      .attr('width', 4)
      .attr('height', 4)
      .attr('patternTransform', 'rotate(45)');
    this.crimeaRectA = crimeaPat.append('rect').attr('width', 4).attr('height', 4);
    this.crimeaRectB = crimeaPat.append('rect').attr('width', 2).attr('height', 4);

    const pmrPat = defs
      .append('pattern')
      .attr('id', 'transnistria-disputed-pattern')
      .attr('patternUnits', 'userSpaceOnUse')
      .attr('width', 3.2)
      .attr('height', 3.2)
      .attr('patternTransform', 'rotate(45)');
    this.pmrRectA = pmrPat.append('rect').attr('width', 3.2).attr('height', 3.2);
    this.pmrRectB = pmrPat.append('rect').attr('width', 1.4).attr('height', 3.2);

    this.updatePaletteDefs();

    this.rootGroup = this.svg.append('g').attr('class', 'map-root');
    this.sphereLayer = this.rootGroup.append('g').attr('class', 'layer-ocean');
    this.countriesLayer = this.rootGroup.append('g').attr('class', 'layer-countries');
    this.pinsLayer = this.rootGroup.append('g').attr('class', 'layer-pins');
    this.labelsLayer = this.rootGroup.append('g').attr('class', 'layer-labels');

    this.setupProjectionAndPaths();
    this.setupZoom();

    window.addEventListener('resize', () => this.handleResize());
  }

  updatePaletteDefs() {
    if (!this.oceanStop0) return;
    if (this.assistiveColors) {
      // Deeper dark-slate ocean for maximum figure-ground contrast with Okabe-Ito land colors
      this.oceanStop0.attr('stop-color', '#0c273d');
      this.oceanStop60.attr('stop-color', '#071b2c');
      this.oceanStop100.attr('stop-color', '#04101c');
    } else {
      this.oceanStop0.attr('stop-color', '#1a5a85');
      this.oceanStop60.attr('stop-color', '#113c5d');
      this.oceanStop100.attr('stop-color', '#0a253d');
    }
    const ukrColor = this.getColor(this.indexByIso3.get('UKR')) || '#56B4E9';
    const rusColor = this.getColor(this.indexByIso3.get('RUS')) || '#CC79A7';
    this.crimeaRectA.attr('fill', ukrColor);
    this.crimeaRectB.attr('fill', rusColor);

    const mdaColor = this.getColor(this.indexByIso3.get('MDA')) || '#009E73';
    this.pmrRectA.attr('fill', mdaColor);
    this.pmrRectB.attr('fill', this.assistiveColors ? '#F0E442' : '#fbbf24');
  }

  getColor(entry) {
    if (!entry) return '#64748b';
    if (entry.iso3 === 'CRM') return 'url(#crimea-disputed-pattern)';
    if (entry.iso3 === 'PMR') return 'url(#transnistria-disputed-pattern)';
    const palette = this.assistiveColors ? ASSISTIVE_PALETTE : POLITICAL_PALETTE;
    const slot = this.colorIdxByIso3?.get(entry.iso3);
    if (slot === -1) return this.assistiveColors ? ANTARCTICA_ASSISTIVE : ANTARCTICA_STANDARD;
    if (typeof slot === 'number' && slot >= 0 && slot < palette.length) {
      return palette[slot];
    }
    return palette[hashCode(entry.iso3 || entry.name || '') % palette.length];
  }

  setAssistiveColors(enabled) {
    this.assistiveColors = Boolean(enabled);
    this.updatePaletteDefs();
    if (this.countryPaths) {
      this.countryPaths.attr('fill', (d) => this.getColor(d.atlasEntry));
    }
    if (this.labelNodes) {
      this.updateLabels(this.currentTransform.k);
    }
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
    this.graticulePath = this.sphereLayer.append('path').datum(graticule()).attr('class', 'graticule').attr('d', this.path);

    const equator = {
      type: 'LineString',
      coordinates: [[-180, 0], [-90, 0], [0, 0], [90, 0], [180, 0]],
    };
    this.equatorPath = this.sphereLayer.append('path').datum(equator).attr('class', 'equator-line').attr('d', this.path);

    // Render country polygons
    this.countryPaths = this.countriesLayer
      .selectAll('path.country-path')
      .data(this.geo.features)
      .join('path')
      .attr('class', (d) => this.buildCountryClass(d.atlasEntry))
      .attr('d', this.path)
      .attr('fill', (d) => this.getColor(d.atlasEntry))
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

    // Build smart political-atlas country labels (polygons + microstate pins)
    const labelItems = [];
    const labeledIso = new Set();
    for (const feat of this.geo.features) {
      const entry = feat.atlasEntry;
      if (!entry || labeledIso.has(entry.iso3)) continue;
      const anchor = computeFeatureLabelAnchor(feat, this.projection, this.path);
      if (!anchor) continue;
      labeledIso.add(entry.iso3);
      labelItems.push({
        iso3: entry.iso3,
        entry,
        label: SHORT_MAP_LABELS[entry.iso3] || entry.name,
        x: anchor.x,
        y: anchor.y,
        width: anchor.width,
        height: anchor.height,
        area: anchor.area,
        isPin: false,
      });
    }
    for (const entry of this.microstateEntries) {
      if (labeledIso.has(entry.iso3)) continue;
      const pt = this.projection([entry.coordinates[1], entry.coordinates[0]]);
      if (!pt || !Number.isFinite(pt[0]) || !Number.isFinite(pt[1])) continue;
      labeledIso.add(entry.iso3);
      labelItems.push({
        iso3: entry.iso3,
        entry,
        label: SHORT_MAP_LABELS[entry.iso3] || entry.name,
        x: pt[0],
        y: pt[1] - 5,
        width: 4,
        height: 4,
        area: 1,
        isPin: true,
      });
    }
    // Sort largest land area first so major nations win label space at world zoom
    labelItems.sort((a, b) => b.area - a.area);
    this.labelItems = labelItems;

    this.labelNodes = this.labelsLayer
      .selectAll('text.country-label')
      .data(this.labelItems, (d) => d.iso3)
      .join('text')
      .attr('class', (d) => this.buildLabelClass(d.entry))
      .attr('x', (d) => d.x)
      .attr('y', (d) => d.y)
      .attr('text-anchor', 'middle')
      .attr('dominant-baseline', 'central')
      .text((d) => d.label);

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
    // Hide meridian & parallel graticule lines at zoom level 4+ so close-up views stay crisp and uncluttered
    const hideGraticule = k >= 4;
    const gridOpacity = hideGraticule ? 0 : k > 3 ? Math.max(0, 4 - k) : 1;
    if (this.graticulePath) {
      this.graticulePath
        .style('display', hideGraticule ? 'none' : null)
        .style('opacity', gridOpacity);
    }
    if (this.equatorPath) {
      this.equatorPath
        .style('display', hideGraticule ? 'none' : null)
        .style('opacity', gridOpacity);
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
    this.updateLabels(k);
  }

  /**
   * Zoom-adaptive, collision-free label placement:
   * - World zoom shows major & medium countries clearly with crisp white halos
   * - Zooming in progressively reveals smaller countries, territories & microstates
   * - Selected country label always gets top priority
   */
  updateLabels(k) {
    if (!this.labelNodes || !this.labelItems) return;

    const placedBoxes = []; // [x0, y0, x1, y1] in screen pixels
    const visibleMap = new Map(); // iso3 -> { fontSize, strokeW }

    // Evaluate selected country first, then descending by land area
    const ordered = this.selectedIso3
      ? [
          ...this.labelItems.filter((item) => item.iso3 === this.selectedIso3),
          ...this.labelItems.filter((item) => item.iso3 !== this.selectedIso3),
        ]
      : this.labelItems;

    for (const item of ordered) {
      const isSelected = item.iso3 === this.selectedIso3;
      if (!isSelected && !this.matchesFilter(item.entry)) continue;

      // Require minimum screen footprint unless zoomed in or selected
      const screenWidth = item.width * k;
      const screenArea = item.area * k * k;
      if (!isSelected) {
        if (item.isPin && k < 3.4) continue;
        if (!item.isPin && screenArea < 210 && screenWidth < 22 && k < 5.5) continue;
      }

      // Compute clean screen-space font size (8.5px - 12.5px) based on apparent size
      let screenFont = 9.5;
      if (isSelected) screenFont = 11.5;
      else if (screenArea > 9000) screenFont = 11.5;
      else if (screenArea > 2600) screenFont = 10.5;
      else if (screenArea < 500) screenFont = 8.6;
      if (this.assistiveColors) screenFont += 0.7;

      const estTextW = item.label.length * screenFont * 0.56 + 6;
      const estTextH = screenFont + 4;
      const sx = item.x * k;
      const sy = item.y * k;
      const box = [sx - estTextW / 2, sy - estTextH / 2, sx + estTextW / 2, sy + estTextH / 2];

      let collides = false;
      if (!isSelected) {
        for (const pb of placedBoxes) {
          if (box[0] < pb[2] && box[2] > pb[0] && box[1] < pb[3] && box[3] > pb[1]) {
            collides = true;
            break;
          }
        }
      }
      if (!collides) {
        placedBoxes.push(box);
        const haloBase = this.assistiveColors ? (isSelected ? 4.0 : 3.4) : (isSelected ? 3.2 : 2.6);
        visibleMap.set(item.iso3, {
          fontSize: screenFont / k,
          strokeW: haloBase / k,
        });
      }
    }

    this.labelNodes
      .style('display', (d) => (visibleMap.has(d.iso3) ? null : 'none'))
      .style('font-size', (d) => {
        const info = visibleMap.get(d.iso3);
        return info ? `${info.fontSize}px` : null;
      })
      .style('stroke-width', (d) => {
        const info = visibleMap.get(d.iso3);
        return info ? `${info.strokeW}px` : null;
      });
  }

  buildLabelClass(entry) {
    const cls = ['country-label'];
    if (!entry) return cls.join(' ');
    if (this.selectedIso3 === entry.iso3) cls.push('selected');
    if (!this.matchesFilter(entry)) cls.push('dimmed');
    return cls.join(' ');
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
    if (this.labelNodes) {
      this.labelNodes.attr('class', (d) => this.buildLabelClass(d.entry));
      this.updateLabels(this.currentTransform.k);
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
