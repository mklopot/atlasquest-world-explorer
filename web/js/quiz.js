/**
 * Generates dynamic, accurate 3-question middle-school trivia challenges
 * from any country's live JSON fact sheet + the global country index.
 */

function shuffle(arr) {
  const copy = [...arr];
  for (let i = copy.length - 1; i > 0; i -= 1) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function pickDistractors(pool, excludeLower, count = 3) {
  const seen = new Set([excludeLower]);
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
  const questions = [];

  // Q1: Capital City
  if (country.capital && country.capital.name && !country.capital.name.startsWith('None')) {
    const cap = country.capital.name;
    const pool = allIndex
      .filter((c) => c.iso3 !== country.iso3 && c.capital && !c.capital.startsWith('None'))
      .map((c) => c.capital);
    const distractors = pickDistractors(pool, cap.toLowerCase(), 3);
    if (distractors.length === 3) {
      questions.push({
        prompt: `What is the capital city of ${country.name}?`,
        answer: cap,
        options: shuffle([cap, ...distractors]),
        explanation: `${cap} is the capital of ${country.name}${country.largestCity && !country.largestCity.sameAsCapital ? ` (while ${country.largestCity.name} is its largest city!)` : '.'}`,
      });
    }
  }

  // Q2: Major International Airport Code
  if (country.airports && country.airports.hasDomesticAirport && country.airports.list && country.airports.list.length > 0) {
    const mainAp = country.airports.list[0];
    const pool = allIndex
      .filter((c) => c.iso3 !== country.iso3 && Array.isArray(c.topAirports) && c.topAirports.length > 0)
      .map((c) => c.topAirports[0]);
    const distractors = pickDistractors(pool, mainAp.iata.toLowerCase(), 3);
    if (distractors.length === 3) {
      questions.push({
        prompt: `Which 3-letter IATA airport code belongs to ${mainAp.name} in ${country.name}?`,
        answer: mainAp.iata,
        options: shuffle([mainAp.iata, ...distractors]),
        explanation: `${mainAp.iata} is the IATA airport code for ${mainAp.name}${mainAp.city ? ` in ${mainAp.city}` : ''}!`,
      });
    }
  }

  // Q3: Wild Animal native to this country
  if (Array.isArray(country.wildAnimalIds) && country.wildAnimalIds.length > 0 && sharedMedia && sharedMedia.animals) {
    const animal = sharedMedia.animals[country.wildAnimalIds[0]];
    if (animal) {
      const otherAnimals = Object.values(sharedMedia.animals)
        .filter((a) => !country.wildAnimalIds.includes(a.id))
        .map((a) => a.name);
      const distractors = pickDistractors(otherAnimals, animal.name.toLowerCase(), 3);
      if (distractors.length === 3) {
        questions.push({
          prompt: `Which of these wild animals can be found living in ${country.name}?`,
          answer: animal.name,
          options: shuffle([animal.name, ...distractors]),
          explanation: `${animal.name}: ${animal.fact}`,
        });
      }
    }
  }

  // Q4 (fallback/bonus): Highest Point or Government System
  if (questions.length < 3 && country.elevation && country.elevation.highest && country.elevation.highest.meters) {
    const hiName = country.elevation.highest.name;
    const fallbacks = ['Mount Kilimanjaro', 'Denali', 'Mount Fuji', 'Aconcagua', 'Mont Blanc', 'Mount Kosciuszko', 'Mount Olympus'];
    const distractors = pickDistractors(fallbacks, hiName.toLowerCase(), 3);
    questions.push({
      prompt: `What is the highest natural point in ${country.name}?`,
      answer: hiName,
      options: shuffle([hiName, ...distractors]),
      explanation: `${hiName} rises to ${Math.round(country.elevation.highest.meters).toLocaleString('en-US')} meters above sea level!`,
    });
  }

  // Q5 (fallback): Limited Recognition awareness
  if (questions.length < 3 && country.recognition && country.recognition.limited) {
    const cnt = `${country.recognition.recognizingCount} of 193 UN states`;
    const distractors = pickDistractors(
      ['193 of 193 UN states', '50 of 193 UN states', '12 of 193 UN states', '104 of 193 UN states', '0 of 193 UN states', '146 of 193 UN states'],
      cnt.toLowerCase(),
      3
    );
    questions.push({
      prompt: `Roughly how many UN member states officially recognize ${country.name}?`,
      answer: cnt,
      options: shuffle([cnt, ...distractors]),
      explanation: country.recognition.summary || `${country.name} has limited international recognition.`,
    });
  }

  return questions.slice(0, 3);
}
