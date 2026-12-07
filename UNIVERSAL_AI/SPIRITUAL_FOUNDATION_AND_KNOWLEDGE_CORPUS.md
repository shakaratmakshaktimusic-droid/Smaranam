# Spiritual Foundation and Knowledge Corpus

**Status:** Foundational requirement; corpus design and source verification phase  
**Applies to:** Universal On-Device Intelligence / Smaranam AI  
**Working branch:** `research/universal-on-device-intelligence`

## 1. Foundational priority

Before broad assistant capability training, establish a carefully sourced spiritual knowledge and principles layer rooted in Gaudiya Vaishnava siddhanta, with Srila Prabhupada's teachings as the primary project-specific reference framework. The system must learn the principles, vocabulary, sources, context, and methods of interpretation before it is asked to apply them to personal or ethical questions.

This is a priority for the assistant's spiritual reasoning and guidance. It does **not** mean that raw religious material should be indiscriminately poured into model weights, or that the entire general-purpose model must be trained only on religious material. Build a verified, searchable, versioned knowledge corpus and a transparent reasoning/provenance layer first; consider any later training on curated examples as a separate, measured experiment.

## 2. Source hierarchy and attribution

The system must never flatten all sources into one undifferentiated voice. Every item must retain author/speaker, work or event, date when known, tradition/lineage, source URL or archive identifier, language, edition/translation, rights/licence status, and confidence/verification status.

### Tier A — primary scriptural texts and authorised editions
- Bhagavad-gita, Srimad-Bhagavatam, Sri Caitanya-caritamrta, Sri Isopanisad, Upadesamrta/Nectar of Instruction, Nectar of Devotion, and other relevant primary texts.
- Preserve original Sanskrit/Bengali/Braj text where available, transliteration, word meanings, translation, purport/commentary, edition and verse/chapter identifiers as separate fields.
- Do not merge a verse, translation, purport, and later explanation into one unattributed paraphrase.

### Tier B — Srila Prabhupada's own works and recorded teachings
- Books, original editions, essays, Back to Godhead writings, letters, lectures, conversations, morning walks, interviews, and other authenticated recordings/transcripts.
- Give exact book/chapter/verse or recording date/time/location identifiers wherever available.
- Prefer verified archival records and original editions; retain variants and editorial history rather than silently overwriting them.
- Distinguish Prabhupada's direct words from edited compilations, later summaries, disciples' recollections, and third-party interpretations.

### Tier C — Gaudiya Vaishnava acharyas and historical lineage sources
- Study the relevant previous acharyas, their works, and reliable lineage/history material, including the theological context in which Prabhupada presents the sampradaya.
- Attribute each teaching to its actual author and tradition. Do not falsely present every Gaudiya source as an ISKCON position or every ISKCON position as the sole view of all Gaudiya Vaishnavas.
- Record historical, theological and institutional claims separately, with sources and any documented disagreements.

### Tier D — ISKCON institutional and educational material
- GBC resolutions, constitution, official educational materials, policy documents, and official explanations.
- Treat these as sources for ISKCON's institutional positions and governance, not as substitutes for scripture or Prabhupada's own words.
- Record document date/version and whether a statement is a formal resolution, educational explanation, local policy, or an individual's view.

### Tier E — other Vaishnava sampradayas, contemporary acharyas and speakers
- Include other Vaishnava traditions and contemporary teachers when relevant, with clear lineage/tradition and speaker attribution.
- Do not automatically merge differences in theology, practice, mantra, rasa, guru-tattva, or sadhana. Explain the differences respectfully and accurately.
- In particular, Shri Hit Premanand Govind Sharan Ji Maharaj's teachings should be represented as his own teachings in their Radhavallabh Sampradaya context. Available biographical and satsang sources identify him with that tradition, whose devotional emphasis is distinct from the ISKCON/Brahma-Madhva-Gaudiya institutional framework. He can be a valuable source for learning and comparison, but his teachings must not be silently relabelled as Prabhupada's or as ISKCON doctrine. Where teachings align, state the shared point; where emphasis or siddhanta differs, preserve and explain the distinction.
- Extend this approach to all other Vaishnava speakers and teachers: source first, attribution always, comparison without forced harmonisation.

### Tier F — public discussions, videos, websites and community material
- Use public online material to discover sources, locate talks, understand contemporary questions, and add context.
- It is not automatically authoritative merely because it is popular, devotional, widely shared, or hosted on a video platform.
- Verify claims against primary texts, authenticated recordings, established lineage sources, and official documents.
- Label personal opinions, disputed claims, unattributed quotations, edited clips, translations, and uncertain material accordingly.

## 3. Videos and audio: preserve the actual source

- Build a catalogue of relevant lectures, kirtans, classes, Q&A sessions, interviews and discussions, including official channels and authenticated archives.
- Capture metadata (speaker, title, date, channel/organisation, URL, duration, language, topics, timestamps) and link every transcript segment to its exact timestamp.
- Use transcripts only where lawfully available or where transcription/processing is permitted. Respect copyright, platform terms, privacy and applicable law. Publicly viewable does not automatically mean permission to bulk-download, copy, train on, or redistribute.
- Prefer official transcripts, authorised archives, open-licensed material, and rights-holder permission. Where reuse rights are unclear, store bibliographic metadata and links, not unauthorised copies.
- Human-check important quotations and doctrinally sensitive passages against the audio/video. Mark machine transcripts as unverified until checked.
- Preserve original language alongside translations. Do not treat an automated translation as the speaker's exact words.

## 4. Required knowledge record

Each source passage should be stored as a structured record containing, where available:

- stable source ID and exact citation locator;
- author/speaker and role;
- sampradaya/lineage and institutional affiliation (if known);
- work, edition, event, recording date, and timestamp;
- original-language text and script;
- transliteration, literal translation, published translation, and explanatory paraphrase as distinct fields;
- topic/concept tags and links to related passages;
- source type and authority tier;
- URL/archive location and retrieval date;
- copyright/licence/permission and permitted-use notes;
- verification status, reviewer notes, variant readings and confidence;
- whether the passage is direct quotation, commentary, institutional policy, personal teaching, or secondary report.

Never invent citations, verses, quotations, lineage facts, or speaker intent.

## 5. How the assistant should reason from this foundation

For a spiritual or values-related question, the assistant should:

1. Identify what the user is actually asking and whether it is spiritual, practical, factual, medical, legal, or mixed.
2. Retrieve the most relevant primary source passages and their context.
3. Identify the source's tradition and authority tier.
4. Separate direct scriptural statements, Prabhupada's purports/instructions, other acharyas' commentaries, ISKCON institutional positions, other sampradaya teachings, and the assistant's own synthesis.
5. Check whether there are genuine differences of emphasis or siddhanta; do not hide them.
6. Explain the reasoning in accessible language and cite exact sources.
7. State uncertainty or lack of a clear source rather than inventing a definitive spiritual ruling.
8. Avoid claiming to be a guru, acharya, spiritual authority, or substitute for qualified guidance from the user's own guru/sadhu/sastra context.
9. Do not turn a spiritual principle into coercion, shame, or unsafe practical advice. For medical, mental-health, legal, or safety matters, clearly distinguish spiritual encouragement from qualified professional guidance.

The assistant should be able to answer both: “What does Srila Prabhupada teach about this?” and “How do different Vaishnava traditions explain this?” These are different questions and must not be conflated.

## 6. Corpus-building sequence

1. Create a source register and rights register before bulk acquisition.
2. Secure a verified digital text collection of core scriptures and Prabhupada's works.
3. Add authenticated lectures, conversations, letters and other spoken-word records with timestamps.
4. Build a concept index and cross-reference passages across scripture, purports, lectures and letters.
5. Add Gaudiya acharya sources and ISKCON institutional material with separate provenance.
6. Add Premanand Maharaj/Bhajan Marg materials and other Vaishnava traditions as attributed, distinct collections.
7. Add wider public videos and internet sources only after provenance, quality and rights checks.
8. Create question-answer evaluation sets covering siddhanta, source attribution, conflicting interpretations, uncertainty, practical application and hallucination resistance.
9. Only after retrieval and citation quality is reliable, evaluate whether carefully curated examples should be used in training our own randomly initialised model. Do not use raw web/video scraping as a substitute for curated learning.

## 7. Initial source leads (not blanket permission to copy)

- Bhaktivedanta Archives: https://www.prabhupada.com/ — describes itself as the official repository for Prabhupada's documents, manuscripts, correspondence, audio recordings, photographs and films.
- BBT titles: https://bbt.se/list-of-titles — catalogue of books by Srila Prabhupada.
- ISKCON Constitution: https://constitution.iskcon.org/ — institutional theological and governance documents; record exact version/date.
- ISKCON Ministry of Education: https://iskconeducation.org/ — educational materials.
- Bhaktivedanta GBC resolutions: https://gbc.iskcon.org/ — formal institutional resolutions; preserve resolution dates and scope.
- Bhajan Marg verified YouTube channel: https://www.youtube.com/@BhajanMarg — source lead for Premanand Maharaj's recorded satsangs; catalogue individual recordings and timestamps and verify rights before reuse.
- Official/authorised sources for other Vaishnava sampradayas should be added after verification.

The online sources above are starting points for source discovery. Their contents, licensing, completeness and authority must be checked individually. A search result or third-party archive is not automatically a canonical source.

## 8. Acceptance criteria for this foundation

This phase is not complete until:
- core scripture and Prabhupada source coverage is inventoried with measurable completeness;
- important quotations can be traced to exact passages/recordings;
- source attribution and tradition distinctions survive retrieval and summarisation;
- the system can say “I don't know” when sources are missing or disputed;
- tests detect fabricated verses, false attributions, conflation of traditions and missing citations;
- rights and privacy checks are documented for every ingested collection;
- the assistant can answer representative questions with source-grounded explanations, not merely repeat keywords.

## 9. Non-goals and safeguards

- Do not claim to have ingested “everything on the internet”; that is not a verifiable or stable scope.
- Do not equate popularity with spiritual authority.
- Do not present all Vaishnava traditions as doctrinally identical.
- Do not train the model to imitate a living guru or claim their authority.
- Do not let untrusted web content rewrite the project's principles or system policy.
- Do not silently change this source hierarchy. Any major change requires an explicit recorded decision.
