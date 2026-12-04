/**
 * Safe HTML escaping and middle-school-friendly formatting utilities.
 */

export function escapeHtml(str) {
  if (str === null || str === undefined) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

export function formatPopulation(num) {
  if (num === null || num === undefined || Number.isNaN(Number(num))) {
    return 'Not reported';
  }
  const n = Number(num);
  if (n === 0) return '0 (Uninhabited)';
  if (n >= 1_000_000_000) return `${(n / 1_000_000_000).toFixed(2)} Billion`;
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(1)} Million`;
  return n.toLocaleString('en-US');
}

export function formatPopulationExact(num) {
  if (num === null || num === undefined) return '';
  return Number(num).toLocaleString('en-US');
}

export function formatGdp(usd) {
  if (usd === null || usd === undefined || Number.isNaN(Number(usd))) {
    return 'Not reported';
  }
  const n = Number(usd);
  if (n >= 1_000_000_000_000) return `$${(n / 1_000_000_000_000).toFixed(2)} Trillion`;
  if (n >= 1_000_000_000) return `$${(n / 1_000_000_000).toFixed(1)} Billion`;
  if (n >= 1_000_000) return `$${(n / 1_000_000).toFixed(0)} Million`;
  return `$${n.toLocaleString('en-US')}`;
}

export function formatUsdPerCapita(usd) {
  if (usd === null || usd === undefined || Number.isNaN(Number(usd))) return null;
  return `$${Math.round(Number(usd)).toLocaleString('en-US')} / person`;
}

export function formatElevation(meters, unitSystem = 'metric') {
  if (meters === null || meters === undefined || Number.isNaN(Number(meters))) {
    return 'Unknown';
  }
  const m = Number(meters);
  if (unitSystem === 'imperial') {
    const ft = Math.round(m * 3.28084);
    const sign = ft > 0 ? '+' : '';
    return ft === 0 ? '0 ft (Sea Level)' : `${sign}${ft.toLocaleString('en-US')} ft`;
  }
  const roundedM = Math.abs(m) < 10 && m % 1 !== 0 ? m.toFixed(1) : Math.round(m).toLocaleString('en-US');
  if (m === 0) return '0 m (Sea Level)';
  return `${m > 0 ? '+' : ''}${roundedM} m`;
}

export function formatArea(areaKm2, unitSystem = 'metric') {
  if (areaKm2 === null || areaKm2 === undefined || Number.isNaN(Number(areaKm2))) {
    return 'Unknown';
  }
  const km2 = Number(areaKm2);
  if (unitSystem === 'imperial') {
    const sqMi = Math.round(km2 * 0.386102);
    return `${sqMi.toLocaleString('en-US')} sq mi`;
  }
  return `${Math.round(km2).toLocaleString('en-US')} km²`;
}

export function formatFriendlyDate(isoString) {
  if (!isoString) return 'Recently';
  const d = new Date(isoString);
  if (Number.isNaN(d.getTime())) return isoString;
  return d.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
  });
}

export function getExplorerRank(visitedCount) {
  if (visitedCount >= 100) return { title: 'Atlas Legend', icon: '👑', nextAt: 252 };
  if (visitedCount >= 50) return { title: 'Globe Master', icon: '🌟', nextAt: 100 };
  if (visitedCount >= 25) return { title: 'World Navigator', icon: '🧭', nextAt: 50 };
  if (visitedCount >= 10) return { title: 'Map Scout', icon: '🗺️', nextAt: 25 };
  if (visitedCount >= 3) return { title: 'Junior Voyager', icon: '✈️', nextAt: 10 };
  return { title: 'Rookie Explorer', icon: '🎒', nextAt: 3 };
}
