/**
 * Generates dynamic, engaging 3-question middle-school geography quizzes
 * from each country's live fact sheet (Capital, Wild Animal, Language Family,
 * Highest Point, International Alliances, Major Crops, or Recognition).
 */

function shuffle(arr) {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function pickDistractors(pool, excludeLowerSet, count = 3) {
  const seen = new Set(excludeLowerSet);
  const out = [];
  for (const item of shuffle(pool)) {
    if (!item) continue;
    const low = String(item).toLowerCase();
    if (seen.has(low)) continue;
    seen.add(low);
    out.push(item);
    if (out.length >= count) break;
  }
  return out;
}

export function buildCountryQuiz(country, allIndex, sharedMedia) {
  const candidates = [];

  // 1. Capital City
  if (country.capital && country.capital.name && !country.capital.name.startsWith('None')) {
    const cap = country.capital.name;
    const pool = allIndex
      .filter((c) => c.iso3 !== country.iso3 && c.capital && !c.capital.startsWith('None'))
      .map((c) => c.capital);
    const distractors = pickDistractors(pool, [cap.toLowerCase()], 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `What is the capital city of ${country.name}?`,
        answer: cap,
        options: shuffle([cap, ...distractors]),
        explanation: `${cap} is the capital of ${country.name}${country.largestCity && !country.largestCity.sameAsCapital ? ` (while ${country.largestCity.name} is its largest city!)` : '.'}`,
      });
    }
  }

  // 2. Native Wild Animal
  if (Array.isArray(country.wildAnimalIds) && country.wildAnimalIds.length > 0 && sharedMedia?.animals) {
    const animal = sharedMedia.animals[country.wildAnimalIds[0]];
    if (animal) {
      const otherAnimals = Object.values(sharedMedia.animals)
        .filter((a) => !country.wildAnimalIds.includes(a.id))
        .map((a) => a.name);
      const distractors = pickDistractors(otherAnimals, [animal.name.toLowerCase()], 3);
      if (distractors.length === 3) {
        candidates.push({
          prompt: `Which of these wild animals lives naturally in ${country.name}?`,
          answer: animal.name,
          options: shuffle([animal.name, ...distractors]),
          explanation: `${animal.name}: ${animal.fact}`,
        });
      }
    }
  }

  // 3. Language Family of a spoken language in this country
  const spoken = country.languagesSpoken || (country.languages || []).map((name) => ({ name }));
  if (spoken.length > 0 && sharedMedia?.languages) {
    const langObj = spoken[0];
    const meta = sharedMedia.languages[langObj.name];
    if (meta && meta.family && !meta.family.startsWith('Multiple') && !meta.family.startsWith('Regional')) {
      const famPool = [
        'Indo-European (Germanic)',
        'Indo-European (Romance)',
        'Indo-European (Slavic)',
        'Indo-European (Baltic)',
        'Indo-European (Indo-Iranian)',
        'Sino-Tibetan',
        'Afroasiatic (Semitic)',
        'Niger-Congo (Bantu)',
        'Austronesian',
        'Uralic (Finnic)',
        'Turkic',
        'Japonic',
        'Koreanic',
        'Dravidian',
        'Austroasiatic',
        'Kra–Dai',
        'Quechuan',
      ];
      const distractors = pickDistractors(famPool, [meta.family.toLowerCase()], 3);
      if (distractors.length === 3) {
        candidates.push({
          prompt: `Which language family does ${langObj.name} (spoken in ${country.name}) belong to?`,
          answer: meta.family,
          options: shuffle([meta.family, ...distractors]),
          explanation: `${langObj.name} belongs to the ${meta.family} language family!`,
        });
      }
    }
  }

  // 4. Highest Natural Point
  if (country.elevation?.highest?.name && typeof country.elevation.highest.meters === 'number') {
    const hiName = country.elevation.highest.name;
    const peakPool = [
      'Mount Kilimanjaro', 'Denali', 'Mount Fuji', 'Aconcagua', 'Mont Blanc',
      'Mount Kosciuszko', 'Mount Olympus', 'Matterhorn', 'Mount Elbrus', 'Mount Kenya',
    ];
    const distractors = pickDistractors(peakPool, [hiName.toLowerCase()], 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `What is the highest natural point in ${country.name}?`,
        answer: hiName,
        options: shuffle([hiName, ...distractors]),
        explanation: `${hiName} rises to ${Math.round(country.elevation.highest.meters).toLocaleString('en-US')} meters above sea level!`,
      });
    }
  }

  // 5. International Organization / Alliance membership (pick a distinctive regional/alliance one over plain UN)
  const orgIds = (country.organizationIds || []).filter((id) => id !== 'UN' && id !== 'WTO');
  if (orgIds.length > 0 && sharedMedia?.organizations) {
    const pickedOrg = sharedMedia.organizations[orgIds[0]];
    if (pickedOrg) {
      const otherOrgs = Object.values(sharedMedia.organizations)
        .filter((o) => !country.organizationIds.includes(o.id) && o.id !== 'UN_OBSERVER' && o.id !== 'ANTARCTIC_TREATY')
        .map((o) => o.fullName);
      const distractors = pickDistractors(otherOrgs, [pickedOrg.fullName.toLowerCase()], 3);
      if (distractors.length === 3) {
        candidates.push({
          prompt: `Which international organization or alliance is ${country.name} a member of?`,
          answer: pickedOrg.fullName,
          options: shuffle([pickedOrg.fullName, ...distractors]),
          explanation: `${pickedOrg.fullName} (${pickedOrg.shortName}): ${pickedOrg.explanation}`,
        });
      }
    }
  }

  // 6. Famous Invention (for curated countries)
  if (country.dataQuality === 'curated' && Array.isArray(country.famousInventions) && country.famousInventions.length > 0) {
    const inv = country.famousInventions[0];
    const otherInvs = [
      'Shinkansen (Bullet Train)', 'LEGO Building Bricks', 'Braille Reading System',
      'Movable-Type Printing Press', 'Velcro Hook-and-Loop Fastener', 'The Boomerang',
      'Papyrus Paper & Hieroglyphics', 'Hangul Alphabet', 'Three-Point Car Seatbelt',
    ];
    const distractors = pickDistractors(otherInvs, [inv.name.toLowerCase()], 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `Which of these famous inventions or innovations originated in ${country.name}?`,
        answer: inv.name,
        options: shuffle([inv.name, ...distractors]),
        explanation: `${inv.name}: ${inv.note}`,
      });
    }
  }

  // 7. Limited International Recognition (bonus question for limited-recognition states)
  if (country.recognition?.limited && typeof country.recognition.recognizingCount === 'number') {
    const cnt = `${country.recognition.recognizingCount} of 193 UN states`;
    const distractors = pickDistractors(
      ['193 of 193 UN states', '12 of 193 UN states', '104 of 193 UN states', '0 of 193 UN states', '146 of 193 UN states', '45 of 193 UN states'],
      [cnt.toLowerCase()],
      3
    );
    if (distractors.length === 3) {
      candidates.push({
        prompt: `Roughly how many UN member states officially recognize ${country.name}?`,
        answer: cnt,
        options: shuffle([cnt, ...distractors]),
        explanation: country.recognition.summary || `${country.name} has limited international recognition.`,
      });
    }
  }

  // Always include Q1 (Capital) if available, then shuffle remaining varied geography questions to pick 3 total
  if (candidates.length <= 3) return candidates;
  return [candidates[0], ...shuffle(candidates.slice(1)).slice(0, 2)];
}
