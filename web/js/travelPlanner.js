/**
 * Interactive "Travel There" Multi-Modal Route Planner for AtlasQuest.
 * On user click, gets user location (or chosen starting city) and computes:
 *  - Real approximate road driving directions (via OSRM open routing, including car ferries)
 *  - Real multi-hop commercial flight paths (1, 2, 3, 4+ flights) computed via shortest-path
 *    routing over published commercial airline routes (OpenFlights + verified 2024–2026 carriers),
 *    showing actual operating airlines and EVERY layover airport — with ZERO fabricated clock times
 *  - Combined rail / ferry / microstate airport-transfer / polar-expedition itineraries
 * Zero API keys required; includes one-click links to live Google Flights, FlightConnections & Google Maps.
 */

import { escapeHtml } from './formatters.js?v=1.22.0';

// Exact coordinates [lat, lon] of the primary major city for large/spread-out countries
// so routing targets a real major city rather than a geographic country centroid.
const MAJOR_CITY_COORDS = {
  USA: [40.7128, -74.006],    // New York City
  CAN: [43.6532, -79.3832],   // Toronto
  MEX: [19.4326, -99.1332],   // Mexico City
  BRA: [-23.5505, -46.6333],  // São Paulo
  ARG: [-34.6037, -58.3816],  // Buenos Aires
  CHL: [-33.4489, -70.6693],  // Santiago
  PER: [-12.0464, -77.0428],  // Lima
  COL: [4.711, -74.0721],     // Bogotá
  VEN: [10.4806, -66.9036],   // Caracas
  ECU: [-2.1894, -79.8891],   // Guayaquil
  BOL: [-17.7833, -63.1821],  // Santa Cruz de la Sierra
  GBR: [51.5074, -0.1278],    // London
  FRA: [48.8566, 2.3522],     // Paris
  DEU: [52.52, 13.405],       // Berlin
  ESP: [40.4168, -3.7038],    // Madrid
  ITA: [41.9028, 12.4964],    // Rome
  POL: [52.2297, 21.0122],    // Warsaw
  UKR: [50.4501, 30.5234],    // Kyiv
  RUS: [55.7558, 37.6173],    // Moscow
  TUR: [41.0082, 28.9784],    // Istanbul
  GRC: [37.9838, 23.7275],    // Athens
  SWE: [59.3293, 18.0686],    // Stockholm
  NOR: [59.9139, 10.7522],    // Oslo
  FIN: [60.1699, 24.9384],    // Helsinki
  DNK: [55.6761, 12.5683],    // Copenhagen
  NLD: [52.3676, 4.9041],     // Amsterdam
  BEL: [50.8503, 4.3517],     // Brussels
  CHE: [47.3769, 8.5417],     // Zurich
  AUT: [48.2082, 16.3738],    // Vienna
  PRT: [38.7223, -9.1393],    // Lisbon
  IRL: [53.3498, -6.2603],    // Dublin
  ISL: [64.1466, -21.9426],   // Reykjavík
  VAT: [41.9029, 12.4534],    // Vatican City
  MCO: [43.7384, 7.4246],     // Monaco
  SMR: [43.9424, 12.4578],    // San Marino
  AND: [42.5063, 1.5218],     // Andorra la Vella
  LIE: [47.141, 9.5209],      // Vaduz
  GEO: [41.7151, 44.8271],    // Tbilisi
  ARM: [40.1792, 44.4991],    // Yerevan
  AZE: [40.4093, 49.8671],    // Baku
  EGY: [30.0444, 31.2357],    // Cairo
  MAR: [33.5731, -7.5898],    // Casablanca
  DZA: [36.7538, 3.0588],     // Algiers
  ZAF: [-26.2041, 28.0473],   // Johannesburg
  NGA: [6.5244, 3.3792],      // Lagos
  KEN: [-1.2921, 36.8219],    // Nairobi
  ETH: [9.03, 38.74],         // Addis Ababa
  TZA: [-6.7924, 39.2083],    // Dar es Salaam
  UGA: [0.3476, 32.5825],     // Kampala
  COD: [-4.4419, 15.2663],    // Kinshasa
  GHA: [5.6037, -0.187],      // Accra
  SEN: [14.7167, -17.4677],   // Dakar
  SAU: [24.7136, 46.6753],    // Riyadh
  ARE: [25.2048, 55.2708],    // Dubai
  ISR: [32.0853, 34.7818],    // Tel Aviv / Jerusalem
  IRN: [35.6892, 51.389],     // Tehran
  IRQ: [33.3152, 44.3661],    // Baghdad
  KAZ: [43.2389, 76.8897],    // Almaty
  UZB: [41.2995, 69.2401],    // Tashkent
  IND: [19.076, 72.8777],     // Mumbai
  PAK: [24.8607, 67.0011],    // Karachi
  BGD: [23.8103, 90.4125],    // Dhaka
  CHN: [31.2304, 121.4737],   // Shanghai
  JPN: [35.6762, 139.6503],   // Tokyo
  KOR: [37.5665, 126.978],    // Seoul
  TWN: [25.033, 121.5654],    // Taipei
  THA: [13.7563, 100.5018],   // Bangkok
  VNM: [10.8231, 106.6297],   // Ho Chi Minh City
  IDN: [-6.2088, 106.8456],   // Jakarta
  PHL: [14.5995, 120.9842],   // Manila / Quezon City
  MYS: [3.139, 101.6869],     // Kuala Lumpur
  SGP: [1.3521, 103.8198],    // Singapore
  AUS: [-33.8688, 151.2093],  // Sydney
  NZL: [-36.8485, 174.7633],  // Auckland
  GRL: [64.1814, -51.6941],   // Nuuk
  ATA: [-64.825, -62.85],     // Antarctic Peninsula (Palmer/Neko)
};

// Direct destination IATA overrides for special territories whose airport isn't in airports.list[0]
const DESTINATION_AIRPORT_OVERRIDES = {
  ALA: 'MHQ', // Mariehamn Airport, Åland Islands
  SJM: 'LYR', // Svalbard Airport, Longyearbyen
  DMA: 'DOM', // Douglas–Charles Airport (Dominica's main commercial airport)
  GRL: 'GOH', // Nuuk International Airport
};

// Microstate / suspended-airspace last-mile ground transfers from gateway airport
const MICROSTATE_GROUND_TRANSFERS = {
  VAT: { mode: '🚆', label: 'Leonardo Express Train + Rome Metro', fromIata: 'FCO', fromCity: 'Rome Fiumicino (FCO)', mins: 45, note: 'Direct 32-min airport train to Roma Termini, then Metro Line A to Ottaviano–San Pietro.' },
  MCO: { mode: '🚆', label: 'TER Coastal Train or Heli-Shuttle', fromIata: 'NCE', fromCity: 'Nice Côte d’Azur (NCE)', mins: 35, note: 'Scenic Mediterranean coastal rail along the French Riviera straight into Monaco–Monte-Carlo station.' },
  LIE: { mode: '🚆', label: 'SBB Swiss Train + LIEmobil Bus', fromIata: 'ZRH', fromCity: 'Zurich Airport (ZRH)', mins: 105, note: 'Direct Swiss intercity train to Sargans or Buchs, then a 15-min cross-border bus into Vaduz.' },
  AND: { mode: '🚌', label: 'Pyrenees Direct Shuttle Bus', fromIata: 'BCN', fromCity: 'Barcelona–El Prat (BCN)', mins: 185, note: 'Comfortable mountain coach through the Pyrenees straight to Andorra la Vella.' },
  SMR: { mode: '🚌', label: 'Regional Train + Mountain Bus', fromIata: 'BLQ', fromCity: 'Bologna (BLQ) / Rimini', mins: 90, note: 'Italian regional rail to Rimini followed by a 45-min uphill coach onto Mount Titano.' },
  UKR: { mode: '🚆', label: 'International Overnight Train (Warsaw / Przemyśl → Kyiv)', fromIata: 'WAW', fromCity: 'Warsaw Chopin (WAW), Poland', mins: 840, note: 'Ukraine’s civil airspace is closed; travelers fly to Warsaw (WAW) or Rzeszów (RZE) in Poland and continue by rail into Ukraine.' },
  PSE: { mode: '🚌', label: 'Overland Border Transfer via Amman / Tel Aviv', fromIata: 'AMM', fromCity: 'Amman Queen Alia (AMM), Jordan', mins: 150, note: 'Palestine has no operating commercial airport; travelers fly into Amman (AMM) or Tel Aviv (TLV) and cross overland.' },
};

// Remote polar / supply-vessel / restricted expedition itineraries
const EXPEDITION_DESTINATIONS = {
  ATA: { gatewayIata: 'USH', gatewayName: 'Ushuaia, Argentina', vessel: 'Ice-Class Expedition Ship across the Drake Passage', seaHours: 48, note: 'Most travelers fly via Buenos Aires to Ushuaia ("End of the World") and sail ~2 days across the Drake Passage to the Antarctic Peninsula (Nov–Mar season).' },
  SGS: { gatewayIata: 'USH', gatewayName: 'Ushuaia, Argentina', vessel: 'Polar Expedition Vessel across the South Atlantic', seaHours: 84, note: 'No airstrip exists on South Georgia—visitors sail ~3.5 days by expedition ship from Ushuaia or the Falkland Islands.' },
  PCN: { gatewayIata: 'GMR', gatewayName: 'Mangareva (Gambier Islands), French Polynesia', vessel: 'MV Silver Supporter Supply Ship', seaHours: 32, note: 'Pitcairn has no airport! Fly via Tahiti (PPT) to Mangareva (GMR), then sail ~32 hours across the open South Pacific aboard the MV Silver Supporter.' },
  TKL: { gatewayIata: 'APW', gatewayName: 'Apia, Samoa', vessel: 'MV Mataliki / Tokelau Passenger Ferry', seaHours: 28, note: 'Tokelau has no airport—travelers fly into Apia, Samoa (APW) and sail ~24–30 hours north to the atolls.' },
  BVT: { gatewayIata: 'CPT', gatewayName: 'Cape Town, South Africa', vessel: 'Polar Research Vessel (Permit Only)', seaHours: 132, note: 'Earth’s most remote island is an uninhabited Norwegian nature reserve ~2,500 km southwest of Cape Town—accessible only by research ship + helicopter.' },
  HMD: { gatewayIata: 'PER', gatewayName: 'Perth / Fremantle, Australia', vessel: 'Southern Ocean Research Vessel (Permit Only)', seaHours: 240, note: 'Uninhabited sub-Antarctic volcanic islands ~4,100 km southwest of Perth—reachable only by a 10-day Southern Ocean voyage with an Australian scientific permit.' },
  ATF: { gatewayIata: 'RUN', gatewayName: 'Saint-Denis, Réunion Island', vessel: 'French Polar Supply Ship Marion Dufresne', seaHours: 144, note: 'Only reachable aboard the French research/supply ship Marion Dufresne departing Réunion ~4 times a year.' },
  UMI: { gatewayIata: 'HNL', gatewayName: 'Honolulu, Hawaii', vessel: 'Chartered Wildlife Research Flight / Vessel (Permit Only)', seaHours: 48, note: 'Protected U.S. Pacific marine wildlife refuges—general tourism is closed; only researchers & conservation teams visit from Honolulu.' },
  IOT: { gatewayIata: 'SIN', gatewayName: 'Singapore (Restricted Access)', vessel: 'Authorized Military / Scientific Charter Only', seaHours: 72, note: 'Diego Garcia is a restricted UK–US naval facility with no commercial public flights; general tourism is not permitted.' },
};

const QUICK_START_CITIES = [
  { label: 'New York', lat: 40.7128, lon: -74.006 },
  { label: 'Denver', lat: 39.7392, lon: -104.9903 },
  { label: 'Los Angeles', lat: 34.0522, lon: -118.2437 },
  { label: 'London', lat: 51.5074, lon: -0.1278 },
  { label: 'Tokyo', lat: 35.6762, lon: 139.6503 },
  { label: 'Sydney', lat: -33.8688, lon: 151.2093 },
];

// Remember user's last resolved origin & lazy-loaded real commercial airline route graph
let cachedUserOrigin = null;
let flightGraphPromise = null;

function loadFlightGraph() {
  if (!flightGraphPromise) {
    flightGraphPromise = fetch('data/flight-routes.json?v=1.22.0')
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .catch((err) => {
        flightGraphPromise = null;
        throw err;
      });
  }
  return flightGraphPromise;
}

function toRad(deg) {
  return (deg * Math.PI) / 180;
}

function haversineKm(lat1, lon1, lat2, lon2) {
  const R = 6371;
  const dLat = toRad(lat2 - lat1);
  const dLon = toRad(lon2 - lon1);
  const a = Math.sin(dLat / 2) ** 2 + Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLon / 2) ** 2;
  return 2 * R * Math.asin(Math.min(1, Math.sqrt(a)));
}

function formatDistance(km, unitSystem) {
  if (unitSystem === 'imperial') {
    const mi = Math.round(km * 0.621371);
    return `${mi.toLocaleString('en-US')} mi`;
  }
  return `${Math.round(km).toLocaleString('en-US')} km`;
}

function formatDuration(totalMinutes) {
  const mins = Math.max(1, Math.round(totalMinutes));
  const days = Math.floor(mins / (60 * 24));
  const hrs = Math.floor((mins % (60 * 24)) / 60);
  const rem = mins % 60;
  if (days >= 2) return `${days}d ${hrs}h`;
  if (days === 1 && hrs >= 12) return `${days}d ${hrs}h`;
  const totalHrs = Math.floor(mins / 60);
  if (totalHrs === 0) return `${rem} min`;
  return rem > 0 ? `${totalHrs} hr ${rem} min` : `${totalHrs} hr`;
}

function estimateFlightMinutes(distKm) {
  const cruiseKmh = distKm < 900 ? 680 : distKm < 3200 ? 800 : 855;
  return Math.round((distKm / cruiseKmh) * 60 + 35);
}

/**
 * Find the best nearby commercial airport in the real 2,188-airport route graph.
 * Prefers well-connected commercial hubs when a small regional strip is within the same metro area.
 */
function findNearestOriginAirport(graph, lat, lon) {
  const candidates = [];
  for (const [iata, info] of Object.entries(graph.airports)) {
    const deg = Object.keys(graph.routes[iata] || {}).length;
    if (deg < 2) continue;
    const distKm = haversineKm(lat, lon, info[2], info[3]);
    if (distKm <= 380) {
      candidates.push({ iata, city: info[0], country: info[1], lat: info[2], lon: info[3], distKm, deg });
    }
  }
  if (!candidates.length) {
    // Fallback: closest commercial airport anywhere on Earth
    let best = null;
    for (const [iata, info] of Object.entries(graph.airports)) {
      const deg = Object.keys(graph.routes[iata] || {}).length;
      if (deg < 1) continue;
      const distKm = haversineKm(lat, lon, info[2], info[3]);
      if (!best || distKm < best.distKm) {
        best = { iata, city: info[0], country: info[1], lat: info[2], lon: info[3], distKm, deg };
      }
    }
    return best;
  }
  // Prefer major commercial airport within reasonable drive over tiny 2-route commuter fields
  candidates.sort((a, b) => {
    const scoreA = a.distKm - Math.min(a.deg, 60) * 1.1;
    const scoreB = b.distKm - Math.min(b.deg, 60) * 1.1;
    return scoreA - scoreB;
  });
  return candidates[0];
}

/**
 * Resolve the destination's real commercial IATA airport in the route graph.
 */
function findDestinationAirport(graph, dest, country) {
  const micro = MICROSTATE_GROUND_TRANSFERS[country.iso3];
  if (micro && graph.airports[micro.fromIata]) {
    const info = graph.airports[micro.fromIata];
    return { iata: micro.fromIata, city: info[0], country: info[1], lat: info[2], lon: info[3] };
  }
  const override = DESTINATION_AIRPORT_OVERRIDES[country.iso3];
  if (override && graph.airports[override]) {
    const info = graph.airports[override];
    return { iata: override, city: info[0], country: info[1], lat: info[2], lon: info[3] };
  }
  // Check country's listed airports in priority order
  for (const ap of country.airports?.list || []) {
    if (ap.iata && graph.airports[ap.iata]) {
      const info = graph.airports[ap.iata];
      return { iata: ap.iata, city: info[0], country: info[1], lat: info[2], lon: info[3] };
    }
  }
  // Nearest commercial airport to destination coordinates
  let best = null;
  for (const [iata, info] of Object.entries(graph.airports)) {
    const distKm = haversineKm(dest.lat, dest.lon, info[2], info[3]);
    if (!best || distKm < best.distKm) {
      best = { iata, city: info[0], country: info[1], lat: info[2], lon: info[3], distKm };
    }
  }
  return best;
}

/**
 * Real shortest-path Dijkstra over published nonstop commercial airline routes.
 * Finds actual 1-, 2-, 3-, 4-, or 5-flight itineraries minimizing total flight + layover time.
 */
function findRealFlightPath(graph, srcIata, dstIata) {
  if (!srcIata || !dstIata || srcIata === dstIata) return null;
  if (!graph.airports[srcIata] || !graph.airports[dstIata]) return null;

  const dist = new Map([[srcIata, 0]]);
  const prev = new Map();
  const hopsMap = new Map([[srcIata, 0]]);
  const visited = new Set();

  // Lightweight binary min-heap for fast browser Dijkstra (~5–15 ms over 2,188 nodes!)
  const heap = [[0, 0, srcIata]];
  const push = (item) => {
    heap.push(item);
    let i = heap.length - 1;
    while (i > 0) {
      const p = (i - 1) >> 1;
      if (heap[p][0] <= heap[i][0]) break;
      [heap[p], heap[i]] = [heap[i], heap[p]];
      i = p;
    }
  };
  const pop = () => {
    const top = heap[0];
    const last = heap.pop();
    if (heap.length > 0) {
      heap[0] = last;
      let i = 0;
      const n = heap.length;
      while (true) {
        let smallest = i;
        const l = 2 * i + 1;
        const r = 2 * i + 2;
        if (l < n && heap[l][0] < heap[smallest][0]) smallest = l;
        if (r < n && heap[r][0] < heap[smallest][0]) smallest = r;
        if (smallest === i) break;
        [heap[i], heap[smallest]] = [heap[smallest], heap[i]];
        i = smallest;
      }
    }
    return top;
  };

  while (heap.length > 0) {
    const [cost, hops, u] = pop();
    if (visited.has(u)) continue;
    visited.add(u);
    if (u === dstIata) break;
    if (hops >= 5) continue;

    const uInfo = graph.airports[u];
    const neighbors = graph.routes[u];
    if (!neighbors) continue;

    for (const v of Object.keys(neighbors)) {
      if (visited.has(v)) continue;
      const vInfo = graph.airports[v];
      if (!vInfo) continue;
      const legKm = haversineKm(uInfo[2], uInfo[3], vInfo[2], vInfo[3]);
      const legMin = estimateFlightMinutes(legKm);
      // Realistic connection penalty so routing prefers fewest stops unless detour is huge
      const layoverPenalty = hops > 0 ? 165 : 0;
      const nextCost = cost + legMin + layoverPenalty;
      if (nextCost < (dist.get(v) ?? Infinity)) {
        dist.set(v, nextCost);
        prev.set(v, u);
        hopsMap.set(v, hops + 1);
        push([nextCost, hops + 1, v]);
      }
    }
  }

  if (!prev.has(dstIata)) return null;
  const path = [];
  let cur = dstIata;
  while (cur) {
    path.push(cur);
    cur = prev.get(cur);
  }
  path.reverse();
  return path;
}

/**
 * Convert a verified airport path [A, B, C, D] into detailed flight + layover leg objects
 * with REAL operating carrier names and EVERY layover explicitly listed (ZERO fake clock times!).
 */
function buildFlightSegmentsFromPath(graph, path, unitSystem) {
  const legs = [];
  let totalFlightMin = 0;
  let totalLayoverMin = 0;
  let totalFlightKm = 0;
  const layoverAirports = [];

  for (let i = 0; i < path.length - 1; i++) {
    const fromCode = path[i];
    const toCode = path[i + 1];
    const fromInfo = graph.airports[fromCode];
    const toInfo = graph.airports[toCode];
    const legKm = haversineKm(fromInfo[2], fromInfo[3], toInfo[2], toInfo[3]);
    const legMin = estimateFlightMinutes(legKm);
    totalFlightMin += legMin;
    totalFlightKm += legKm;

    const carrierCodes = graph.routes[fromCode]?.[toCode] || [];
    const carrierNames = carrierCodes
      .map((c) => graph.airlines[c] || c)
      .filter(Boolean)
      .slice(0, 3);
    const carrierLine = carrierNames.length
      ? `Published carrier${carrierNames.length > 1 ? 's' : ''}: ${carrierNames.join(', ')}`
      : 'Published commercial corridor';

    const flightNum = i + 1;
    const labelPrefix = path.length === 2 ? 'Nonstop Flight' : `Flight ${flightNum} of ${path.length - 1}`;

    legs.push({
      kind: 'flight',
      icon: '✈️',
      title: `${labelPrefix}: ${fromCode} (${fromInfo[0]}) → ${toCode} (${toInfo[0]})`,
      detail: `${carrierLine} • ~${formatDuration(legMin)} flying time (${formatDistance(legKm, unitSystem)})`,
    });

    // Insert an explicit, clearly highlighted Layover card between EVERY consecutive pair of flights!
    if (i < path.length - 2) {
      const nextCode = path[i + 2];
      const nextInfo = graph.airports[nextCode];
      const isDomesticTransfer = fromInfo[1] === toInfo[1] && toInfo[1] === nextInfo[1];
      const estLayoverMin = isDomesticTransfer ? 105 : 150;
      const layoverRange = isDomesticTransfer ? '1.5–2.5 hr' : '2–3.5 hr';
      totalLayoverMin += estLayoverMin;
      layoverAirports.push(`${toInfo[0]} (${toCode})`);

      legs.push({
        kind: 'layover',
        icon: '⏱️',
        title: `Layover ${i + 1} in ${toInfo[0]}, ${toInfo[1]} (${toCode})`,
        detail: `Plan ~${layoverRange} for ${isDomesticTransfer ? 'domestic connection & gate change' : 'international transfer, security & customs'} — check live schedules below for exact connection times`,
      });
    }
  }

  return {
    legs,
    flightCount: path.length - 1,
    layoverCount: Math.max(0, path.length - 2),
    layoverAirports,
    totalFlightMin,
    totalLayoverMin,
    totalDurationMin: totalFlightMin + totalLayoverMin,
    totalFlightKm,
  };
}

function getDestinationInfo(country) {
  const city = country.largestCity?.name || country.capital?.name || country.name;
  const coords = MAJOR_CITY_COORDS[country.iso3] || country.coordinates || [0, 0];
  const ap = (country.airports?.list && country.airports.list[0]) || null;
  return {
    city,
    countryName: country.name,
    lat: coords[0],
    lon: coords[1],
    airport: ap,
    hasDomesticAirport: country.airports?.hasDomesticAirport !== false,
  };
}

async function reverseGeocode(lat, lon) {
  try {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), 5000);
    const res = await fetch(
      `https://api.bigdatacloud.net/data/reverse-geocode-client?latitude=${encodeURIComponent(lat)}&longitude=${encodeURIComponent(lon)}&localityLanguage=en`,
      { signal: ctrl.signal }
    );
    clearTimeout(t);
    if (!res.ok) throw new Error('Reverse geocode error');
    const data = await res.json();
    const city = data.city || data.locality || data.principalSubdivision || 'Your Location';
    const region = data.principalSubdivision && data.principalSubdivision !== city ? `, ${data.principalSubdivision}` : '';
    const country = data.countryName ? `, ${data.countryName}` : '';
    return { label: `${city}${region}${country}`, countryCode: data.countryCode || '' };
  } catch {
    return { label: `${lat.toFixed(2)}°, ${lon.toFixed(2)}°`, countryCode: '' };
  }
}

async function geocodeCityQuery(query) {
  const res = await fetch(
    `https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(query)}&count=1&language=en&format=json`
  );
  if (!res.ok) throw new Error('City lookup failed');
  const data = await res.json();
  const hit = data.results?.[0];
  if (!hit) return null;
  const parts = [hit.name, hit.admin1, hit.country].filter(Boolean);
  return {
    lat: hit.latitude,
    lon: hit.longitude,
    label: parts.join(', '),
    countryCode: hit.country_code || '',
  };
}

/**
 * Query open OSRM routing server for real approximate road driving directions (including ferries!).
 */
async function fetchOsrmDrivingRoute(oLat, oLon, dLat, dLon) {
  try {
    const ctrl = new AbortController();
    const t = setTimeout(() => ctrl.abort(), 8000);
    const url = `https://router.project-osrm.org/route/v1/driving/${oLon.toFixed(5)},${oLat.toFixed(5)};${dLon.toFixed(5)},${dLat.toFixed(5)}?overview=false&steps=true`;
    const res = await fetch(url, { signal: ctrl.signal });
    clearTimeout(t);
    if (!res.ok) return null;
    const data = await res.json();
    if (data.code !== 'Ok' || !data.routes?.length) return null;

    const route = data.routes[0];
    const distKm = route.distance / 1000;
    const durationMin = route.duration / 60;
    const rawSteps = route.legs?.[0]?.steps || [];

    const keySteps = [];
    let hasFerry = false;
    for (const s of rawSteps) {
      const mode = s.mode || 'driving';
      if (mode === 'ferry') hasFerry = true;
      const roadName = (s.ref || s.name || '').trim();
      const sKm = (s.distance || 0) / 1000;
      const mType = s.maneuver?.type || '';
      const mod = s.maneuver?.modifier || '';
      if (mType === 'arrive') continue;

      if (mode === 'ferry') {
        keySteps.push({
          icon: '⛴️',
          text: `Board car ferry${roadName ? ` (${roadName})` : ''}`,
          km: sKm,
        });
        continue;
      }

      const minKeepKm = distKm > 400 ? 15 : distKm > 80 ? 4 : 0.8;
      if (keySteps.length === 0 || sKm >= minKeepKm) {
        const prev = keySteps[keySteps.length - 1];
        if (prev && prev.road && roadName && prev.road === roadName) {
          prev.km += sKm;
        } else {
          const action = mType === 'depart'
            ? 'Depart via'
            : mod
              ? `Continue ${mod} onto`
              : 'Continue onto';
          keySteps.push({
            icon: '🛣️',
            road: roadName,
            text: roadName ? `${action} ${roadName}` : `${action} regional highway`,
            km: sKm,
          });
        }
      }
    }

    const summarized = keySteps.length > 7
      ? [
          keySteps[0],
          ...keySteps
            .slice(1, -1)
            .sort((a, b) => (b.icon === '⛴️' ? 99999 : b.km) - (a.icon === '⛴️' ? 99999 : a.km))
            .slice(0, 5),
          keySteps[keySteps.length - 1],
        ]
      : keySteps;

    return { distKm, durationMin, hasFerry, steps: summarized };
  } catch {
    return null;
  }
}

/**
 * Compute real multi-hop commercial flight itinerary from the published airline route graph.
 * Shows ALL flights (1, 2, 3, 4+) and EVERY layover — never fabricates departure clock times!
 */
function buildFlightItinerary(graph, origin, dest, country, unitSystem) {
  if (!graph || country.iso3 === 'CRM') return null;

  const origAp = findNearestOriginAirport(graph, origin.lat, origin.lon);
  const destAp = findDestinationAirport(graph, dest, country);
  if (!origAp || !destAp) return null;

  const directKm = haversineKm(origAp.lat, origAp.lon, destAp.lat, destAp.lon);
  if (origAp.iata === destAp.iata || directKm < 140) return null;

  const path = findRealFlightPath(graph, origAp.iata, destAp.iata);
  if (!path) return null;

  const micro = MICROSTATE_GROUND_TRANSFERS[country.iso3];
  const destAirportLabel = micro
    ? micro.fromCity
    : `${destAp.city} (${destAp.iata})`;

  const legs = [];

  // Airport access leg if user is > 18 km from nearest commercial airport
  if (origAp.distKm > 18) {
    legs.push({
      kind: 'ground',
      icon: '🚗',
      title: `Airport Access to ${origAp.city} (${origAp.iata})`,
      detail: `${formatDistance(origAp.distKm, unitSystem)} (~${formatDuration((origAp.distKm / 65) * 60)} drive / rail)`,
    });
  }

  const segs = buildFlightSegmentsFromPath(graph, path, unitSystem);
  legs.push(...segs.legs);

  let totalDurationMin = segs.totalDurationMin;

  // Final transfer leg for microstates / suspended-airspace rail gateways / standard airport transit
  if (micro) {
    totalDurationMin += micro.mins + 45;
    legs.push({
      kind: 'layover',
      icon: '⏱️',
      title: `Airport Arrival & Customs Transfer at ${micro.fromCity}`,
      detail: 'Plan ~45–60 min for baggage claim, passport control & boarding onward ground transit',
    });
    legs.push({
      kind: 'ground',
      icon: micro.mode,
      title: `${micro.label} → ${dest.city}`,
      detail: `Est. ${formatDuration(micro.mins)} • ${micro.note}`,
    });
  } else {
    legs.push({
      kind: 'ground',
      icon: '🚆',
      title: `Local Transit from ${destAirportLabel} to central ${dest.city}`,
      detail: 'Est. 30–50 min airport rail, bus, or taxi',
    });
  }

  const flightsUrl = `https://www.google.com/travel/flights?q=${encodeURIComponent(`Flights from ${origAp.iata} to ${destAp.iata}`)}`;
  const connectionsUrl = `https://www.flightconnections.com/flights-from-${origAp.iata.toLowerCase()}-to-${destAp.iata.toLowerCase()}`;

  const stopsLabel = segs.layoverCount === 0
    ? '1 flight (Nonstop)'
    : `${segs.flightCount} flights • ${segs.layoverCount} ${segs.layoverCount === 1 ? 'layover' : 'layovers'}`;

  return {
    origIata: origAp.iata,
    origCity: origAp.city,
    destIata: destAp.iata,
    destAirportLabel,
    directKm,
    flightCount: segs.flightCount,
    layoverCount: segs.layoverCount,
    layoverAirports: segs.layoverAirports,
    totalDurationMin,
    stopsLabel,
    legs,
    flightsUrl,
    connectionsUrl,
  };
}

/**
 * Build an optional Combined Rail & Ferry itinerary when origin & destination share
 * a rail-connected region (Europe, East Asia, North America) or short maritime strait.
 */
function buildRailFerryOption(origin, dest, country, drivingRoute, directKm) {
  if (directKm < 60 || directKm > 2100) return null;

  const isEuroOrigin = origin.lat >= 35 && origin.lat <= 71 && origin.lon >= -11 && origin.lon <= 40;
  const isEuroDest = dest.lat >= 35 && dest.lat <= 71 && dest.lon >= -11 && dest.lon <= 40;
  const isEastAsia = origin.lat >= 22 && origin.lat <= 46 && origin.lon >= 100 && origin.lon <= 146
    && dest.lat >= 22 && dest.lat <= 46 && dest.lon >= 100 && dest.lon <= 146;
  const isNorthAm = origin.lat >= 24 && origin.lat <= 55 && origin.lon >= -130 && origin.lon <= -60
    && dest.lat >= 24 && dest.lat <= 55 && dest.lon >= -130 && dest.lon <= -60;

  if (!isEuroOrigin && !isEastAsia && !isNorthAm) return null;
  if (isEuroOrigin && !isEuroDest) return null;

  const involvesUkOrIre = country.iso3 === 'GBR' || country.iso3 === 'IRL'
    || (origin.lat >= 49.8 && origin.lat <= 59 && origin.lon >= -10.5 && origin.lon <= 2);
  const involvesIslandFerry = drivingRoute?.hasFerry
    || country.iso3 === 'IRL'
    || country.iso3 === 'MLT'
    || country.iso3 === 'CYP'
    || country.iso3 === 'JPN'
    || country.iso3 === 'TWN';

  const avgRailKmh = isEastAsia ? 210 : isEuroOrigin ? 145 : 95;
  const railMin = Math.round(((directKm * 1.18) / avgRailKmh) * 60 + (involvesIslandFerry ? 90 : 35));
  const legs = [];

  if (isEuroOrigin && isEuroDest) {
    if (involvesUkOrIre && country.iso3 !== 'GBR' && origin.countryCode === 'GB') {
      legs.push({ icon: '🚆', title: 'High-Speed Eurostar through the Channel Tunnel', detail: 'London St Pancras → Paris / Brussels / Amsterdam (~2 hr 15 min)' });
      legs.push({ icon: '🚄', title: `European Intercity / High-Speed Rail → ${dest.city}`, detail: `Est. total rail journey ${formatDuration(railMin)}` });
    } else if (country.iso3 === 'GBR' && origin.countryCode !== 'GB') {
      legs.push({ icon: '🚄', title: 'European Rail to Paris / Brussels', detail: 'Connect to Eurostar international terminal' });
      legs.push({ icon: '🚆', title: 'Eurostar Channel Tunnel Train → London St Pancras', detail: `Est. total journey ${formatDuration(railMin)}` });
    } else if (involvesIslandFerry) {
      legs.push({ icon: '🚆', title: 'Regional Rail to Nearest Port City', detail: 'Connect to maritime passenger terminal' });
      legs.push({ icon: '⛴️', title: `Passenger / Roll-On Ferry Crossing → ${country.name}`, detail: `Est. combined rail + ferry time ${formatDuration(railMin)}` });
    } else {
      legs.push({ icon: '🚄', title: `Intercity / High-Speed Rail Corridor → ${dest.city}`, detail: `Scenic cross-border train route (~${formatDuration(railMin)})` });
    }
    const micro = MICROSTATE_GROUND_TRANSFERS[country.iso3];
    if (micro) {
      legs.push({ icon: micro.mode, title: `Final Connection: ${micro.label}`, detail: micro.note });
    }
  } else if (isEastAsia) {
    if (involvesIslandFerry) {
      legs.push({ icon: '🚄', title: 'High-Speed Rail (Shinkansen / KTX / HSR) to Port', detail: 'Fast bullet train to coastal ferry port (e.g., Busan / Fukuoka)' });
      legs.push({ icon: '⛴️', title: `High-Speed Hydrofoil / Ferry → ${dest.city}`, detail: `Est. combined rail + sea journey ${formatDuration(railMin)}` });
    } else {
      legs.push({ icon: '🚄', title: `High-Speed Bullet Rail → ${dest.city}`, detail: `Est. ${formatDuration(railMin)}` });
    }
  } else if (isNorthAm && directKm <= 1200 && drivingRoute) {
    legs.push({ icon: '🚆', title: `Intercity Passenger Rail (Amtrak / VIA Rail) & Bus → ${dest.city}`, detail: `Est. ${formatDuration(railMin)} (lower-emission ground alternative)` });
  } else {
    return null;
  }

  return {
    title: involvesIslandFerry ? 'Combined Rail & Ferry Route' : 'High-Speed / Intercity Rail Route',
    durationMin: railMin,
    legs,
  };
}

/**
 * Build Expedition itinerary for Antarctica, Pitcairn, Tokelau, Bouvet, South Georgia, etc.
 * Reuses the REAL commercial airline graph to display EVERY flight & layover to the embarkation port!
 */
function buildExpeditionItinerary(graph, origin, country, unitSystem) {
  const exp = EXPEDITION_DESTINATIONS[country.iso3];
  if (!exp) return null;

  const origAp = graph ? findNearestOriginAirport(graph, origin.lat, origin.lon) : null;
  const legs = [];
  let airDurationMin = 0;
  let flightSummary = '';

  if (origAp && graph?.airports[exp.gatewayIata] && origAp.iata !== exp.gatewayIata) {
    if (origAp.distKm > 18) {
      legs.push({
        kind: 'ground',
        icon: '🚗',
        title: `Airport Access to ${origAp.city} (${origAp.iata})`,
        detail: `${formatDistance(origAp.distKm, unitSystem)} (~${formatDuration((origAp.distKm / 65) * 60)} drive / rail)`,
      });
    }
    const path = findRealFlightPath(graph, origAp.iata, exp.gatewayIata);
    if (path) {
      const segs = buildFlightSegmentsFromPath(graph, path, unitSystem);
      legs.push(...segs.legs);
      airDurationMin = segs.totalDurationMin;
      flightSummary = `${segs.flightCount} ${segs.flightCount === 1 ? 'flight' : 'flights'} (${segs.layoverCount} ${segs.layoverCount === 1 ? 'layover' : 'layovers'}) + Vessel`;
    }
  }

  legs.push({
    kind: 'layover',
    icon: '⏱️',
    title: `Port Embarkation Stay in ${exp.gatewayName} (${exp.gatewayIata})`,
    detail: 'Plan at least 1 overnight stay before vessel embarkation for weather buffers & port check-in',
  });
  legs.push({
    kind: 'sea',
    icon: '🚢',
    title: exp.vessel,
    detail: `Est. ${formatDuration(exp.seaHours * 60)} ocean voyage to ${country.name}`,
  });

  const origCode = origAp?.iata || 'JFK';
  const flightsUrl = `https://www.google.com/travel/flights?q=${encodeURIComponent(`Flights from ${origCode} to ${exp.gatewayIata}`)}`;

  return {
    gatewayName: exp.gatewayName,
    gatewayIata: exp.gatewayIata,
    totalDurationMin: airDurationMin + 12 * 60 + exp.seaHours * 60,
    flightSummary: flightSummary || 'Air + Expedition Vessel',
    note: exp.note,
    flightsUrl,
    legs,
  };
}

function renderLegList(legs) {
  return `
    <ol class="travel-legs">
      ${legs
        .map(
          (leg) => `
            <li class="travel-leg${leg.kind === 'layover' ? ' is-layover' : ''}">
              <span class="travel-leg-icon" aria-hidden="true">${leg.icon}</span>
              <div>
                <div class="travel-leg-title">${escapeHtml(leg.title)}</div>
                <div class="travel-leg-detail">${escapeHtml(leg.detail)}</div>
              </div>
            </li>
          `
        )
        .join('')}
    </ol>
  `;
}

/**
 * Mount the interactive "Travel There" planner inside #country-travel-root.
 */
export function mountTravelPlanner({ rootEl, country, unitSystem }) {
  if (!rootEl) return;
  const dest = getDestinationInfo(country);

  function renderInitial() {
    rootEl.innerHTML = `
      <div class="travel-intro">
        <p class="travel-lead">
          Want to see how you&rsquo;d actually get to <strong>${escapeHtml(dest.city)}, ${escapeHtml(country.name)}</strong>?
          Share your location (or pick a starting city) to see real published multi-stop airline connections with every layover, approximate driving directions, or rail &amp; ferry routes!
        </p>
        <div class="travel-launch-row">
          <button type="button" id="travel-geolocate-btn" class="travel-primary-btn">
            <span aria-hidden="true">📍</span> Travel There from My Location
          </button>
          ${
            cachedUserOrigin
              ? `<button type="button" id="travel-cached-btn" class="travel-secondary-btn">
                   Reuse ${escapeHtml(cachedUserOrigin.label.split(',')[0])}
                 </button>`
              : ''
          }
        </div>
        <div class="travel-manual-wrap">
          <span class="travel-manual-label">Or start from any city:</span>
          <form id="travel-city-form" class="travel-city-form">
            <input id="travel-city-input" type="text" placeholder="e.g. Denver, Boise, Toronto, London, Tokyo..." aria-label="Starting city" />
            <button type="submit" class="travel-go-btn">Route &rarr;</button>
          </form>
          <div class="travel-quick-chips">
            ${QUICK_START_CITIES.map(
              (c) => `<button type="button" class="travel-chip" data-lat="${c.lat}" data-lon="${c.lon}" data-label="${escapeHtml(c.label)}">${escapeHtml(c.label)}</button>`
            ).join('')}
          </div>
        </div>
        <div id="travel-status" class="travel-status" hidden></div>
      </div>
    `;

    const statusEl = rootEl.querySelector('#travel-status');
    const showStatus = (msg, isError = false) => {
      if (!statusEl) return;
      statusEl.textContent = msg;
      statusEl.className = `travel-status${isError ? ' is-error' : ''}`;
      statusEl.hidden = false;
    };

    rootEl.querySelector('#travel-geolocate-btn')?.addEventListener('click', () => {
      if (!navigator.geolocation) {
        showStatus('Location services are not available in this browser — enter a starting city below!', true);
        return;
      }
      showStatus('📡 Finding your location and routing across real airline networks...');
      navigator.geolocation.getCurrentPosition(
        async (pos) => {
          const lat = pos.coords.latitude;
          const lon = pos.coords.longitude;
          const geo = await reverseGeocode(lat, lon);
          const origin = { lat, lon, label: geo.label, countryCode: geo.countryCode };
          cachedUserOrigin = origin;
          await computeAndRender(origin);
        },
        (err) => {
          const reason = err.code === 1
            ? 'Location permission was declined — no problem! Pick or type any starting city below.'
            : 'Could not detect GPS location right now — pick or type any starting city below.';
          showStatus(reason, true);
        },
        { enableHighAccuracy: false, timeout: 10000, maximumAge: 300000 }
      );
    });

    rootEl.querySelector('#travel-cached-btn')?.addEventListener('click', async () => {
      if (cachedUserOrigin) {
        showStatus(`🧭 Computing real multi-stop routes from ${cachedUserOrigin.label}...`);
        await computeAndRender(cachedUserOrigin);
      }
    });

    rootEl.querySelector('#travel-city-form')?.addEventListener('submit', async (e) => {
      e.preventDefault();
      const q = rootEl.querySelector('#travel-city-input')?.value?.trim();
      if (!q) return;
      showStatus(`🔍 Finding "${q}" and checking real commercial airline connections...`);
      try {
        const origin = await geocodeCityQuery(q);
        if (!origin) {
          showStatus(`Could not find "${q}" — try a major city name like "Denver", "Chicago", or "Paris".`, true);
          return;
        }
        cachedUserOrigin = origin;
        await computeAndRender(origin);
      } catch {
        showStatus('City lookup failed — try one of the quick-pick cities below.', true);
      }
    });

    rootEl.querySelectorAll('.travel-chip').forEach((chip) => {
      chip.addEventListener('click', async () => {
        const lat = parseFloat(chip.getAttribute('data-lat'));
        const lon = parseFloat(chip.getAttribute('data-lon'));
        const label = chip.getAttribute('data-label') || 'Selected City';
        showStatus(`🧭 Computing real multi-stop routes from ${label}...`);
        const geo = await reverseGeocode(lat, lon);
        const origin = { lat, lon, label: geo.label || label, countryCode: geo.countryCode };
        cachedUserOrigin = origin;
        await computeAndRender(origin);
      });
    });
  }

  async function computeAndRender(origin) {
    const directKm = haversineKm(origin.lat, origin.lon, dest.lat, dest.lon);
    const mapsBase = `https://www.google.com/maps/dir/?api=1&origin=${encodeURIComponent(`${origin.lat.toFixed(4)},${origin.lon.toFixed(4)}`)}&destination=${encodeURIComponent(`${dest.city}, ${country.name}`)}`;

    // Load the real published airline route network in parallel with any OSRM road check
    const graphPromise = loadFlightGraph().catch(() => null);

    // 1. Already right there!
    if (directKm < 35) {
      rootEl.innerHTML = `
        <div class="travel-header-bar">
          <div>
            <div class="travel-route-title">📍 ${escapeHtml(origin.label)} &rarr; ${escapeHtml(dest.city)}</div>
            <div class="travel-route-sub">Straight-line distance: ${escapeHtml(formatDistance(directKm, unitSystem))}</div>
          </div>
          <button type="button" id="travel-change-origin" class="travel-reset-btn">Change Start</button>
        </div>
        <div class="travel-option-card recommended">
          <div class="travel-opt-head">
            <span class="travel-opt-badge">🎉 You&rsquo;re Already Nearby!</span>
            <strong>Local Drive or Transit (~${formatDuration(Math.max(10, (directKm / 40) * 60))})</strong>
          </div>
          <p class="travel-opt-note">You are within ${escapeHtml(formatDistance(directKm, unitSystem))} of ${escapeHtml(dest.city)}! A quick local car ride, bus, or metro will get you right to the center.</p>
          <div class="travel-links-row">
            <a class="travel-ext-link" href="${mapsBase}&travelmode=driving" target="_blank" rel="noopener noreferrer">🚗 Open Local Directions in Google Maps &nearr;</a>
          </div>
        </div>
      `;
      rootEl.querySelector('#travel-change-origin')?.addEventListener('click', renderInitial);
      return;
    }

    const graph = await graphPromise;

    // 2. Remote polar / supply-vessel / restricted expedition destination
    const expedition = buildExpeditionItinerary(graph, origin, country, unitSystem);
    if (expedition) {
      rootEl.innerHTML = `
        <div class="travel-header-bar">
          <div>
            <div class="travel-route-title">🧭 ${escapeHtml(origin.label)} &rarr; ${escapeHtml(country.name)}</div>
            <div class="travel-route-sub">Straight-line distance: ${escapeHtml(formatDistance(directKm, unitSystem))} • ${escapeHtml(expedition.flightSummary)}</div>
          </div>
          <button type="button" id="travel-change-origin" class="travel-reset-btn">Change Start</button>
        </div>
        <div class="travel-option-card recommended">
          <div class="travel-opt-head">
            <span class="travel-opt-badge">🚢 Combined Flights + Expedition Vessel</span>
            <strong>Est. Total: ${escapeHtml(formatDuration(expedition.totalDurationMin))}</strong>
          </div>
          <p class="travel-opt-note">${escapeHtml(expedition.note)}</p>
          ${renderLegList(expedition.legs)}
          <div class="travel-links-row">
            <a class="travel-ext-link primary" href="${expedition.flightsUrl}" target="_blank" rel="noopener noreferrer">✈️ Check Live Flights to ${escapeHtml(expedition.gatewayIata)} on Google Flights &nearr;</a>
          </div>
        </div>
      `;
      rootEl.querySelector('#travel-change-origin')?.addEventListener('click', renderInitial);
      return;
    }

    // 3. Suspended international aviation advisory (Crimea)
    if (country.iso3 === 'CRM') {
      rootEl.innerHTML = `
        <div class="travel-header-bar">
          <div>
            <div class="travel-route-title">🧭 ${escapeHtml(origin.label)} &rarr; ${escapeHtml(country.name)}</div>
            <div class="travel-route-sub">Straight-line distance: ${escapeHtml(formatDistance(directKm, unitSystem))}</div>
          </div>
          <button type="button" id="travel-change-origin" class="travel-reset-btn">Change Start</button>
        </div>
        <div class="travel-option-card">
          <div class="travel-opt-head">
            <span class="travel-opt-badge">⚠️ Commercial Flights Suspended</span>
            <strong>No Active International Air Service</strong>
          </div>
          <p class="travel-opt-note">Simferopol International Airport (SIP) is closed to commercial aviation and international travel advisories advise against travel to Crimea due to the ongoing conflict.</p>
        </div>
      `;
      rootEl.querySelector('#travel-change-origin')?.addEventListener('click', renderInitial);
      return;
    }

    // 4. Query real OSRM road driving route when within plausible driving distance (<= 4,200 km)
    let driving = null;
    if (directKm <= 4200) {
      const osrm = await fetchOsrmDrivingRoute(origin.lat, origin.lon, dest.lat, dest.lon);
      if (osrm && osrm.durationMin <= 45 * 60 && osrm.distKm <= Math.max(directKm * 2.2, directKm + 400)) {
        driving = osrm;
      }
    }

    const flight = buildFlightItinerary(graph, origin, dest, country, unitSystem);
    const railFerry = buildRailFerryOption(origin, dest, country, driving, directKm);

    // Pick which mode to highlight as Recommended
    let recommendedMode = 'flight';
    if (driving && driving.durationMin <= 420) {
      recommendedMode = 'driving';
    } else if (railFerry && railFerry.durationMin <= 360) {
      recommendedMode = 'rail';
    } else if (!flight && driving) {
      recommendedMode = 'driving';
    }

    const cards = [];

    // Driving card (real OSRM highway steps + car ferry detection)
    if (driving) {
      const driveDaysNote = driving.durationMin > 600
        ? ` (plan ${Math.ceil(driving.durationMin / 540)} driving days with overnight rest stops)`
        : '';
      cards.push({
        order: recommendedMode === 'driving' ? 0 : 2,
        html: `
          <div class="travel-option-card ${recommendedMode === 'driving' ? 'recommended' : ''}">
            <div class="travel-opt-head">
              <span class="travel-opt-badge">${driving.hasFerry ? '🚗 + ⛴️ Driving + Car Ferry' : '🚗 Driving Directions'}${recommendedMode === 'driving' ? ' • Recommended' : ''}</span>
              <strong>${escapeHtml(formatDuration(driving.durationMin))} • ${escapeHtml(formatDistance(driving.distKm, unitSystem))}</strong>
            </div>
            <p class="travel-opt-note">Approximate road route to ${escapeHtml(dest.city)}${escapeHtml(driveDaysNote)}.</p>
            ${
              driving.steps.length
                ? `<ol class="travel-legs">
                     ${driving.steps
                       .map(
                         (s) => `
                           <li class="travel-leg">
                             <span class="travel-leg-icon" aria-hidden="true">${s.icon}</span>
                             <div>
                               <div class="travel-leg-title">${escapeHtml(s.text)}</div>
                               <div class="travel-leg-detail">${escapeHtml(formatDistance(s.km, unitSystem))}</div>
                             </div>
                           </li>
                         `
                       )
                       .join('')}
                   </ol>`
                : ''
            }
            <div class="travel-links-row">
              <a class="travel-ext-link" href="${mapsBase}&travelmode=driving" target="_blank" rel="noopener noreferrer">🗺️ Full Turn-by-Turn in Google Maps &nearr;</a>
            </div>
          </div>
        `,
      });
    }

    // Combined Rail / Ferry card
    if (railFerry) {
      cards.push({
        order: recommendedMode === 'rail' ? 0 : 1,
        html: `
          <div class="travel-option-card ${recommendedMode === 'rail' ? 'recommended' : ''}">
            <div class="travel-opt-head">
              <span class="travel-opt-badge">🚆 ${escapeHtml(railFerry.title)}${recommendedMode === 'rail' ? ' • Recommended' : ''}</span>
              <strong>Est. ${escapeHtml(formatDuration(railFerry.durationMin))}</strong>
            </div>
            ${renderLegList(railFerry.legs)}
            <div class="travel-links-row">
              <a class="travel-ext-link" href="${mapsBase}&travelmode=transit" target="_blank" rel="noopener noreferrer">🚆 Check Live Train &amp; Ferry Schedules &nearr;</a>
            </div>
          </div>
        `,
      });
    }

    // Real Published Airline Route Graph card (all flights + every layover, ZERO fake clock times!)
    if (flight) {
      cards.push({
        order: recommendedMode === 'flight' ? 0 : 1,
        html: `
          <div class="travel-option-card ${recommendedMode === 'flight' ? 'recommended' : ''}">
            <div class="travel-opt-head">
              <span class="travel-opt-badge">✈️ Published Airline Route${recommendedMode === 'flight' ? ' • Fastest' : ''}</span>
              <strong>~${escapeHtml(formatDuration(flight.totalDurationMin))} • ${escapeHtml(flight.stopsLabel)}</strong>
            </div>
            <p class="travel-opt-note">
              Real multi-stop commercial flight path from <strong>${escapeHtml(flight.origCity)} (${escapeHtml(flight.origIata)})</strong> to <strong>${escapeHtml(flight.destAirportLabel)}</strong> using published airline routes. Check Google Flights below for live departure times, flight numbers &amp; exact layover windows.
            </p>
            ${renderLegList(flight.legs)}
            <div class="travel-links-row">
              <a class="travel-ext-link primary" href="${flight.flightsUrl}" target="_blank" rel="noopener noreferrer">✈️ Live Schedules on Google Flights (${escapeHtml(flight.origIata)} &rarr; ${escapeHtml(flight.destIata)}) &nearr;</a>
              <a class="travel-ext-link" href="${flight.connectionsUrl}" target="_blank" rel="noopener noreferrer">🗺️ Route Map on FlightConnections &nearr;</a>
            </div>
          </div>
        `,
      });
    }

    cards.sort((a, b) => a.order - b.order);

    rootEl.innerHTML = `
      <div class="travel-header-bar">
        <div>
          <div class="travel-route-title">🧭 ${escapeHtml(origin.label)} &rarr; ${escapeHtml(dest.city)}, ${escapeHtml(country.name)}</div>
          <div class="travel-route-sub">Straight-line distance: ${escapeHtml(formatDistance(directKm, unitSystem))}</div>
        </div>
        <button type="button" id="travel-change-origin" class="travel-reset-btn">Change Start</button>
      </div>
      <div class="travel-options-stack">
        ${cards.map((c) => c.html).join('')}
      </div>
    `;

    rootEl.querySelector('#travel-change-origin')?.addEventListener('click', renderInitial);
  }

  renderInitial();
}
