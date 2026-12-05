/**
 * Interactive "Travel There" Multi-Modal Route Planner for AtlasQuest.
 * On user button click, gets user location (or chosen starting city) and computes:
 *  - Real approximate road driving directions (via OSRM open routing, including car ferries)
 *  - Soonest-leaving realistic flight itinerary (using user's local clock + nearest hub airport)
 *  - Combined rail / ferry / airport-transfer / polar-expedition itineraries as appropriate
 * Zero API keys required; includes one-click links to live Google Flights & Google Maps.
 */

import { escapeHtml } from './formatters.js?v=1.18.0';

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

// Major world commercial airport hubs: [iata, city, country, lat, lon, isSuperHub]
const WORLD_AIRPORT_HUBS = [
  // North America
  ['JFK', 'New York', 'USA', 40.6413, -73.7781, true],
  ['BOS', 'Boston', 'USA', 42.3656, -71.0096, false],
  ['IAD', 'Washington, D.C.', 'USA', 38.9531, -77.4565, false],
  ['ATL', 'Atlanta', 'USA', 33.6407, -84.4277, true],
  ['MIA', 'Miami', 'USA', 25.7959, -80.287, true],
  ['ORD', 'Chicago', 'USA', 41.9742, -87.9073, true],
  ['MSP', 'Minneapolis', 'USA', 44.8848, -93.2223, false],
  ['DTW', 'Detroit', 'USA', 42.2162, -83.3554, false],
  ['DFW', 'Dallas–Fort Worth', 'USA', 32.8998, -97.0403, true],
  ['IAH', 'Houston', 'USA', 29.9902, -95.3368, false],
  ['DEN', 'Denver', 'USA', 39.8561, -104.6737, false],
  ['SLC', 'Salt Lake City', 'USA', 40.7899, -111.9791, false],
  ['PHX', 'Phoenix', 'USA', 33.4373, -112.0078, false],
  ['LAS', 'Las Vegas', 'USA', 36.084, -115.1537, false],
  ['LAX', 'Los Angeles', 'USA', 33.9416, -118.4085, true],
  ['SFO', 'San Francisco', 'USA', 37.6213, -122.379, true],
  ['SEA', 'Seattle', 'USA', 47.4502, -122.3088, false],
  ['HNL', 'Honolulu', 'USA', 21.3187, -157.9225, true],
  ['ANC', 'Anchorage', 'USA', 61.1743, -149.9985, false],
  ['YYZ', 'Toronto', 'Canada', 43.6777, -79.6248, true],
  ['YUL', 'Montréal', 'Canada', 45.4706, -73.7408, false],
  ['YYC', 'Calgary', 'Canada', 51.1215, -114.0076, false],
  ['YVR', 'Vancouver', 'Canada', 49.1967, -123.1815, false],
  ['MEX', 'Mexico City', 'Mexico', 19.4363, -99.0721, true],
  ['CUN', 'Cancún', 'Mexico', 21.0365, -86.8771, false],
  // Central & South America
  ['PTY', 'Panama City', 'Panama', 9.0714, -79.3835, true],
  ['SJU', 'San Juan', 'Puerto Rico', 18.4394, -66.0018, false],
  ['BOG', 'Bogotá', 'Colombia', 4.7016, -74.1469, true],
  ['LIM', 'Lima', 'Peru', -12.0219, -77.1143, false],
  ['GRU', 'São Paulo', 'Brazil', -23.4356, -46.4731, true],
  ['GIG', 'Rio de Janeiro', 'Brazil', -22.8099, -43.2506, false],
  ['SCL', 'Santiago', 'Chile', -33.393, -70.7858, false],
  ['EZE', 'Buenos Aires', 'Argentina', -34.8222, -58.5358, false],
  ['USH', 'Ushuaia', 'Argentina', -54.8433, -68.2958, false],
  // Europe
  ['LHR', 'London', 'United Kingdom', 51.47, -0.4543, true],
  ['DUB', 'Dublin', 'Ireland', 53.4213, -6.27, false],
  ['KEF', 'Reykjavík', 'Iceland', 63.985, -22.6056, false],
  ['CDG', 'Paris', 'France', 49.0097, 2.5479, true],
  ['NCE', 'Nice', 'France', 43.6584, 7.2159, false],
  ['AMS', 'Amsterdam', 'Netherlands', 52.3105, 4.7683, true],
  ['BRU', 'Brussels', 'Belgium', 50.9014, 4.4844, false],
  ['FRA', 'Frankfurt', 'Germany', 50.0379, 8.5622, true],
  ['MUC', 'Munich', 'Germany', 48.3537, 11.775, false],
  ['BER', 'Berlin', 'Germany', 52.3667, 13.5033, false],
  ['ZRH', 'Zurich', 'Switzerland', 47.4647, 8.5492, false],
  ['VIE', 'Vienna', 'Austria', 48.1103, 16.5697, false],
  ['MAD', 'Madrid', 'Spain', 40.4983, -3.5676, true],
  ['BCN', 'Barcelona', 'Spain', 41.2974, 2.0833, false],
  ['LIS', 'Lisbon', 'Portugal', 38.7756, -9.1354, false],
  ['FCO', 'Rome', 'Italy', 41.8003, 12.2389, false],
  ['MXP', 'Milan', 'Italy', 45.6301, 8.7255, false],
  ['ATH', 'Athens', 'Greece', 37.9364, 23.9445, false],
  ['WAW', 'Warsaw', 'Poland', 52.1657, 20.9671, false],
  ['PRG', 'Prague', 'Czechia', 50.1008, 14.26, false],
  ['BUD', 'Budapest', 'Hungary', 47.4369, 19.2556, false],
  ['OTP', 'Bucharest', 'Romania', 44.5711, 26.085, false],
  ['CPH', 'Copenhagen', 'Denmark', 55.618, 12.6508, false],
  ['ARN', 'Stockholm', 'Sweden', 59.6519, 17.9186, false],
  ['OSL', 'Oslo', 'Norway', 60.1939, 11.1004, false],
  ['HEL', 'Helsinki', 'Finland', 60.3172, 24.9633, false],
  ['RIX', 'Riga', 'Latvia', 56.9236, 23.9711, false],
  ['IST', 'Istanbul', 'Türkiye', 41.2753, 28.7519, true],
  // Middle East & Africa
  ['DXB', 'Dubai', 'UAE', 25.2532, 55.3657, true],
  ['DOH', 'Doha', 'Qatar', 25.2731, 51.6081, true],
  ['RUH', 'Riyadh', 'Saudi Arabia', 24.9576, 46.6988, false],
  ['TLV', 'Tel Aviv', 'Israel', 32.0055, 34.8854, false],
  ['CAI', 'Cairo', 'Egypt', 30.1219, 31.4056, false],
  ['CMN', 'Casablanca', 'Morocco', 33.3675, -7.5899, false],
  ['LOS', 'Lagos', 'Nigeria', 6.5774, 3.3212, false],
  ['ACC', 'Accra', 'Ghana', 5.6052, -0.1668, false],
  ['DKR', 'Dakar', 'Senegal', 14.67, -17.0733, false],
  ['ADD', 'Addis Ababa', 'Ethiopia', 8.9779, 38.7993, true],
  ['NBO', 'Nairobi', 'Kenya', -1.3192, 36.9278, true],
  ['JNB', 'Johannesburg', 'South Africa', -26.1367, 28.2411, true],
  ['CPT', 'Cape Town', 'South Africa', -33.9715, 18.6021, false],
  // Asia & Oceania
  ['DEL', 'New Delhi', 'India', 28.5562, 77.1, true],
  ['BOM', 'Mumbai', 'India', 19.0896, 72.8656, false],
  ['BLR', 'Bengaluru', 'India', 13.1986, 77.7066, false],
  ['ALA', 'Almaty', 'Kazakhstan', 43.3521, 77.0405, false],
  ['BKK', 'Bangkok', 'Thailand', 13.69, 100.7501, true],
  ['SIN', 'Singapore', 'Singapore', 1.3644, 103.9915, true],
  ['KUL', 'Kuala Lumpur', 'Malaysia', 2.7456, 101.7072, false],
  ['CGK', 'Jakarta', 'Indonesia', -6.1256, 106.6559, false],
  ['MNL', 'Manila', 'Philippines', 14.5086, 121.0198, false],
  ['SGN', 'Ho Chi Minh City', 'Vietnam', 10.8188, 106.6519, false],
  ['HKG', 'Hong Kong', 'Hong Kong', 22.308, 113.9185, true],
  ['TPE', 'Taipei', 'Taiwan', 25.0797, 121.2342, false],
  ['PEK', 'Beijing', 'China', 40.0799, 116.6031, false],
  ['PVG', 'Shanghai', 'China', 31.1443, 121.8083, true],
  ['ICN', 'Seoul', 'South Korea', 37.4602, 126.4407, true],
  ['HND', 'Tokyo', 'Japan', 35.5494, 139.7798, true],
  ['KIX', 'Osaka', 'Japan', 34.432, 135.2304, false],
  ['SYD', 'Sydney', 'Australia', -33.9399, 151.1753, true],
  ['MEL', 'Melbourne', 'Australia', -37.669, 144.841, false],
  ['PER', 'Perth', 'Australia', -31.9403, 115.9672, false],
  ['AKL', 'Auckland', 'New Zealand', -37.0082, 174.785, true],
  ['NAN', 'Nadi', 'Fiji', -17.7554, 177.4434, false],
  ['PPT', 'Papeete', 'French Polynesia', -17.5537, -149.6069, false],
];

// Microstate last-mile ground transfers from gateway airport
const MICROSTATE_GROUND_TRANSFERS = {
  VAT: { mode: '🚆', label: 'Leonardo Express Train + Rome Metro', fromIata: 'FCO', fromCity: 'Rome Fiumicino (FCO)', mins: 45, note: 'Direct 32-min airport train to Roma Termini, then Metro Line A to Ottaviano–San Pietro.' },
  MCO: { mode: '🚆', label: 'TER Coastal Train or Heli-Shuttle', fromIata: 'NCE', fromCity: 'Nice Côte d’Azur (NCE)', mins: 35, note: 'Scenic Mediterranean coastal rail along the French Riviera straight into Monaco–Monte-Carlo station.' },
  LIE: { mode: '🚆', label: 'SBB Swiss Train + LIEmobil Bus', fromIata: 'ZRH', fromCity: 'Zurich Airport (ZRH)', mins: 105, note: 'Direct Swiss intercity train to Sargans or Buchs, then a 15-min cross-border bus into Vaduz.' },
  AND: { mode: '🚌', label: 'Pyrenees Direct Shuttle Bus', fromIata: 'BCN', fromCity: 'Barcelona–El Prat (BCN)', mins: 185, note: 'Comfortable mountain coach through the Pyrenees straight to Andorra la Vella.' },
  SMR: { mode: '🚌', label: 'Regional Train + Mountain Bus', fromIata: 'BLQ', fromCity: 'Bologna / Rimini', mins: 90, note: 'Italian regional rail to Rimini followed by a 45-min uphill coach onto Mount Titano.' },
};

// Remote polar / supply-vessel expedition itineraries
const EXPEDITION_DESTINATIONS = {
  ATA: { gatewayIata: 'USH', gatewayName: 'Ushuaia, Argentina', gatewayLat: -54.8433, gatewayLon: -68.2958, vessel: 'Ice-Class Expedition Ship across the Drake Passage', seaHours: 48, note: 'Most travelers fly to Ushuaia ("End of the World") and sail 2 days across the Drake Passage to the Antarctic Peninsula (Nov–Mar season).' },
  SGS: { gatewayIata: 'USH', gatewayName: 'Ushuaia, Argentina', gatewayLat: -54.8433, gatewayLon: -68.2958, vessel: 'Polar Expedition Vessel across the South Atlantic', seaHours: 84, note: 'No airstrip exists on South Georgia—visitors sail ~3.5 days by expedition ship from Ushuaia or the Falkland Islands.' },
  PCN: { gatewayIata: 'PPT', gatewayName: 'Tahiti (Papeete), French Polynesia', gatewayLat: -17.5537, gatewayLon: -149.6069, vessel: 'Regional flight to Mangareva + MV Silver Supporter Supply Ship', seaHours: 36, note: 'Pitcairn has no airport! Fly to Tahiti, hop to Mangareva in the Gambier Islands, then sail ~32 hours across the open South Pacific.' },
  BVT: { gatewayIata: 'CPT', gatewayName: 'Cape Town, South Africa', gatewayLat: -33.9715, gatewayLon: 18.6021, vessel: 'Polar Research Vessel (Permit Only)', seaHours: 132, note: 'Earth’s most remote island is an uninhabited Norwegian nature reserve ~2,500 km southwest of Cape Town—accessible only by research ship + helicopter.' },
  HMD: { gatewayIata: 'PER', gatewayName: 'Perth / Fremantle, Australia', gatewayLat: -31.9403, gatewayLon: 115.9672, vessel: 'Southern Ocean Research Vessel (Permit Only)', seaHours: 240, note: 'Uninhabited sub-Antarctic volcanic islands ~4,100 km southwest of Perth—reachable only by a 10-day Southern Ocean voyage with an Australian scientific permit.' },
  ATF: { gatewayIata: 'JNB', gatewayName: 'Réunion Island (via Johannesburg / Paris)', gatewayLat: -20.8871, gatewayLon: 55.5103, vessel: 'French Polar Supply Ship Marion Dufresne', seaHours: 144, note: 'Only reachable aboard the French research/supply ship Marion Dufresne departing Réunion ~4 times a year.' },
  UMI: { gatewayIata: 'HNL', gatewayName: 'Honolulu, Hawaii (HNL)', gatewayLat: 21.3187, gatewayLon: -157.9225, vessel: 'Chartered Wildlife Research Flight / Vessel (Permit Only)', seaHours: 48, note: 'Protected U.S. Pacific marine wildlife refuges—general tourism is closed; only researchers & conservation teams visit from Honolulu.' },
};

const QUICK_START_CITIES = [
  { label: 'New York', lat: 40.7128, lon: -74.006 },
  { label: 'Los Angeles', lat: 34.0522, lon: -118.2437 },
  { label: 'Chicago', lat: 41.8781, lon: -87.6298 },
  { label: 'London', lat: 51.5074, lon: -0.1278 },
  { label: 'Tokyo', lat: 35.6762, lon: 139.6503 },
  { label: 'Sydney', lat: -33.8688, lon: 151.2093 },
];

// Remember user's last resolved origin across country switches in this session
let cachedUserOrigin = null;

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

function formatClockTime(dateObj) {
  const now = new Date();
  const sameDay = dateObj.toDateString() === now.toDateString();
  const tomorrow = new Date(now);
  tomorrow.setDate(now.getDate() + 1);
  const isTomorrow = dateObj.toDateString() === tomorrow.toDateString();
  const dayTag = sameDay
    ? 'Today'
    : isTomorrow
      ? 'Tomorrow'
      : dateObj.toLocaleDateString('en-US', { weekday: 'short', month: 'short', day: 'numeric' });
  const timeStr = dateObj.toLocaleTimeString('en-US', { hour: 'numeric', minute: '2-digit' });
  return `${dayTag} at ${timeStr}`;
}

function nearestHub(lat, lon, excludeIata = null) {
  let best = null;
  let bestDist = Infinity;
  for (const h of WORLD_AIRPORT_HUBS) {
    if (excludeIata && h[0] === excludeIata) continue;
    const d = haversineKm(lat, lon, h[3], h[4]);
    if (d < bestDist) {
      bestDist = d;
      best = { iata: h[0], city: h[1], country: h[2], lat: h[3], lon: h[4], isSuperHub: h[5], distKm: d };
    }
  }
  return best;
}

function bestConnectingHub(origHub, destLat, destLon, destIata) {
  const directKm = haversineKm(origHub.lat, origHub.lon, destLat, destLon);
  let best = null;
  let bestScore = Infinity;
  for (const h of WORLD_AIRPORT_HUBS) {
    if (!h[5]) continue; // Super-hubs only
    if (h[0] === origHub.iata || h[0] === destIata) continue;
    const d1 = haversineKm(origHub.lat, origHub.lon, h[3], h[4]);
    const d2 = haversineKm(h[3], h[4], destLat, destLon);
    // Avoid hopping to a hub that's basically right on top of origin or destination
    if (d1 < 500 || d2 < 450) continue;
    const total = d1 + d2;
    if (total < bestScore && total < directKm * 1.42) {
      bestScore = total;
      best = { iata: h[0], city: h[1], country: h[2], lat: h[3], lon: h[4], leg1Km: d1, leg2Km: d2 };
    }
  }
  return best;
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

    // Summarize steps into clean major highways, ferries & key turns (6-9 readable legs)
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

      // Keep departure + major highway/road segments (ignore tiny 200m local turns on long trips)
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

    // Trim to most significant 7 legs if very long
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
 * Compute realistic soonest-leaving commercial flight itinerary based on user's current local time.
 */
function buildFlightItinerary(origin, dest, country) {
  const origHub = nearestHub(origin.lat, origin.lon);
  const micro = MICROSTATE_GROUND_TRANSFERS[country.iso3];
  const destIata = micro ? micro.fromIata : (dest.airport?.iata || nearestHub(dest.lat, dest.lon)?.iata || 'INT');
  const destAirportLabel = micro
    ? micro.fromCity
    : dest.airport
      ? `${dest.airport.name} (${dest.airport.iata})`
      : `${dest.city} International Airport`;

  const directKm = haversineKm(origHub.lat, origHub.lon, dest.lat, dest.lon);
  const sameAirport = origHub.iata === destIata || directKm < 140;
  if (sameAirport) return null;

  const isInternational = origin.countryCode && country.iso2 && origin.countryCode.toUpperCase() !== country.iso2.toUpperCase();
  const minCheckinMins = isInternational ? 165 : 115;

  // Soonest realistic commercial departure snapped to 15-min slot (avoiding 1 AM–5:30 AM curfew dead-zone)
  const soonest = new Date(Date.now() + minCheckinMins * 60000);
  soonest.setMinutes(Math.ceil(soonest.getMinutes() / 15) * 15, 0, 0);
  if (soonest.getHours() >= 1 && soonest.getHours() < 5) {
    soonest.setHours(6, 15, 0, 0);
  }

  // Decide direct vs 1-stop connecting itinerary realistically
  const needsConnection =
    directKm > 10200
    || (!origHub.isSuperHub && directKm > 4600)
    || (country.region === 'Oceania' && directKm > 6200)
    || (country.region === 'Africa' && directKm > 6800);

  const hub = needsConnection ? bestConnectingHub(origHub, dest.lat, dest.lon, destIata) : null;
  const legs = [];
  let cursor = new Date(soonest.getTime());

  // Airport access leg if user is > 15 km from nearest hub
  if (origHub.distKm > 18) {
    legs.push({
      icon: '🚗',
      title: `Transfer to ${origHub.city} Airport (${origHub.iata})`,
      detail: `${Math.round(origHub.distKm)} km (~${formatDuration((origHub.distKm / 65) * 60)} drive / rail)`,
    });
  }

  let totalFlightMin = 0;
  if (hub) {
    const leg1Min = Math.round((hub.leg1Km / 840) * 60 + 38);
    const layoverMin = 115; // Realistic 1h 55m international transfer
    const leg2Min = Math.round((hub.leg2Km / 840) * 60 + 38);
    totalFlightMin = leg1Min + layoverMin + leg2Min;

    const dep1 = new Date(cursor.getTime());
    const arr1 = new Date(dep1.getTime() + leg1Min * 60000);
    const dep2 = new Date(arr1.getTime() + layoverMin * 60000);
    const arr2 = new Date(dep2.getTime() + leg2Min * 60000);

    legs.push({
      icon: '✈️',
      title: `Flight 1: ${origHub.iata} (${origHub.city}) → ${hub.iata} (${hub.city})`,
      detail: `Departs ${formatClockTime(dep1)} • Est. ${formatDuration(leg1Min)}`,
    });
    legs.push({
      icon: '⏱️',
      title: `Connection in ${hub.city} (${hub.iata})`,
      detail: `Est. ${formatDuration(layoverMin)} layover`,
    });
    legs.push({
      icon: '✈️',
      title: `Flight 2: ${hub.iata} → ${destIata} (${dest.city})`,
      detail: `Departs ${formatClockTime(dep2)} • Est. ${formatDuration(leg2Min)} • Arrives ${formatClockTime(arr2)} (your local time)`,
    });
  } else {
    const legMin = Math.round((directKm / 840) * 60 + 38);
    totalFlightMin = legMin;
    const dep = new Date(cursor.getTime());
    const arr = new Date(dep.getTime() + legMin * 60000);
    legs.push({
      icon: '✈️',
      title: `Nonstop / Direct Flight: ${origHub.iata} (${origHub.city}) → ${destIata}`,
      detail: `Soonest est. departure ${formatClockTime(dep)} • ${formatDuration(legMin)} • Arrives ${formatClockTime(arr)} (your local time)`,
    });
  }

  // Final transfer leg for microstates without airports (Vatican, Monaco, Andorra, Liechtenstein, San Marino)
  if (micro) {
    totalFlightMin += micro.mins;
    legs.push({
      icon: micro.mode,
      title: `${micro.label} → ${dest.city}`,
      detail: `Est. ${formatDuration(micro.mins)} • ${micro.note}`,
    });
  } else {
    legs.push({
      icon: '🚆',
      title: `Airport Rail / Shuttle from ${destAirportLabel} to central ${dest.city}`,
      detail: 'Est. 30–50 min local transit',
    });
  }

  // Live Google Flights search URL pre-filled with origin -> destination
  const dateIso = soonest.toISOString().slice(0, 10);
  const flightsUrl = `https://www.google.com/travel/flights?q=${encodeURIComponent(`Flights from ${origHub.iata} to ${destIata} on ${dateIso}`)}`;

  return {
    origIata: origHub.iata,
    origCity: origHub.city,
    destIata,
    destAirportLabel,
    directKm,
    totalDurationMin: totalFlightMin,
    soonestLabel: formatClockTime(soonest),
    stopsLabel: hub ? `1 stop via ${hub.city} (${hub.iata})` : 'Nonstop / Direct corridor',
    legs,
    flightsUrl,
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

  // Estimate realistic rail + ferry transit speed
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
 * Build Expedition itinerary for Antarctica, Pitcairn, Bouvet, South Georgia, etc.
 */
function buildExpeditionItinerary(origin, country, unitSystem) {
  const exp = EXPEDITION_DESTINATIONS[country.iso3];
  if (!exp) return null;
  const origHub = nearestHub(origin.lat, origin.lon);
  const flightKm = haversineKm(origHub.lat, origHub.lon, exp.gatewayLat, exp.gatewayLon);
  const flightMin = Math.round((flightKm / 830) * 60 + 95);
  const soonest = new Date(Date.now() + 180 * 60000);
  soonest.setMinutes(Math.ceil(soonest.getMinutes() / 15) * 15, 0, 0);
  const dateIso = soonest.toISOString().slice(0, 10);
  const flightsUrl = `https://www.google.com/travel/flights?q=${encodeURIComponent(`Flights from ${origHub.iata} to ${exp.gatewayIata} on ${dateIso}`)}`;

  return {
    gatewayName: exp.gatewayName,
    gatewayIata: exp.gatewayIata,
    totalDurationMin: flightMin + exp.seaHours * 60,
    note: exp.note,
    flightsUrl,
    legs: [
      {
        icon: '✈️',
        title: `Fly from ${origHub.city} (${origHub.iata}) → ${exp.gatewayName} (${exp.gatewayIata})`,
        detail: `Soonest est. departure ${formatClockTime(soonest)} • ${formatDistance(flightKm, unitSystem)} (~${formatDuration(flightMin)} incl. connections)`,
      },
      {
        icon: '🚢',
        title: exp.vessel,
        detail: `Est. ${formatDuration(exp.seaHours * 60)} ocean voyage to ${country.name}`,
      },
    ],
  };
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
          Share your location (or pick a starting city) to get approximate driving directions, the soonest realistic flight itinerary, or a combined train &amp; ferry route!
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
            <input id="travel-city-input" type="text" placeholder="e.g. Denver, Toronto, London, Tokyo..." aria-label="Starting city" />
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
      showStatus('📡 Finding your location and calculating the best route...');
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
        showStatus(`🧭 Calculating route from ${cachedUserOrigin.label}...`);
        await computeAndRender(cachedUserOrigin);
      }
    });

    rootEl.querySelector('#travel-city-form')?.addEventListener('submit', async (e) => {
      e.preventDefault();
      const q = rootEl.querySelector('#travel-city-input')?.value?.trim();
      if (!q) return;
      showStatus(`🔍 Finding "${q}" and calculating route...`);
      try {
        const origin = await geocodeCityQuery(q);
        if (!origin) {
          showStatus(`Could not find "${q}" — try a major city name like "Chicago" or "Paris".`, true);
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
        showStatus(`🧭 Calculating route from ${label}...`);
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

    // 2. Remote polar / uninhabited expedition destination
    const expedition = buildExpeditionItinerary(origin, country, unitSystem);
    if (expedition) {
      rootEl.innerHTML = `
        <div class="travel-header-bar">
          <div>
            <div class="travel-route-title">🧭 ${escapeHtml(origin.label)} &rarr; ${escapeHtml(country.name)}</div>
            <div class="travel-route-sub">Straight-line distance: ${escapeHtml(formatDistance(directKm, unitSystem))} • Combined Air + Expedition Vessel</div>
          </div>
          <button type="button" id="travel-change-origin" class="travel-reset-btn">Change Start</button>
        </div>
        <div class="travel-option-card recommended">
          <div class="travel-opt-head">
            <span class="travel-opt-badge">🚢 Combined Flight + Expedition Ship</span>
            <strong>Est. Total: ${escapeHtml(formatDuration(expedition.totalDurationMin))}</strong>
          </div>
          <p class="travel-opt-note">${escapeHtml(expedition.note)}</p>
          <ol class="travel-legs">
            ${expedition.legs
              .map(
                (leg) => `
                  <li class="travel-leg">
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
          <div class="travel-links-row">
            <a class="travel-ext-link" href="${expedition.flightsUrl}" target="_blank" rel="noopener noreferrer">✈️ Check Live Flights to ${escapeHtml(expedition.gatewayIata)} &nearr;</a>
          </div>
        </div>
      `;
      rootEl.querySelector('#travel-change-origin')?.addEventListener('click', renderInitial);
      return;
    }

    // 3. Query real OSRM road driving route when within plausible driving distance (<= 4,200 km)
    let driving = null;
    if (directKm <= 4200) {
      const osrm = await fetchOsrmDrivingRoute(origin.lat, origin.lon, dest.lat, dest.lon);
      if (osrm && osrm.durationMin <= 45 * 60 && osrm.distKm <= Math.max(directKm * 2.2, directKm + 400)) {
        driving = osrm;
      }
    }

    const flight = buildFlightItinerary(origin, dest, country);
    const railFerry = buildRailFerryOption(origin, dest, country, driving, directKm);

    // Pick which mode to highlight as Recommended
    let recommendedMode = 'flight';
    if (driving && driving.durationMin <= 420) {
      recommendedMode = 'driving'; // <= 7 hr drive -> Driving recommended!
    } else if (railFerry && railFerry.durationMin <= 360) {
      recommendedMode = 'rail'; // <= 6 hr high-speed train -> Rail recommended!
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
            <ol class="travel-legs">
              ${railFerry.legs
                .map(
                  (leg) => `
                    <li class="travel-leg">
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
            <div class="travel-links-row">
              <a class="travel-ext-link" href="${mapsBase}&travelmode=transit" target="_blank" rel="noopener noreferrer">🚆 Check Live Train &amp; Ferry Schedules &nearr;</a>
            </div>
          </div>
        `,
      });
    }

    // Soonest-Leaving Flight Itinerary card
    if (flight) {
      cards.push({
        order: recommendedMode === 'flight' ? 0 : 1,
        html: `
          <div class="travel-option-card ${recommendedMode === 'flight' ? 'recommended' : ''}">
            <div class="travel-opt-head">
              <span class="travel-opt-badge">✈️ Soonest Est. Flight Itinerary${recommendedMode === 'flight' ? ' • Fastest' : ''}</span>
              <strong>${escapeHtml(formatDuration(flight.totalDurationMin))} • ${escapeHtml(flight.stopsLabel)}</strong>
            </div>
            <p class="travel-opt-note">
              Estimated schedule based on your local clock (${escapeHtml(flight.soonestLabel)} earliest realistic check-in window from <strong>${escapeHtml(flight.origCity)} ${escapeHtml(flight.origIata)}</strong>).
            </p>
            <ol class="travel-legs">
              ${flight.legs
                .map(
                  (leg) => `
                    <li class="travel-leg">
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
            <div class="travel-links-row">
              <a class="travel-ext-link primary" href="${flight.flightsUrl}" target="_blank" rel="noopener noreferrer">✈️ View Live Soonest Flights (${escapeHtml(flight.origIata)} &rarr; ${escapeHtml(flight.destIata)}) &nearr;</a>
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
