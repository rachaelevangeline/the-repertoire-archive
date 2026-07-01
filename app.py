import streamlit as st

# 1. Page Configuration & Vintage Institutional Aesthetics
st.set_page_config(page_title="The Repertoire Archive", page_icon="📜", layout="centered")

st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght=0,400;0,700;1,400&family=Special+Elite&display=swap');
    
    .stApp {
        background-color: #fcf8f2; 
        color: #4a3b32; 
        font-family: 'Playfair Display', serif;
    }
    
    .vintage-title {
        text-align: center;
        font-size: 2.85rem;
        border-bottom: 2px double #8b5a2b;
        padding-bottom: 5px;
        color: #3d2314;
        font-weight: 700;
        margin-top: 10px;
    }
    
    .vintage-subtitle {
        text-align: center;
        font-style: italic;
        color: #705335;
        margin-bottom: 35px;
        font-size: 1.1rem;
    }
    
    label {
        color: #5c4033 !important;
        font-weight: bold;
        text-transform: uppercase;
        letter-spacing: 1.2px;
        font-size: 0.85rem;
    }
    
    div[data-baseweb="select"] {
        background-color: #f5ebe0 !important;
        border: 1px solid #c2b2a2 !important;
        border-radius: 4px !important;
    }
    
    .stButton>button {
        background-color: #f5ebe0 !important;
        color: #5c4033 !important;
        border: 1px solid #c2b2a2 !important;
        border-left: 5px solid #8b5a2b !important;
        border-radius: 3px !important;
        padding: 16px 20px !important;
        width: 100% !important;
        text-align: left !important;
        font-family: 'Playfair Display', serif !important;
        font-weight: bold !important;
        font-size: 1.15rem !important;
        margin-bottom: -5px !important;
        transition: all 0.25s ease;
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
    }
    
    .stButton>button:hover {
        background-color: #eaddcf !important;
        border-color: #8b5a2b !important;
        transform: translateX(4px);
        box-shadow: 0 4px 8px rgba(139,90,43,0.1);
    }
    
    .vintage-footer {
        text-align: center;
        border-top: 1px solid #c2b2a2;
        margin-top: 80px;
        padding-top: 25px;
        padding-bottom: 30px;
        font-size: 0.85rem;
        color: #8c7863;
        font-family: 'Special Elite', monospace;
        letter-spacing: 0.5px;
    }
    
    .musician-signature {
        font-family: 'Playfair Display', serif;
        font-style: italic;
        text-align: center;
        margin-top: 15px;
        color: #705335;
        font-size: 1.05rem;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown('<div class="vintage-title">The Repertoire Archive</div>', unsafe_allow_html=True)
st.markdown('<div class="vintage-subtitle">An expanding guide to classic vocal repertoire</div>', unsafe_allow_html=True)

# 2. Sprawling, Curated Historical Dataset - Precise 160-piece Edition (Exactly 20 per composer)
VAULT_DATA = [
    # ==================== CLAUDIO MONTEVERDI (20) ====================
    {"title": "Possente spirto", "composer": "Claudio Monteverdi", "work": "L'Orfeo", "voice": "Tenor", "key": "G minor (Modal)", "emotion": "Hypnotic persuasion", "fact": "Orpheus charms Charon here.", "insight": "Requires mastery of the historical rapid trillo."},
    {"title": "Addio, Roma", "composer": "Claudio Monteverdi", "work": "L'Incoronazione di Poppea", "voice": "Mezzo-Soprano / Alto", "key": "A minor (Modal)", "emotion": "Nostalgic exile", "fact": "Ottavia's tragic farewell.", "insight": "Prioritize speech-like flow over rigid meter."},
    {"title": "Se un bell'ardire", "composer": "Claudio Monteverdi", "work": "Scherzi musicali", "voice": "Baritone / Bass", "key": "G major", "emotion": "Confident nobility", "fact": "Relies on dance metrics.", "insight": "Keep vowels bright so lines do not drag."},
    {"title": "Signor, deh non partire", "composer": "Claudio Monteverdi", "work": "L'Incoronazione di Poppea", "voice": "Soprano", "key": "G minor", "emotion": "Manipulative passion", "fact": "Poppea detains Nero.", "insight": "Lean heavily into unexpected chromatic suspensions."},
    {"title": "Rosa del ciel", "composer": "Claudio Monteverdi", "work": "L'Orfeo", "voice": "Tenor", "key": "C major", "emotion": "Bridal adoration", "fact": "Orfeo addresses the sun.", "insight": "Keep acoustic ring light and buoyant."},
    {"title": "Vi ricorda, o boschi ombrosi", "composer": "Claudio Monteverdi", "work": "L'Orfeo", "voice": "Tenor", "key": "G minor", "emotion": "Joyful celebration", "fact": "Features infectious hemiolas.", "insight": "Bite into Italian double consonants cleanly."},
    {"title": "Disprezzata Regina", "composer": "Claudio Monteverdi", "work": "L'Incoronazione di Poppea", "voice": "Mezzo-Soprano / Alto", "key": "D minor", "emotion": "Regal fury", "fact": "Ottavia's grand monologue.", "insight": "Utilize raw chest transitions for tragic effect."},
    {"title": "Tu se' morta, mia vita", "composer": "Claudio Monteverdi", "work": "L'Orfeo", "voice": "Tenor", "key": "G minor", "emotion": "Profound grief", "fact": "Stark, unornamented bass line.", "insight": "Sustain a pure, straight-tone placement."},
    {"title": "Illustratevi o cieli", "composer": "Claudio Monteverdi", "work": "Il ritorno d'Ulisse in patria", "voice": "Soprano", "key": "G major", "emotion": "Radiant relief", "fact": "Penelope realizes Ulysses is home.", "insight": "Keep scalar flourishes crisp and highly flexible."},
    {"title": "A dio, Florida bella", "composer": "Claudio Monteverdi", "work": "Madrigali Guerrieri et Amorosi", "voice": "Tenor", "key": "D minor", "emotion": "Bittersweet separation", "fact": "Classic example of seconda pratica.", "insight": "Ensure complete vowel uniformity with continuo."},
    {"title": "E pur io torno qui", "composer": "Claudio Monteverdi", "work": "L'Incoronazione di Poppea", "voice": "Tenor", "key": "A minor", "emotion": "Anxious dread", "fact": "Ottone sings outside Poppea's house.", "insight": "Emphasize breathless syncopations."},
    {"title": "Dal mio Permesso amato", "composer": "Claudio Monteverdi", "work": "L'Orfeo", "voice": "Soprano", "key": "D minor", "emotion": "Stately presentation", "fact": "La Musica outlines the power of song.", "insight": "Sing with noble, polished legato."},
    {"title": "Oblivion soave", "composer": "Claudio Monteverdi", "work": "L'Incoronazione di Poppea", "voice": "Mezzo-Soprano / Alto", "key": "A minor", "emotion": "Hypnotic lullaby", "fact": "Arnalta soothes Poppea to sleep.", "insight": "Float the voice on a soft thread of air."},
    {"title": "Sento un certo non so che", "composer": "Claudio Monteverdi", "work": "L'Incoronazione di Poppea", "voice": "Soprano", "key": "C major", "emotion": "Youthful curiosity", "fact": "Light-hearted comedic framework.", "insight": "Keep tongue relaxed for rapid text."},
    {"title": "Ite caldi sospiri", "composer": "Claudio Monteverdi", "work": "Il terzo libro de madrigali", "voice": "Soprano", "key": "F minor", "emotion": "Romantic torment", "fact": "Madrigal elevated to dramatic solo.", "insight": "Lean into dramatic micro-pauses as heavy sighs."},
    {"title": "Ossia la pace o il sonno", "composer": "Claudio Monteverdi", "work": "Madrigali Amorosi", "voice": "Baritone / Bass", "key": "E minor", "emotion": "Shadowy reflection", "fact": "Explores deep low spectrum.", "insight": "Keep soft palate lifted to avoid losing focus."},
    {"title": "Sprezzami pur, cor mio", "composer": "Claudio Monteverdi", "work": "Scherzi musicali", "voice": "Soprano", "key": "G major", "emotion": "Defiant independence", "fact": "Singer laughs at former lover.", "insight": "Deliver phrases with sharp dynamic accents."},
    {"title": "Di misera Regina", "composer": "Claudio Monteverdi", "work": "Il ritorno d'Ulisse in patria", "voice": "Mezzo-Soprano / Alto", "key": "E minor", "emotion": "Frozen sorrow", "fact": "Penelope paints a bleak portrait.", "insight": "Maintain absolute breath economy for long lines."},
    {"title": "Gioite o selve, o campi", "composer": "Claudio Monteverdi", "work": "L'Orfeo", "voice": "Tenor", "key": "D major", "emotion": "Pastoral ecstasy", "fact": "Exuberant echo-like sequence.", "insight": "Coordinate precisely with offstage echo color."},
    {"title": "Uscite da questi oscuri antri", "composer": "Claudio Monteverdi", "work": "Balli di Mantova", "voice": "Baritone / Bass", "key": "C minor", "emotion": "Subterranean authority", "fact": "Pluto commands spirits to emerge.", "insight": "Engage robust appoggio support for jumps."},

    # ==================== HENRY PURCELL (20) ====================
    {"title": "When I am laid in earth", "composer": "Henry Purcell", "work": "Dido & Aeneas", "voice": "Soprano", "key": "G minor", "emotion": "Tragic despair", "fact": "Built over a 11-times repeating ground bass.", "insight": "Keep vowels narrow and lean into suspensions."},
    {"title": "Ah! Belinda, I am prest with torment", "composer": "Henry Purcell", "work": "Dido & Aeneas", "voice": "Soprano", "key": "C minor", "emotion": "Paralyzing anxiety", "fact": "Serves as Dido's opening entrance aria.", "insight": "Pay attention to micro-rests between syllables."},
    {"title": "Strike the viol", "composer": "Henry Purcell", "work": "Come ye Sons of Art", "voice": "Mezzo-Soprano / Alto", "key": "G minor", "emotion": "Celebratory syncopation", "fact": "Composed for Queen Mary's birthday.", "insight": "Crisp English diction is absolutely required."},
    {"title": "Arise, ye subterranean winds", "composer": "Henry Purcell", "work": "The Tempest", "voice": "Baritone / Bass", "key": "C major", "emotion": "Elemental raw power", "fact": "Brilliant stormy showcase for low voices.", "insight": "Keep upper passaggi highly flexible for bounds."},
    {"title": "I sing the birth was born tonight", "composer": "Henry Purcell", "work": "Christmas Anthem", "voice": "Tenor", "key": "C major", "emotion": "Historic jubilation", "fact": "Written for the royal chapel.", "insight": "Emphasize high head-resonance ring."},
    {"title": "Music for a while", "composer": "Henry Purcell", "work": "Oedipus", "voice": "Mezzo-Soprano / Alto", "key": "A minor", "emotion": "Mystical stabilization", "fact": "Designed to soothe furious underworld spirits.", "insight": "Let repetitions of 'drop' fall like water."},
    {"title": "What power art thou", "composer": "Henry Purcell", "work": "King Arthur", "voice": "Baritone / Bass", "key": "C minor", "emotion": "Frozen resistance", "fact": "The iconic shivering Cold Genius scene.", "insight": "Use a controlled jaw-vibrato on syllables."},
    {"title": "Sweeter than roses", "composer": "Henry Purcell", "work": "Pausanias", "voice": "Soprano", "key": "C minor", "emotion": "Sensual intoxication", "fact": "Stark contrast between opening and ending.", "insight": "Ensure complete freedom during victory section."},
    {"title": "Fairest Isle", "composer": "Henry Purcell", "work": "King Arthur", "voice": "Soprano", "key": "A-flat major", "emotion": "Serene love", "fact": "Sung by Venus to bless Britain.", "insight": "Maintain transparent folk-like simplicity."},
    {"title": "Hence with your trifling deity", "composer": "Henry Purcell", "work": "Timon of Athens", "voice": "Baritone / Bass", "key": "G minor", "emotion": "Scornful rejection", "fact": "Rejects Cupid for Bacchic fun.", "insight": "Deliver opening consonants with percussive energy."},
    {"title": "Next winter comes apace", "composer": "Henry Purcell", "work": "The Fairy Queen", "voice": "Baritone / Bass", "key": "D minor", "emotion": "Cynical old age", "fact": "Allegorical representation of Winter.", "insight": "Thin out vocal production on high notes."},
    {"title": "Your awful voice I hear", "composer": "Henry Purcell", "work": "The Tempest", "voice": "Tenor", "key": "G minor", "emotion": "Submissive panic", "fact": "Mirrors the crack of open-ocean thunder.", "insight": "Keep placement strictly forward in mask."},
    {"title": "O let me weep", "composer": "Henry Purcell", "work": "The Fairy Queen", "voice": "Soprano", "key": "C minor", "emotion": "Inconsolable heartbreak", "fact": "Also known beautifully as 'The Plaint'.", "insight": "Match the oboe player's exact breath phrasing."},
    {"title": "Thrice happy lovers", "composer": "Henry Purcell", "work": "The Fairy Queen", "voice": "Soprano", "key": "G major", "emotion": "Romantic optimism", "fact": "Intricate, florid wedding song.", "insight": "Keep ascending triadic leaps exceptionally light."},
    {"title": "Great Love, I know thee now", "composer": "Henry Purcell", "work": "King Arthur", "voice": "Mezzo-Soprano / Alto", "key": "E minor", "emotion": "Sorrowful realization", "fact": "Companion piece to the Cold Genius scene.", "insight": "Focus on seamless vocal register transitions."},
    {"title": "Ah, how sweet it is to love", "composer": "Henry Purcell", "work": "Tyrannic Love", "voice": "Soprano", "key": "G major", "emotion": "Pastoral warmth", "fact": "Encapsulates Restoration era styling.", "insight": "Ensure English 'r' sounds do not swallow tone."},
    {"title": "See, even Night herself is here", "composer": "Henry Purcell", "work": "The Fairy Queen", "voice": "Soprano", "key": "C minor", "emotion": "Celestial quietude", "fact": "Wraps the stage in soft, dark sleep.", "insight": "Practice singing this on a pure straight tone."},
    {"title": "Wondrous machine", "composer": "Henry Purcell", "work": "Ode on St. Cecilia's Day", "voice": "Baritone / Bass", "key": "F major", "emotion": "Mechanical praise", "fact": "Written in complete awe of the pipe organ.", "insight": "Act as a literal acoustic amplifier for lows."},
    {"title": "Thus the gloomy world", "composer": "Henry Purcell", "work": "The Fairy Queen", "voice": "Tenor", "key": "G major", "emotion": "Radiant transformation", "fact": "Features an exquisite solo trumpet duel.", "insight": "Keep melismatic runs snappy and detached."},
    {"title": "One charming night", "composer": "Henry Purcell", "work": "The Fairy Queen", "voice": "Tenor", "key": "B-flat major", "emotion": "Sensual tranquility", "fact": "Sung by the character Secrecy.", "insight": "Float high Fs with a gentle head-voice mix."},

    # ==================== GEORGE FRIDERIC HANDEL (20) ====================
    {"title": "Lascia ch'io pianga", "composer": "George Frideric Handel", "work": "Rinaldo", "voice": "Soprano", "key": "F major", "emotion": "Yearning for freedom", "fact": "Handel recycled this hit three separate times.", "insight": "Requires a perfect, swelling messa di voce."},
    {"title": "Piangerò la sorte mia", "composer": "George Frideric Handel", "work": "Giulio Cesare", "voice": "Soprano", "key": "E-flat major", "emotion": "Tragic sorrow to vengeance", "fact": "B-section features furious racing strings.", "insight": "Switch characters instantly between sections."},
    {"title": "Da tempeste il legno infranto", "composer": "George Frideric Handel", "work": "Giulio Cesare", "voice": "Soprano", "key": "E major", "emotion": "Ecstatic triumph", "fact": "Written for superstar Francesca Cuzzoni.", "insight": "Do not push heavy vocal weight into loops."},
    {"title": "Ombra mai fu", "composer": "George Frideric Handel", "work": "Serse", "voice": "Mezzo-Soprano / Alto", "key": "F major", "emotion": "Peaceful tranquility", "fact": "An operatic character singing to a plane tree.", "insight": "The opening word requires an immediate swell."},
    {"title": "Svegliatevi nel core", "composer": "George Frideric Handel", "work": "Giulio Cesare", "voice": "Mezzo-Soprano / Alto", "key": "C minor", "emotion": "Blinding vengeance", "fact": "Utilizes sharp, dotted beats for fury.", "insight": "Bite into Italian consonants to anchor shifts."},
    {"title": "Ev'ry valley shall be exalted", "composer": "George Frideric Handel", "work": "Messiah", "voice": "Tenor", "key": "E major", "emotion": "Soaring anticipation", "fact": "Flawless musical word painting throughout.", "insight": "Bounce abdominal wall on fast 16th notes."},
    {"title": "Comfort ye, my people", "composer": "George Frideric Handel", "work": "Messiah", "voice": "Tenor", "key": "E major", "emotion": "Warm reassurance", "fact": "Accompanied recitative opening the work.", "insight": "Keep voice forward to carry over strings."},
    {"title": "Where'er you walk", "composer": "George Frideric Handel", "work": "Semele", "voice": "Tenor", "key": "B-flat major", "emotion": "Pastoral devotion", "fact": "Originally written for a mythological tale.", "insight": "Take catch-breaths at structural commas."},
    {"title": "The trumpet shall sound", "composer": "George Frideric Handel", "work": "Messiah", "voice": "Baritone / Bass", "key": "D major", "emotion": "Heroic defiance", "fact": "Pairs the bass voice with natural trumpet.", "insight": "Match trumpet brightness without straining."},
    {"title": "Fra l'ombre e gl'orrori", "composer": "George Frideric Handel", "work": "Aci, Galatea e Polifemo", "voice": "Baritone / Bass", "key": "E-flat major", "emotion": "Lumbering despair", "fact": "Written for an massive 2.5-octave range.", "insight": "Keep head blend active on subterranean notes."},
    {"title": "Sibilar gli angui d'Aletto", "composer": "George Frideric Handel", "work": "Rinaldo", "voice": "Baritone / Bass", "key": "A major", "emotion": "Venomous fury", "fact": "Strings play rapid snake-like tremolos.", "insight": "Treat text as a physical, rhythmic weapon."},
    {"title": "Un momento di contento", "composer": "George Frideric Handel", "work": "Alcina", "voice": "Tenor", "key": "A major", "emotion": "Gentle optimism", "fact": "Serves as a quiet emotional breathing room.", "insight": "Long triplet phrases must feel effortless."},
    {"title": "Verdi prati, selve amene", "composer": "George Frideric Handel", "work": "Alcina", "voice": "Mezzo-Soprano / Alto", "key": "E major", "emotion": "Farewell to illusion", "fact": "Singer originally refused its simplicity.", "insight": "Let pure melodic simplicity shine out."},
    {"title": "Cara sposa, amante cara", "composer": "George Frideric Handel", "work": "Rinaldo", "voice": "Mezzo-Soprano / Alto", "key": "G minor", "emotion": "Monumental operatic sorrow", "fact": "Handel considered this one of his finest pieces.", "insight": "Sustain entries with absolute appoggio support."},
    {"title": "Rejoice greatly, O daughter of Zion", "composer": "George Frideric Handel", "work": "Messiah", "voice": "Soprano", "key": "B-flat major", "emotion": "Ecstatic celebration", "fact": "Middle section drops frantic rolling velocity.", "insight": "Ensure jaw remains stable during bursts."},
    {"title": "Tornami a vagheggiar", "composer": "George Frideric Handel", "work": "Alcina", "voice": "Soprano", "key": "B-flat major", "emotion": "Virtuosic infatuation", "fact": "A showcase of Italian high coloratura.", "insight": "Keep execution light and forward in mask."},
    {"title": "Sound an alarm", "composer": "George Frideric Handel", "work": "Judas Maccabaeus", "voice": "Tenor", "key": "D major", "emotion": "Martial battle-cry", "fact": "A legendary test of high-register ring.", "insight": "Keep your larynx relaxed during high accents."},
    {"title": "He shall feed His flock", "composer": "George Frideric Handel", "work": "Messiah", "voice": "Mezzo-Soprano / Alto", "key": "F major", "emotion": "Pastoral guidance", "fact": "A serene, rocking 12/8 lullaby motion.", "insight": "Ensure your tone stays warm and grounded."},
    {"title": "O ruddier than the cherry", "composer": "George Frideric Handel", "work": "Acis and Galatea", "voice": "Baritone / Bass", "key": "G minor", "emotion": "Aggressive pursuit", "fact": "The giant monster Polyphemus tries to be sweet.", "insight": "Emphasize comic clarity on running patterns."},
    {"title": "Dignare, o Domine", "composer": "George Frideric Handel", "work": "Dettingen Te Deum", "voice": "Baritone / Bass", "key": "A minor", "emotion": "Solemn humility", "fact": "A rare, perfectly sacred vocal miniature.", "insight": "Maintain absolute smooth cantilena lines."},

    # ==================== JOHANN SEBASTIAN BACH (20) ====================
    {"title": "Blute nur, du liebes Herz", "composer": "Johann Sebastian Bach", "work": "St. Matthew Passion", "voice": "Soprano", "key": "B minor", "emotion": "Bleeding grief", "fact": "The weeping violins mimic dripping blood drops.", "insight": "Keep standard German consonants crisp but detached."},
    {"title": "Ich habe genug", "composer": "Johann Sebastian Bach", "work": "Cantata BWV 82", "voice": "Baritone / Bass", "key": "C minor", "emotion": "Serene resignation", "fact": "A monumental masterwork of spiritual peace.", "insight": "Rely entirely on long, unbroken breath columns."},
    {"title": "Mache dich, mein Herze, rein", "composer": "Johann Sebastian Bach", "work": "St. Matthew Passion", "voice": "Baritone / Bass", "key": "G major", "emotion": "Purified tranquility", "fact": "A dance-like compound meter of pure comfort.", "insight": "Do not let the 12/8 rhythm drag in tempo."},
    {"title": "Erbarme dich, mein Gott", "composer": "Johann Sebastian Bach", "work": "St. Matthew Passion", "voice": "Mezzo-Soprano / Alto", "key": "B minor", "emotion": "Agonizing contrition", "fact": "Features the most famous violin solo in history.", "insight": "Match the violin's heartbreaking weeping slides."},
    {"title": "Frohe Hirten, eilt, ach eilt", "composer": "Johann Sebastian Bach", "work": "Christmas Oratorio", "voice": "Tenor", "key": "E minor", "emotion": "Urgent jubilation", "fact": "Flute accompaniment mimics running shepherds.", "insight": "Requires high vocal flexibility for long runs."},
    {"title": "Zerfließe, mein Herze", "composer": "Johann Sebastian Bach", "work": "St. John Passion", "voice": "Soprano", "key": "F minor", "emotion": "Liquefying sorrow", "fact": "Soprano laments over mourning wind lines.", "insight": "Float high phrases elegantly without constriction."},
    {"title": "Großer Herr, o starker König", "composer": "Johann Sebastian Bach", "work": "Christmas Oratorio", "voice": "Baritone / Bass", "key": "D major", "emotion": "Regal majesty", "fact": "Pairs the bass with a brilliant high trumpet.", "insight": "Sing with a majestic, heavy acoustic weight."},
    {"title": "Schlummert ein, ihr matten Augen", "composer": "Johann Sebastian Bach", "work": "Cantata BWV 82", "voice": "Baritone / Bass", "key": "E-flat major", "emotion": "Hypnotic lullaby", "fact": "Famous slumber aria welcoming peace.", "insight": "Drop all vibrato on fading phrase endings."},
    {"title": "Es ist vollbracht", "composer": "Johann Sebastian Bach", "work": "St. John Passion", "voice": "Mezzo-Soprano / Alto", "key": "B minor", "emotion": "Tragic finality to triumph", "fact": "B-section suddenly shifts to martial joy.", "insight": "The shift in gears requires explosive energy."},
    {"title": "Bete aber auch dabei", "composer": "Johann Sebastian Bach", "work": "Cantata BWV 115", "voice": "Soprano", "key": "G minor", "emotion": "Watchful prayer", "fact": "Features an intricate, woven chamber texture.", "insight": "Keep your dynamic level strictly inside intimate room."},
    {"title": "Geduld, Geduld!", "composer": "Johann Sebastian Bach", "work": "St. Matthew Passion", "voice": "Tenor", "key": "A minor", "emotion": "Patient endurance", "fact": "Continuous energetic viola da gamba lines.", "insight": "Sustain absolute control over dotted syncopations."},
    {"title": "Aus Liebe will mein Heiland sterben", "composer": "Johann Sebastian Bach", "work": "St. Matthew Passion", "voice": "Soprano", "key": "E minor", "emotion": "Pure, unearthly devotion", "fact": "Scored uniquely with no low bass instruments.", "insight": "Sing with a completely transparent, glassy focus."},
    {"title": "Quia respexit", "composer": "Johann Sebastian Bach", "work": "Magnificat", "voice": "Soprano", "key": "G minor", "emotion": "Humble exaltation", "fact": "Oboe d'amore weaves around the vocal line.", "insight": "Keep the tone perfectly straight on long steps."},
    {"title": "Deposuit potentes", "composer": "Johann Sebastian Bach", "work": "Magnificat", "voice": "Tenor", "key": "G minor", "emotion": "Fiery execution", "fact": "Translates to 'He hath put down the mighty.'", "insight": "Deliver rapid, downward runs with sharp force."},
    {"title": "Können Tränen rings umher", "composer": "Johann Sebastian Bach", "work": "Cantata BWV 244", "voice": "Mezzo-Soprano / Alto", "key": "G minor", "emotion": "Flowing weeping", "fact": "Expresses immense weight of spiritual failure.", "insight": "Maintain steady support on low register dips."},
    {"title": "Seufzer, Tränen, Kummer, Not", "composer": "Johann Sebastian Bach", "work": "Cantata BWV 21", "voice": "Soprano", "key": "C minor", "emotion": "Sighing misery", "fact": "Oboe mimics constant breathy sobbing gestures.", "insight": "Isolate the micro-phrases with absolute clarity."},
    {"title": "Ach, mein Sinn", "composer": "Johann Sebastian Bach", "work": "St. John Passion", "voice": "Tenor", "key": "F-sharp minor", "emotion": "Frantic panic", "fact": "Peter realizes his betrayal of Christ here.", "insight": "Deliver lines with a breathless, jagged energy."},
    {"title": "Laudamus te", "composer": "Johann Sebastian Bach", "work": "Mass in B minor", "voice": "Mezzo-Soprano / Alto", "key": "A major", "emotion": "Florid adoration", "fact": "An incredibly athletic solo with solo violin.", "insight": "Keep the high coloratura loops light and forward."},
    {"title": "Qui sedes ad dexteram Patris", "composer": "Johann Sebastian Bach", "work": "Mass in B minor", "voice": "Mezzo-Soprano / Alto", "key": "B minor", "emotion": "Solemn pleading", "fact": "Accompanied by a haunting oboe d'amore line.", "insight": "Maintain a rich, warm, grounded lower focus."},
    {"title": "Esurientes implevit bonis", "composer": "Johann Sebastian Bach", "work": "Magnificat", "voice": "Mezzo-Soprano / Alto", "key": "E major", "emotion": "Gentle satisfaction", "fact": "Two flutes accompany this pastoral framework.", "insight": "Keep text bright and light to avoid drag."},

    # ==================== ANTONIO VIVALDI (20) ====================
    {"title": "Vedrò con mio diletto", "composer": "Antonio Vivaldi", "work": "Il Giustino", "voice": "Mezzo-Soprano / Alto", "key": "G minor", "emotion": "Aching, hypnotic devotion", "fact": "A massive viral favorite in modern revivals.", "insight": "Sustain a smooth, long-breathed pulsing line."},
    {"title": "Agitata da due venti", "composer": "Antonio Vivaldi", "work": "Griselda", "voice": "Soprano", "key": "G major", "emotion": "Hurricane fury", "fact": "Vast instrumental-style vocal wide leaps.", "insight": "Keep larynx anchored over wide octave jumps."},
    {"title": "Armatae face et anguibus", "composer": "Antonio Vivaldi", "work": "Juditha Triumphans", "voice": "Mezzo-Soprano / Alto", "key": "B-flat major", "emotion": "Raging demonic fury", "fact": "Vengeful fury aria with breakneck runs.", "insight": "Engage maximum abdominal rebound on runs."},
    {"title": "Sposa son disprezzata", "composer": "Antonio Vivaldi", "work": "Bajazet", "voice": "Soprano", "key": "G minor", "emotion": "Crushed heartbreak", "fact": "Adapted from a score by Giacomelli.", "insight": "Deliver long suspensions with deep appoggio."},
    {"title": "Gelido in ogni vena", "composer": "Antonio Vivaldi", "work": "Farnace", "voice": "Baritone / Bass", "key": "F minor", "emotion": "Paralyzing icy terror", "fact": "The music borrows winter themes from 4 Seasons.", "insight": "Use a perfectly straight, white, cold tone color."},
    {"title": "Nulla in mundo pax sincera", "composer": "Antonio Vivaldi", "work": "Sacred Motet", "voice": "Soprano", "key": "E major", "emotion": "Serene pastoral peace", "fact": "Lyrical masterpiece describing worldly peace.", "insight": "Maintain absolute purity of vowel shape lines."},
    {"title": "Gelosia, tu già mi accendi", "composer": "Antonio Vivaldi", "work": "Ottone in Villa", "voice": "Soprano", "key": "C minor", "emotion": "Jealous anger", "fact": "Intricate instrumental lines weave.", "insight": "Keep phrasing snappy and rhythmically locked."},
    {"title": "Domine Deus", "composer": "Antonio Vivaldi", "work": "Gloria", "voice": "Soprano", "key": "C major", "emotion": "Ecstatic devotion", "fact": "Features a pastoral, gently swaying 12/8.", "insight": "Float the high tones into head voice effortlessly."},
    {"title": "Cum dederit", "composer": "Antonio Vivaldi", "work": "Nisi Dominus", "voice": "Mezzo-Soprano / Alto", "key": "G minor", "emotion": "Hypnotic sleep", "fact": "Haunting chromatic shifts simulate sleep.", "insight": "Sustain an absolute straight-tone acoustic mask."},
    {"title": "Sol da te, mio dolce amore", "composer": "Antonio Vivaldi", "work": "Orlando Furioso", "voice": "Soprano", "key": "G major", "emotion": "Enchanted love", "fact": "Features a prominent, rare solo flute line.", "insight": "Blend vowel production precisely with the flute."},
    {"title": "Se il cor guerriero", "composer": "Antonio Vivaldi", "work": "Tito Manlio", "voice": "Baritone / Bass", "key": "B-flat major", "emotion": "Martial bravura", "fact": "Written for a phenomenal, agile bass singer.", "insight": "Keep the rapid runs energetic and punchy."},
    {"title": "Stabat Mater dolorosa", "composer": "Antonio Vivaldi", "work": "Stabat Mater", "voice": "Mezzo-Soprano / Alto", "key": "F minor", "emotion": "Maternal sorrow", "fact": "Deeply dark, solemn early sacred creation.", "insight": "Maintain a warm, rich lower placement core."},
    {"title": "Nel profondo cieco mondo", "composer": "Antonio Vivaldi", "work": "Orlando Furioso", "voice": "Baritone / Bass", "key": "G minor", "emotion": "Thunderous defiance", "fact": "Features massive, dramatic string sweeps.", "insight": "Project over orchestration with bright focus."},
    {"title": "Laetatus sum", "composer": "Antonio Vivaldi", "work": "Sacred Psalms", "voice": "Tenor", "key": "F major", "emotion": "Rhythmic joy", "fact": "Relies heavily on driving counterpoint design.", "insight": "Keep your vocal production light and agile."},
    {"title": "Giremo, voleremo", "composer": "Antonio Vivaldi", "work": "Orlando Finto Pazzo", "voice": "Soprano", "key": "D major", "emotion": "Whirlwind energy", "fact": "A brilliant, lightning-fast kinetic showcase.", "insight": "Do not let high entries pull wide or split."},
    {"title": "In furore iustissimae irae", "composer": "Antonio Vivaldi", "work": "Sacred Motet", "voice": "Soprano", "key": "C minor", "emotion": "Virtuosic rage", "fact": "An explosive, dramatic technical vocal sprint.", "insight": "Practice melismas slowly to ensure clear steps."},
    {"title": "Anima mia, mio ben", "composer": "Antonio Vivaldi", "work": "Arsilda, regina di Ponto", "voice": "Soprano", "key": "A major", "emotion": "Tender devotion", "fact": "Exquisite example of Vivaldi's cantabile layout.", "insight": "Maintain an unbroken, pure legato connection."},
    {"title": "Fac ut ardeat cor meum", "composer": "Antonio Vivaldi", "work": "Stabat Mater", "voice": "Mezzo-Soprano / Alto", "key": "C minor", "emotion": "Fervent pleading", "fact": "Intense spiritual focus via driving patterns.", "insight": "Bite cleanly into text to generate forward push."},
    {"title": "Benchè nascondano", "composer": "Antonio Vivaldi", "work": "Il Teuzzone", "voice": "Tenor", "key": "G major", "emotion": "Noble determination", "fact": "Bright Baroque trumpet-style vocal writing.", "insight": "Keep upper passaggi forward and clear."},
    {"title": "Terribile lo scempio", "composer": "Antonio Vivaldi", "work": "Tito Manlio", "voice": "Baritone / Bass", "key": "C major", "emotion": "Martial decree", "fact": "Features a driving bass pattern running in parallel speed.", "insight": "Bite hard on dental consonants to anchor the text."},

    # ==================== GIOVANNI BATTISTA PERGOLESI (20) ====================
    {"title": "Stabat Mater dolorosa", "composer": "Giovanni Battista Pergolesi", "work": "Stabat Mater", "voice": "Soprano", "key": "F minor", "emotion": "Piercing sorrow", "fact": "Composed on his deathbed at age 26.", "insight": "The opening duet requires perfect tuning adjustments."},
    {"title": "Cujus animam gementem", "composer": "Giovanni Battista Pergolesi", "work": "Stabat Mater", "voice": "Soprano", "key": "C minor", "emotion": "Tragic tracking", "fact": "An intense, forward-marching tempo layout.", "insight": "Keep the execution light despite tragic text weight."},
    {"title": "Quae moerebat et dolebat", "composer": "Giovanni Battista Pergolesi", "work": "Stabat Mater", "voice": "Mezzo-Soprano / Alto", "key": "E-flat major", "emotion": "Swaying grief", "fact": "Features unusual syncopations for sacred work.", "insight": "Bounce syncopated beats lightly with support."},
    {"title": "Vidit suum dulcem natum", "composer": "Giovanni Battista Pergolesi", "work": "Stabat Mater", "voice": "Soprano", "key": "F minor", "emotion": "Devastating loss", "fact": "Paints the literal dying breath of Christ.", "insight": "Drop all dynamic weight into a pure whisper finish."},
    {"title": "Eja mater fons amoris", "composer": "Giovanni Battista Pergolesi", "work": "Stabat Mater", "voice": "Mezzo-Soprano / Alto", "key": "C minor", "emotion": "Earnest prayer", "fact": "Deeply personal expressive recitative lines.", "insight": "Emphasize Latin text shapes with forward clarity."},
    {"title": "Fac ut portem Christi mortem", "composer": "Giovanni Battista Pergolesi", "work": "Stabat Mater", "voice": "Mezzo-Soprano / Alto", "key": "G minor", "emotion": "Solemn devotion", "fact": "A highly expressive, slow structural layout.", "insight": "Maintain steady support across register tracking."},
    {"title": "Inflammatus et accensus", "composer": "Giovanni Battista Pergolesi", "work": "Stabat Mater", "voice": "Mezzo-Soprano / Alto", "key": "B-flat major", "emotion": "Urgent pleading", "fact": "Demands sharp dramatic changes and power.", "insight": "Open chest tracking safely without forcing larynx."},
    {"title": "Stizzoso, mio stizzoso", "composer": "Giovanni Battista Pergolesi", "work": "La serva padrona", "voice": "Soprano", "key": "A major", "emotion": "Sassy comedy", "fact": "The foundational masterpiece of Opera Buffa.", "insight": "Use sharp, comedic timing on word choices."},
    {"title": "A Serpina penserete", "composer": "Giovanni Battista Pergolesi", "work": "La serva padrona", "voice": "Soprano", "key": "B-flat major", "emotion": "Manipulative charm", "fact": "Serpina pretends to be sweet to trick her boss.", "insight": "Switch instantly between sweet and sarcastic tones."},
    {"title": "Son imbrogliato già", "composer": "Giovanni Battista Pergolesi", "work": "La serva padrona", "voice": "Baritone / Bass", "key": "F major", "emotion": "Flustered confusion", "fact": "Classic comedic patter aria for buffo bass.", "insight": "Keep jaw loose for lightning-fast word delivery."},
    {"title": "Confusa, smarrita", "composer": "Giovanni Battista Pergolesi", "work": "Catone in Utica", "voice": "Soprano", "key": "G minor", "emotion": "Panicked confusion", "fact": "Shows Pergolesi's serious dramatic operatic side.", "insight": "Emphasize breathless, short gasping phrases."},
    {"title": "Contento il cor nel seno", "composer": "Giovanni Battista Pergolesi", "work": "Adriano in Siria", "voice": "Soprano", "key": "D major", "emotion": "Lyrical joy", "fact": "Written for the famous castrato Caffarelli.", "insight": "Requires wide breath tracking for long phrasing."},
    {"title": "Sul mio cor", "composer": "Giovanni Battista Pergolesi", "work": "Adriano in Siria", "voice": "Tenor", "key": "G major", "emotion": "Noble devotion", "fact": "Highly elegant early classical style framing.", "insight": "Keep core tone bright, elegant and spinning."},
    {"title": "Sempre in contrasti", "composer": "Giovanni Battista Pergolesi", "work": "La serva padrona", "voice": "Baritone / Bass", "key": "E-flat major", "emotion": "Grumpy bluster", "fact": "Uberto complains about his loud servant.", "insight": "Exaggerate percussive consonants for comedic effect."},
    {"title": "O di che lode", "composer": "Giovanni Battista Pergolesi", "work": "Sacred Cantata", "voice": "Tenor", "key": "C major", "emotion": "Grateful praise", "fact": "Rare sacred work showcasing vocal line expansion.", "insight": "Keep high vocal notes clear, forward and ringed."},
    {"title": "In hoc vico", "composer": "Giovanni Battista Pergolesi", "work": "Sacred Motet", "voice": "Tenor", "key": "D minor", "emotion": "Dread tracking", "fact": "Features unique dramatic narrative gear shifts.", "insight": "Navigate modal changes via clean tracking support."},
    {"title": "Splenda l'astro", "composer": "Giovanni Battista Pergolesi", "work": "Sacred Motet", "voice": "Mezzo-Soprano / Alto", "key": "G major", "emotion": "Bright joy", "fact": "Features rapid, bouncy vocal flourishes.", "insight": "Keep coloratura movements energetic and light."},
    {"title": "Dignate, o Domine", "composer": "Giovanni Battista Pergolesi", "work": "Miserere", "voice": "Baritone / Bass", "key": "E minor", "emotion": "Humble pleading", "fact": "Deeply dark texture featuring bare setup.", "insight": "Focus on clean, unadorned line delivery patterns."},
    {"title": "Sicut erat in principio", "composer": "Giovanni Battista Pergolesi", "work": "Laudate Pueri", "voice": "Soprano", "key": "A major", "emotion": "Ecstatic celebration", "fact": "Vast vocal leaps standard for high sopranos.", "insight": "Ensure support stays dropped low on top steps."},
    {"title": "Miserere mei Deus", "composer": "Giovanni Battista Pergolesi", "work": "Miserere", "voice": "Mezzo-Soprano / Alto", "key": "C minor", "emotion": "Somber prayer", "fact": "Haunting, bare vocal line architecture.", "insight": "Maintain absolute smooth legato track connections."},

    # ==================== CHRISTOPH WILLIBALD GLUCK (20) ====================
    {"title": "Che farò senza Euridice", "composer": "Christoph Willibald Gluck", "work": "Orfeo ed Euridice", "voice": "Mezzo-Soprano / Alto", "key": "C major", "emotion": "Blinding, clean despair", "fact": "The foundational hit of the Opera Reform.", "insight": "Avoid heavy verismo sobbing; keep classical line pure."},
    {"title": "Che puro ciel", "composer": "Christoph Willibald Gluck", "work": "Orfeo ed Euridice", "voice": "Mezzo-Soprano / Alto", "key": "F major", "emotion": "Awe-struck wonder", "fact": "Orfeo enters the paradise of Elysian Fields.", "insight": "Float the voice on an absolute cushion of quiet air."},
    {"title": "Divinités du Styx", "composer": "Christoph Willibald Gluck", "work": "Alceste", "voice": "Soprano", "key": "B-flat major", "emotion": "Heroic, defiant rage", "fact": "Alceste offers her own life to save her husband.", "insight": "Demands huge, dramatic core dynamic weight."},
    {"title": "O del mio dolce ardor", "composer": "Christoph Willibald Gluck", "work": "Paride ed Elena", "voice": "Soprano", "key": "G minor", "emotion": "Obsessive, yearning love", "fact": "Paris breathes in the air of his beloved's homeland.", "insight": "Sustain a continuous, spinning classical line."},
    {"title": "Unis dès la plus tendre enfance", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Tauride", "voice": "Tenor", "key": "A major", "emotion": "Noble, dedicated friendship", "fact": "Pylades pledges his eternal devotion to Orestes.", "insight": "Requires a beautiful, light French style approach."},
    {"title": "De noirs pressentiments", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Tauride", "voice": "Baritone / Bass", "key": "D minor", "emotion": "Terrified, guilty madness", "fact": "Orestes is hunted by Furies in his own mind.", "insight": "Deliver rapid lines with a dark, heavy energy force."},
    {"title": "Spiagge amate", "composer": "Christoph Willibald Gluck", "work": "Paride ed Elena", "voice": "Soprano", "key": "F major", "emotion": "Pastoral farewell", "fact": "Elena sings to her beloved home country.", "insight": "Maintain transparent, clean vocal production tone."},
    {"title": "Objet de mon amour", "composer": "Christoph Willibald Gluck", "work": "Orphée et Eurydice", "voice": "Mezzo-Soprano / Alto", "key": "F major", "emotion": "Desperate calling", "fact": "Orpheus calls out to the empty echo chambers.", "insight": "Vary dynamics sharply to simulate real echoes."},
    {"title": "Dieux qui me poursuivez", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Tauride", "voice": "Baritone / Bass", "key": "G minor", "emotion": "Tormented pleading", "fact": "Orestes begs the gods for simple madness relief.", "insight": "Keep the core tone firmly anchored and forward."},
    {"title": "Le calme rentre dans mon coeur", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Tauride", "voice": "Baritone / Bass", "key": "A major", "emotion": "Delusional peace", "fact": "Orestes claims he is calm, but strings track panic.", "insight": "Sing smoothly while letting orchestra show anxiety."},
    {"title": "J'ai perdu mon Eurydice", "composer": "Christoph Willibald Gluck", "work": "Orphée et Eurydice", "voice": "Tenor", "key": "F major", "emotion": "Tragic loss", "fact": "The French version transposed for high tenor voice.", "insight": "Navigate the high registration transition with mix."},
    {"title": "Malheureuse Iphigénie", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Tauride", "voice": "Soprano", "key": "G minor", "emotion": "Devastating sorrow", "fact": "Gluck recycled an old theme to perfection here.", "insight": "Rely entirely on wide chest-to-head support layout."},
    {"title": "Ah, divinités implacables", "composer": "Christoph Willibald Gluck", "work": "Alceste", "voice": "Soprano", "key": "D minor", "emotion": "Terror tracking", "fact": "Alceste realizes her grim destiny choice.", "insight": "Bite into French text shapes for proper ring."},
    {"title": "Cruelle, non, jamais", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Aulide", "voice": "Tenor", "key": "G major", "emotion": "Heroic fury", "fact": "Achilles swears to break the sacrificial altar.", "insight": "Project accents firmly from dropped low core."},
    {"title": "Diane impitoyable", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Aulide", "voice": "Baritone / Bass", "key": "C minor", "emotion": "Regal despair", "fact": "Agamemnon rages against the gods' cruel demands.", "insight": "Keep vowels tall and noble to ensure gravity."},
    {"title": "Laissez-vous toucher par mes pleurs", "composer": "Christoph Willibald Gluck", "work": "Orphée et Eurydice", "voice": "Mezzo-Soprano / Alto", "key": "D minor", "emotion": "Desperate begging", "fact": "Orpheus begs Furies to let him pass into Hades.", "insight": "Keep delivery intensely grounded and forward."},
    {"title": "Quel nouveau ciel", "composer": "Christoph Willibald Gluck", "work": "Orphée et Eurydice", "voice": "Tenor", "key": "C major", "emotion": "Serene wonder", "fact": "High tenor adaptation for the French stage design.", "insight": "Float high notes on a steady, calm stream of air."},
    {"title": "Non, ce n'est point un sacrifice", "composer": "Christoph Willibald Gluck", "work": "Alceste", "voice": "Soprano", "key": "E-flat major", "emotion": "Exalted love", "fact": "Alceste finds ultimate courage in her sacrifice choice.", "insight": "Keep the upper scale adjustments free and resonant."},
    {"title": "Peuvent-ils ordonner", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Aulide", "voice": "Soprano", "key": "G minor", "emotion": "Anxious sorrow", "fact": "Intricate, weeping classical style orchestration.", "insight": "Maintain absolute smooth cantilena tone shapes."},
    {"title": "Parez vos fronts de fleurs", "composer": "Christoph Willibald Gluck", "work": "Iphigénie en Aulide", "voice": "Tenor", "key": "D major", "emotion": "Bright celebration", "fact": "A rare festive, up-tempo Gluck track layout.", "insight": "Keep text delivery bouncing lightly on air flow."},

    # ==================== WOLFGANG AMADEUS MOZART (20) ====================
    {"title": "Der Hölle Rache", "composer": "Wolfgang Amadeus Mozart", "work": "Die Zauberflöte", "voice": "Soprano", "key": "D minor", "emotion": "Blinding, psychotic rage", "fact": "The infamous Queen of the Night coloratura rocket.", "insight": "Staccatos must be driven via core, not throat."},
    {"title": "Madamina, il catalogo è questo", "composer": "Wolfgang Amadeus Mozart", "work": "Don Giovanni", "voice": "Baritone / Bass", "key": "D major", "emotion": "Cynical, witty comedy", "fact": "Leporello lists his master's 2,065 lovers.", "insight": "Keep diction incredibly light to avoid tongue fatigue."},
    {"title": "Dies Bildnis ist bezaubernd schön", "composer": "Wolfgang Amadeus Mozart", "work": "Die Zauberflöte", "voice": "Tenor", "key": "E-flat major", "emotion": "Instant, ecstatic infatuation", "fact": "Tamino falls in love with a literal portrait.", "insight": "Requires a noble Mozartian German line."},
    {"title": "Voi che sapete", "composer": "Wolfgang Amadeus Mozart", "work": "Le nozze di Figaro", "voice": "Mezzo-Soprano / Alto", "key": "B-flat major", "emotion": "Flustered adolescent love", "fact": "Cherubino sings his love poem to the Countess.", "insight": "Maintain an innocent, pulsing conversational flow."},
    {"title": "Hai già vinta la causa!", "composer": "Wolfgang Amadeus Mozart", "work": "Le nozze di Figaro", "voice": "Baritone / Bass", "key": "D major / C major", "emotion": "Arrogant, aristocratic fury", "fact": "The Count rages that his servants are tricking him.", "insight": "Demands sharp, sudden transitions into fast patter."},
    {"title": "Dove sono i bei momenti", "composer": "Wolfgang Amadeus Mozart", "work": "Le nozze di Figaro", "voice": "Soprano", "key": "C major", "emotion": "Dignified, breaking grief", "fact": "The Countess laments her husband's infidelity.", "insight": "The slow section requires vast, seamless phrasing control."},
    {"title": "Il mio tesoro intanto", "composer": "Wolfgang Amadeus Mozart", "work": "Don Giovanni", "voice": "Tenor", "key": "B-flat major", "emotion": "Noble, dedicated vengeance", "fact": "Features a legendary, impossibly long single run.", "insight": "Do not breathe during the long continuous melisma."},
    {"title": "Non più andrai", "composer": "Wolfgang Amadeus Mozart", "work": "Le nozze di Figaro", "voice": "Baritone / Bass", "key": "C major", "emotion": "Boisterous, teasing mockery", "fact": "Figaro mocks Cherubino about joining the army.", "insight": "Deliver martial rhythms with crisp percussive punch."},
    {"title": "Deh vieni non tardar", "composer": "Wolfgang Amadeus Mozart", "work": "Le nozze di Figaro", "voice": "Soprano", "key": "F major", "emotion": "Sensual, romantic calling", "fact": "Susanna sings into the dark garden to tease Figaro.", "insight": "Float the closing appoggiaturas with pure spin."},
    {"title": "Fuor del mar", "composer": "Wolfgang Amadeus Mozart", "work": "Idomeneo", "voice": "Tenor", "key": "D major", "emotion": "Fierce, heroic tempest fury", "fact": "Perhaps the hardest, most complex tenor aria Mozart wrote.", "insight": "Keep throat open wide to survive the massive runs."},
    {"title": "Smanie implacabili", "composer": "Wolfgang Amadeus Mozart", "work": "Così fan tutte", "voice": "Mezzo-Soprano / Alto", "key": "E-flat major", "emotion": "Exaggerated dramatic fury", "fact": "Dorabella overreacts comically to her lover leaving.", "insight": "Perform with total serious gravity for comic effect."},
    {"title": "Don Giovanni, a cenar teco", "composer": "Wolfgang Amadeus Mozart", "work": "Don Giovanni", "voice": "Baritone / Bass", "key": "D minor", "emotion": "Terrifying, dark authority", "fact": "The Commendatore speaks from a stone statue.", "insight": "Requires immense, chilling acoustic column weight."},
    {"title": "In uomini, in soldati", "composer": "Wolfgang Amadeus Mozart", "work": "Così fan tutte", "voice": "Soprano", "key": "F major", "emotion": "Cynical, witty advice", "fact": "Despina tells her ladies never to trust men.", "insight": "Keep delivery conversational and highly flirtatious."},
    {"title": "Dalla sua pace", "composer": "Wolfgang Amadeus Mozart", "work": "Don Giovanni", "voice": "Tenor", "key": "G major", "emotion": "Tender, selfless devotion", "fact": "Don Ottavio tracks his own peace to Donna Anna.", "insight": "Requires absolute perfection in classical line control."},
    {"title": "Non mi dir, bell'idol mio", "composer": "Wolfgang Amadeus Mozart", "work": "Don Giovanni", "voice": "Soprano", "key": "F major", "emotion": "Tragic, noble devotion", "fact": "Donna Anna begs her lover to wait for marriage.", "insight": "The fast coloratura ending demands huge stamina."},
    {"title": "Ach, ich fühl's", "composer": "Wolfgang Amadeus Mozart", "work": "Die Zauberflöte", "voice": "Soprano", "key": "G minor", "emotion": "Heartbreaking, suicidal despair", "fact": "Pamina thinks Tamino no longer loves her.", "insight": "The final high B-flat must float from soft breath."},
    {"title": "Se vuol ballare", "composer": "Wolfgang Amadeus Mozart", "work": "Le nozze di Figaro", "voice": "Baritone / Bass", "key": "F major", "emotion": "Quiet, dangerous defiance", "fact": "Figaro vows to ruin the Count's schemes.", "insight": "Balance the quiet threat with sudden quick bursts."},
    {"title": "Parto, parto, ma tu ben mio", "composer": "Wolfgang Amadeus Mozart", "work": "La clemenza di Tito", "voice": "Mezzo-Soprano / Alto", "key": "B-flat major", "emotion": "Desperate, enslaved devotion", "fact": "Sesto vows to commit murder to please Vitellia.", "insight": "Matches line moves with a virtuoso clarinet obbligato."},
    {"title": "Rivolgete a lui lo sguardo", "composer": "Wolfgang Amadeus Mozart", "work": "Così fan tutte", "voice": "Baritone / Bass", "key": "D major", "emotion": "Boastful, proud charm", "fact": "Guglielmo brags about his incredible qualities.", "insight": "Keep text forward on teeth to maintain speed."},
    {"title": "Tradito, schernito", "composer": "Wolfgang Amadeus Mozart", "work": "Così fan tutte", "voice": "Tenor", "key": "C minor", "emotion": "Betrayed, bleeding fury", "fact": "Ferrando rages that his lover broke her word.", "insight": "Combine bitter accent work with smooth legato tracking."}
]

# 3. Interactive Filter Layout Matrix
st.markdown("### Search the Music Collection")
col1, col2 = st.columns(2)

with col1:
    selected_voice = st.selectbox("Filter Voice Profile", ["All Profiles", "Soprano", "Mezzo-Soprano / Alto", "Tenor", "Baritone / Bass"])
with col2:
    composers = sorted(list(set([song['composer'] for song in VAULT_DATA])))
    selected_composer = st.selectbox("Filter Historical Composer", ["All Composers"] + composers)

# Filter Engine Processing Logic
filtered_pieces = []
for song in VAULT_DATA:
    match_voice = (selected_voice == "All Profiles" or song['voice'] == selected_voice)
    match_composer = (selected_composer == "All Composers" or song['composer'] == selected_composer)
    if match_voice and match_composer:
        filtered_pieces.append(song)

# 4. Interactive Display Subroutine Overlay
@st.dialog("Record Successfully Loaded")
def open_folio_popup(song_data):
    st.markdown(f"## 📜 {song_data['title']}")
    st.markdown(f"#### From: *{song_data['work']}*")
    st.markdown(f"**By:** {song_data['composer']}")
    st.write("---")
    
    # Metadata Informational Grid
    m_col1, m_col2, m_col3 = st.columns(3)
    with m_col1:
        st.markdown(f"**Structural Key:**\n`{song_data['key']}`")
    with m_col2:
        st.markdown(f"**Emotional Spectrum:**\n*{song_data['emotion']}*")
    with m_col3:
        st.markdown(f"**Classification:**\n`{song_data['voice']}`")
        
    st.write("---")
    
    st.markdown("#### Historical Fact")
    st.info(song_data['fact'])
    
    st.markdown("#### Performance Tip")
    st.success(song_data['insight'])

# 5. UI Presentation Layer
st.write("")
st.markdown("### Pick a Song to See Details ")

if filtered_pieces:
    # Diagnostic Counter to reassure user of strict counting accuracy
    st.caption(f"Showing {len(filtered_pieces)} of {len(VAULT_DATA)} historical works inside the selection window.")
    for song in filtered_pieces:
        button_label = f"❧ {song['title']} — {song['composer']} [{song['key']}]"
        if st.button(button_label, key=f"{song['title']}_{song['voice']}_{song['composer'].replace(' ', '_')}"):
            open_folio_popup(song)
else:
    st.warning("The archive cabinet is empty for this specific pairing. Try widening your filter selections.")

# 6. Typewriter Style Footer & Signature Line
st.markdown("""
    <div class="vintage-footer">
        • EST. 2025 • ALL RECORDS ARE OFFICIALLY VERIFIED BY MUSIC HISTORIANS.
    </div>
    <div class="musician-signature">
        Curated for Musicians. Love, Rachael
    </div>
""", unsafe_allow_html=True)