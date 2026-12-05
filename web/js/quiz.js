/**
 * Generates dynamic, engaging 6-question middle-school geography quizzes
 * from each country's live fact sheet (Capital, Wild Animal, Language Family,
 * Highest Point, Currency, Internet TLD, Airport Code, Biome, Famous Person,
 * International Alliances, Government System, Subregion, Inventions, or Recognition).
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

  // 1. Capital City (always prioritized first when available)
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

  // 2. Wild Animal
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

  // 5. Local Currency
  if (country.currency?.name && country.currency?.code && sharedMedia?.currencies) {
    const curLabel = `${country.currency.name} (${country.currency.code})`;
    const otherCurs = Object.values(sharedMedia.currencies)
      .filter((c) => c && c.code && c.code !== country.currency.code && c.name)
      .map((c) => `${c.name} (${c.code})`);
    const distractors = pickDistractors(otherCurs, [curLabel.toLowerCase()], 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `What is the local currency used in ${country.name}?`,
        answer: curLabel,
        options: shuffle([curLabel, ...distractors]),
        explanation: `${country.name} uses the ${curLabel}!`,
      });
    }
  }

  // 6. Internet Top-Level Domain (ccTLD)
  if (Array.isArray(country.tld) && country.tld.length > 0) {
    const tld = country.tld[0];
    const tldPool = [
      '.jp', '.br', '.de', '.ke', '.au', '.ca', '.fr', '.in', '.mx', '.za',
      '.kr', '.ch', '.nz', '.pl', '.eg', '.th', '.no', '.ar', '.tv', '.is',
      '.gr', '.pe', '.vn', '.se', '.ma', '.cl', '.ie', '.fi', '.pt', '.id',
    ];
    const distractors = pickDistractors(tldPool, country.tld.map((t) => t.toLowerCase()), 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `What is the internet country-code domain (ccTLD) for ${country.name}?`,
        answer: tld,
        options: shuffle([tld, ...distractors]),
        explanation: `Websites based in ${country.name} use the ${tld} country-code top-level domain!`,
      });
    }
  }

  // 7. Biome / Ecosystem
  if (Array.isArray(country.biomeIds) && country.biomeIds.length > 0 && sharedMedia?.biomes) {
    const biome = sharedMedia.biomes[country.biomeIds[0]];
    if (biome) {
      const otherBiomes = Object.values(sharedMedia.biomes)
        .filter((b) => !country.biomeIds.includes(b.id))
        .map((b) => b.name);
      const distractors = pickDistractors(otherBiomes, [biome.name.toLowerCase()], 3);
      if (distractors.length === 3) {
        candidates.push({
          prompt: `Which of these natural biomes is found in ${country.name}?`,
          answer: biome.name,
          options: shuffle([biome.name, ...distractors]),
          explanation: `${biome.name}: ${biome.description}`,
        });
      }
    }
  }

  // 8. Famous Person connected to this country
  if (Array.isArray(country.famousPeople) && country.famousPeople.length > 0) {
    const person = country.famousPeople[0];
    const famousPool = [
      'Marie Skłodowska Curie', 'Albert Einstein', 'Nelson Mandela', 'Frida Kahlo',
      'Leonardo da Vinci', 'Katherine Johnson', 'Hayao Miyazaki', 'Wangari Maathai',
      'Usain Bolt', 'Malala Yousafzai', 'Pelé', 'Ada Lovelace', 'Simón Bolívar',
      'Wolfgang Amadeus Mozart', 'Charles Darwin', 'Nikola Tesla', 'Srinivasa Ramanujan',
    ];
    const ownNames = country.famousPeople.map((p) => (p.name || '').toLowerCase());
    const distractors = pickDistractors(famousPool, ownNames, 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `Which of these famous people is connected to ${country.name}?`,
        answer: person.name,
        options: shuffle([person.name, ...distractors]),
        explanation: `${person.name}${person.role ? ` (${person.role})` : ''}: ${person.note}`,
      });
    }
  }

  // 9. Major International Airport (IATA code)
  const airportList = country.airports?.list || [];
  if (country.airports?.hasDomesticAirport !== false && airportList.length > 0 && airportList[0].iata) {
    const ap = airportList[0];
    const apAnswer = `${ap.iata} — ${ap.name}`;
    const apPool = [
      'HND — Tokyo Haneda Airport',
      'LHR — London Heathrow Airport',
      'JFK — John F. Kennedy International Airport',
      'SYD — Sydney Kingsford Smith Airport',
      'DXB — Dubai International Airport',
      'GRU — São Paulo–Guarulhos International Airport',
      'NBO — Jomo Kenyatta International Airport',
      'ICN — Incheon International Airport',
      'SIN — Singapore Changi Airport',
      'CDG — Paris Charles de Gaulle Airport',
    ];
    const ownCodes = new Set(airportList.map((a) => (a.iata || '').toUpperCase()));
    const filteredPool = apPool.filter((entry) => !ownCodes.has(entry.slice(0, 3)));
    const distractors = pickDistractors(filteredPool, [apAnswer.toLowerCase()], 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `Which major international airport serves ${country.name}?`,
        answer: apAnswer,
        options: shuffle([apAnswer, ...distractors]),
        explanation: `${ap.name} (${ap.iata}) in ${ap.city || country.name} is a key air gateway for ${country.name}!`,
      });
    }
  }

  // 10. International Organization / Alliance membership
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

  // 11. Famous Invention (for curated countries)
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

  // 12. Limited International Recognition (bonus question for limited-recognition states)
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

  // 13. World Subregion (reliable fallback so every single country/territory reaches 6 questions)
  const subLabel = country.subregion || country.region;
  if (subLabel) {
    const subPool = [
      'Northern Europe', 'Western Europe', 'Southern Europe', 'Eastern Europe',
      'North America', 'Central America', 'Caribbean', 'South America',
      'Northern Africa', 'Western Africa', 'Eastern Africa', 'Southern Africa',
      'Western Asia', 'Central Asia', 'Southern Asia', 'Eastern Asia', 'South-Eastern Asia',
      'Australia and New Zealand', 'Melanesia', 'Micronesia', 'Polynesia', 'Antarctic',
    ];
    const distractors = pickDistractors(subPool, [subLabel.toLowerCase()], 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `In which world region is ${country.name} located?`,
        answer: subLabel,
        options: shuffle([subLabel, ...distractors]),
        explanation: `${country.name} is located in ${subLabel}${country.region && country.region !== subLabel ? ` (${country.region})` : ''}!`,
      });
    }
  }

  // 14. System of Government (reliable fallback for territories/microstates)
  if (country.government?.system) {
    const gov = country.government.system;
    const govPool = [
      'Federal Parliamentary Republic',
      'Unitary Presidential Republic',
      'Parliamentary Constitutional Monarchy',
      'Federal Presidential Republic',
      'Absolute Monarchy',
      'Unitary Semi-Presidential Republic',
      'Parliamentary Republic',
      'International Scientific Territory (Antarctic Treaty)',
    ];
    const distractors = pickDistractors(govPool, [gov.toLowerCase()], 3);
    if (distractors.length === 3) {
      candidates.push({
        prompt: `What system of government does ${country.name} have?`,
        answer: gov,
        options: shuffle([gov, ...distractors]),
        explanation: country.government.explanation || `${country.name} is governed as a ${gov}.`,
      });
    }
  }

  // Always include Q1 (Capital when available), then shuffle remaining varied questions to pick 6 total!
  const QUIZ_LENGTH = 6;
  if (candidates.length <= QUIZ_LENGTH) return candidates;
  return [candidates[0], ...shuffle(candidates.slice(1)).slice(0, QUIZ_LENGTH - 1)];
}
