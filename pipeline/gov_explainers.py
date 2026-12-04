"""Middle-school-friendly explanations for world systems of government."""

from __future__ import annotations

# Ordered pattern checks -> (clean_display_title, kid_friendly_explanation)
# We also support dynamic composition if a raw Wikidata string combines multiple terms.
EXACT_EXPLAINERS: dict[str, str] = {
    "Federal Presidential Constitutional Republic": (
        "Citizens vote for both a president (who leads the country and enforces laws) and lawmakers in a legislature. "
        "Power is divided by a written constitution and shared between the national government and individual states or provinces."
    ),
    "Federal Parliamentary Constitutional Monarchy": (
        "A king, queen, or monarch serves as a ceremonial symbol of national unity, while an elected parliament and prime minister actually make laws and run the government. "
        "Because it is federal, power is shared between the national government and local states or provinces."
    ),
    "Unitary Parliamentary Constitutional Monarchy": (
        "A monarch (king, queen, or emperor) acts as a ceremonial head of state, while elected members of parliament choose a prime minister to run the country. "
        "Most major governing powers belong to one central national government rather than separate states."
    ),
    "Unitary Parliamentary Republic": (
        "Voters elect a parliament, which picks a prime minister to lead day-to-day government decisions, while a president usually plays a mostly ceremonial role. "
        "Because it is a unitary state, the central national government holds most of the legal authority."
    ),
    "Federal Parliamentary Republic": (
        "Citizens elect lawmakers to a national parliament that chooses the head of government (such as a prime minister or chancellor), alongside a largely ceremonial president. "
        "Power is shared between the central government and smaller states or regions."
    ),
    "Unitary Semi-Presidential Republic": (
        "Power at the top is shared between an elected president (who often handles foreign policy and defense) and a prime minister (who leads parliament and domestic laws). "
        "The central national government holds primary authority across the country."
    ),
    "Federal Semi-Presidential Republic": (
        "Both an elected president and a prime minister share executive responsibilities, while laws are passed by a parliament. "
        "Authority is divided between the national government and regional states or republics."
    ),
    "Unitary Presidential Republic": (
        "Voters elect a president who serves as both the head of state and head of government, working alongside an elected legislature. "
        "The central national government holds most governing power over the entire country."
    ),
    "Federal Presidential Republic": (
        "Citizens elect a president to lead the executive branch and lawmakers to pass national laws. "
        "Governing powers are split between the federal government and regional states."
    ),
    "Unitary Marxist-Leninist One-Party Socialist Republic": (
        "A single ruling communist party directs the national government, economy, and key policies under a socialist constitution. "
        "A central government oversees provinces and local regions across the country."
    ),
    "Unitary Absolute Monarchy": (
        "A king, sultan, or emir holds supreme governing power and makes major national laws and decisions, often advised by appointed councils. "
        "Leadership is passed down within the royal family rather than decided by national elections."
    ),
    "Federal Absolute Monarchy": (
        "Several hereditary rulers (such as emirs) govern their own states and join together in a federal council that chooses a national leader. "
        "Major laws and national policies are directed by the royal leadership rather than an elected parliament."
    ),
    "Unitary Constitutional Monarchy": (
        "A monarch serves as head of state whose powers are limited by a constitution, while elected officials or an appointed cabinet help run the government. "
        "Authority is centered in one national government."
    ),
    "Unitary Semi-Constitutional Monarchy": (
        "A monarch shares governing power with an elected parliament and constitution, keeping significant influence over major national decisions. "
        "The central government manages policies for the entire nation."
    ),
    "Unitary Theocratic Republic": (
        "Religious leaders and religious law hold supreme authority alongside elected officials such as a president and parliament. "
        "Candidates and laws are reviewed to ensure they match the country's official religious principles."
    ),
    "Directorial Federal Republic": (
        "Instead of a single president or prime minister, a small elected council of several equal leaders shares the job of head of state and government. "
        "Citizens also vote directly on major laws through frequent national referendums, while cantons (states) keep strong local powers."
    ),
    "Parliamentary Republic with an Executive Presidency": (
        "Voters elect a parliament, and parliament then chooses a president who acts as both the head of state and head of government. "
        "The president must keep the support of lawmakers to stay in office."
    ),
    "Unitary Dominant-Party Parliamentary Republic": (
        "Voters elect a parliament that selects a prime minister and cabinet to run the country, though one major political party has historically won most elections. "
        "Power is concentrated in a single central government."
    ),
    "Transitional / Military-Led Government": (
        "A temporary or military-backed leadership currently runs the country while political institutions or a new constitution are being reorganized. "
        "Normally, transitional governments aim to eventually hold elections and restore civilian rule."
    ),
    "Self-Governing Territory / Dependency": (
        "Local elected leaders handle everyday matters like schools, health care, and local laws, while a larger sovereign country handles defense and international diplomacy. "
        "This setup gives residents strong local control alongside protection from a partner nation."
    ),
    "International Treaty Territory (Antarctic Treaty System)": (
        "No single country owns or governs this continent; instead, dozens of nations cooperate under a peaceful international treaty. "
        "It is reserved strictly for scientific research and environmental protection, with military activity banned."
    ),
}


def normalize_and_explain_government(raw_system: str | None, override_system: str | None = None, override_explanation: str | None = None) -> tuple[str, str]:
    """Return a clean (system_name, middle_school_explanation) pair."""
    if override_system and override_explanation:
        return override_system, override_explanation

    if override_system and override_system in EXACT_EXPLAINERS:
        return override_system, EXACT_EXPLAINERS[override_system]

    text = (override_system or raw_system or "").strip()
    if not text:
        return (
            "Constitutional Republic",
            "Citizens elect leaders to represent them and pass laws under a written constitution that sets the rules for how the government works.",
        )

    low = text.lower()

    # Check exact normalized matches first
    for title, explanation in EXACT_EXPLAINERS.items():
        if low == title.lower():
            return title, explanation

    is_federal = "federal" in low or "federation" in low or "confederation" in low
    is_unitary = "unitary" in low
    is_directorial = "directorial" in low or "federal council" in low
    is_theocratic = "theocra" in low or "islamic republic" in low
    is_communist = "communist" in low or "marxist" in low or "one-party" in low or "socialist state" in low
    is_absolute_monarchy = "absolute monarchy" in low or "emirate" in low and "constitutional" not in low
    is_const_monarchy = "constitutional monarchy" in low or "monarchy" in low and not is_absolute_monarchy
    is_semi_pres = "semi-presidential" in low
    is_parliamentary = "parliamentary" in low
    is_presidential = "presidential" in low and not is_semi_pres
    is_military = "junta" in low or "military" in low or "transitional" in low
    is_territory = "territory" in low or "dependency" in low or "overseas" in low or "crown dependency" in low

    if is_directorial:
        key = "Directorial Federal Republic"
        return key, EXACT_EXPLAINERS[key]
    if is_territory:
        key = "Self-Governing Territory / Dependency"
        return key, EXACT_EXPLAINERS[key]
    if is_military:
        key = "Transitional / Military-Led Government"
        return key, EXACT_EXPLAINERS[key]
    if is_theocratic:
        key = "Unitary Theocratic Republic"
        return key, EXACT_EXPLAINERS[key]
    if is_communist:
        key = "Unitary Marxist-Leninist One-Party Socialist Republic"
        return key, EXACT_EXPLAINERS[key]
    if is_absolute_monarchy:
        key = "Federal Absolute Monarchy" if is_federal else "Unitary Absolute Monarchy"
        return key, EXACT_EXPLAINERS[key]
    if is_const_monarchy:
        if is_federal and is_parliamentary:
            key = "Federal Parliamentary Constitutional Monarchy"
        elif is_parliamentary:
            key = "Unitary Parliamentary Constitutional Monarchy"
        elif "semi-constitutional" in low:
            key = "Unitary Semi-Constitutional Monarchy"
        else:
            key = "Unitary Constitutional Monarchy"
        return key, EXACT_EXPLAINERS[key]
    if is_semi_pres:
        key = "Federal Semi-Presidential Republic" if is_federal else "Unitary Semi-Presidential Republic"
        return key, EXACT_EXPLAINERS[key]
    if is_parliamentary:
        key = "Federal Parliamentary Republic" if is_federal else "Unitary Parliamentary Republic"
        return key, EXACT_EXPLAINERS[key]
    if is_presidential:
        key = "Federal Presidential Constitutional Republic" if is_federal else "Unitary Presidential Republic"
        return key, EXACT_EXPLAINERS[key]
    if is_federal:
        key = "Federal Presidential Constitutional Republic"
        return key, EXACT_EXPLAINERS[key]

    # Clean up raw Wikidata semicolon-joined strings gracefully
    parts = [p.strip().title() for p in text.split(";") if p.strip()]
    clean_title = override_system or (parts[0] if parts else "Constitutional Republic")
    if is_unitary and "unitary" not in clean_title.lower():
        clean_title = f"Unitary {clean_title}"

    if "republic" in low:
        return (
            clean_title,
            "In a republic, power comes from the people rather than a royal family. Citizens elect representatives and leaders who govern according to a constitution and national laws.",
        )
    return (
        clean_title,
        "A government system sets the rules for how national leaders are chosen, how laws are created, and how public services like schools, roads, and defense are managed.",
    )
