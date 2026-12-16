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

## 10. Efficiency-first architecture — mandatory, not optional

The corpus must not require loading every book, transcript, video, embedding or model into RAM. The knowledge layer is designed for a small Android device from day one. The default design is **cold storage + compact indexes + selective retrieval + short evidence context**.

### 10.1 Separate the source archive from the active index

- Preserve lawful original source files in a versioned archive. Keep large audio/video files out of the active runtime path; normally retain metadata, links, transcript passages and timestamps in the searchable layer.
- Store canonical text in compact UTF-8 records, deduplicating identical passages while retaining edition/version differences as separate provenance records.
- Use stable IDs to connect a verse, its translation, Prabhupada's purport paragraphs, related lecture passages and cross-references. Never concatenate them into one indistinguishable text blob.
- Split text by meaningful structure: book → chapter → verse/section → purport paragraph → sentence/claim where needed. Keep parent links so the assistant can fetch surrounding context when required.
- Preserve a full purport as a retrievable parent unit. Index paragraph-level units for precise search, then fetch adjacent paragraphs or the whole purport only when the question requires it. Do not truncate a purport merely to save tokens if the omitted context changes its meaning.

### 10.2 Retrieval should be staged from cheap to expensive

1. **Intent and source filters:** identify likely topic, requested teacher/tradition, scripture/book, language, and source authority. Apply exact filters before semantic search.
2. **Lexical retrieval:** use compact token/term indexes for names, Sanskrit terms, verse references, quotations and exact phrases. This is the fast, deterministic first path.
3. **Concept and relation lookup:** use a small curated concept graph linking concepts, synonyms, related verses, purports, acharyas and recorded talks. Load only relevant graph neighbourhoods.
4. **Semantic retrieval:** investigate compact, on-device semantic indexing as an optional second path, not an assumed dependency. Compare a project-developed lightweight representation against lexical-only and hybrid baselines; no pretrained embedding checkpoint becomes the foundation.
5. **Evidence reranking:** rerank only a small candidate set using source authority, exactness, context completeness, tradition match and relevance. Avoid a second large model solely for reranking.
6. **Context assembly:** include the minimum sufficient passages, with parent context and exact citations. Expand retrieval only if evidence is incomplete or conflicting.
7. **Answer verification:** require each doctrinal claim to map to one or more retrieved evidence IDs. If evidence is weak, say so.

Use cheap deterministic retrieval for exact verse lookup and known concepts; reserve semantic computation for ambiguous natural-language questions. Cache repeated queries and frequently used source passages within a strict memory budget.

### 10.3 Purport-aware record structure

For a scripture passage, preserve separate linked records for:
- original verse and canonical locator;
- word-for-word meanings where available;
- published translation;
- Srila Prabhupada's complete purport, paragraph boundaries and edition provenance;
- other acharya commentaries, each separately attributed;
- relevant Prabhupada lecture/letter/conversation passages;
- cross-references and concept links.

The retrieval system should know that a purport belongs to a particular verse and edition, and should retrieve the whole relevant argument when necessary. It must not reduce a long theological explanation to a misleading isolated sentence.

### 10.4 On-device storage and memory controls

- Do not load the full corpus or full index into RAM. Use memory-mapped or paged/disk-resident structures where suitable and proven on Android.
- Partition indexes by collection, language and topic; load only the small relevant partition.
- Keep large original recordings outside the default offline pack. Provide explicit, user-controlled optional packs for audio/video or additional language collections.
- Compress cold text/archive data and evaluate index compression separately. Keep a small hot cache with an eviction policy and hard size cap.
- Do not duplicate the same source text in multiple formats without a demonstrated need. Derived indexes must be reproducible from canonical source records.
- Incremental updates should add/change only affected records and index partitions; avoid rebuilding the entire library for one new lecture.
- Offline baseline must include core scripture and core Prabhupada text collections. Optional collections can be downloaded in verified, signed/versioned packs when network access is available and explicitly permitted.
- No cloud lookup is required for ordinary spiritual answers after the relevant pack is installed.

### 10.5 Model-efficiency boundary

The knowledge base must remain useful even before the project's own general model is capable. Retrieval, exact citations, source filters, concept links and simple evidence templates should work independently. The developing model should receive only a compact evidence bundle, not the whole library.

Do not train the model to memorise the complete corpus as the only way to answer spiritual questions. Keep changing editions, new lectures, corrections and source additions in the retrievable knowledge layer. Model training may teach concepts and reasoning patterns using curated, rights-cleared examples, but citations must always be resolved against the live local source library.

### 10.6 Required efficiency measurements

Every retrieval experiment must record:
- total canonical corpus bytes and active index bytes;
- incremental update size and time;
- cold-start and warm query latency;
- p50/p95 retrieval latency;
- peak and steady-state RAM, including page-cache effects where measurable;
- CPU time and energy/battery impact where measurable;
- number of candidates examined and passages returned;
- prompt/evidence token or byte count;
- retrieval recall, precision, source-attribution accuracy and evidence sufficiency;
- answer faithfulness and citation correctness;
- performance offline and under low-storage conditions.

Set numeric budgets only after measuring the target phone and establishing a baseline. Do not invent a memory, latency or storage guarantee from total device RAM. Keep the user's ordinary phone experience responsive and do not run background indexing continuously; indexing should be incremental, scheduled, cancellable and preferably performed while charging/idle when the user permits it.

### 10.7 Required controlled experiments

Compare at least:
- exact/lexical retrieval only;
- lexical + curated concept graph;
- lexical + semantic retrieval;
- hybrid retrieval with selective context expansion.

Use identical question sets and source collections. Measure answer quality and source faithfulness alongside latency, RAM, storage and energy. A semantic/vector index is accepted only if its quality gain justifies its full installed size, runtime memory, CPU and battery cost on the actual target device.

## 11. Research references for efficiency (inspiration, not adopted dependencies)

- MobileRAG (2025) studies on-device retrieval with partitioned/partially loaded indexes and selective content reduction: https://arxiv.org/abs/2507.01079
- EdgeVDB (2026 preprint) explores a compact embedded mobile retrieval engine combining vector, lexical and structural signals: https://arxiv.org/abs/2612.07423
- MiniRFANN (2026) explores disk-resident, compressed vector retrieval and I/O-aware filtering for edge devices: https://link.springer.com/article/10.1007/s41019-025-00343-5
- Google AI Edge's RAG overview describes retrieving only a small relevant subset from a much larger document/photo collection for on-device use: https://developers.googleblog.com/en/on-device-rag/
- These works are prior-art references only. We must independently verify methods, licences and reproducibility, and implement our own minimal design or justify any library use. Their reported performance is not our performance.




## 11. User-confirmed first source priorities — 16 December 2026

The first source-acquisition and knowledge-grounding work must prioritise:
1. **Vedabase / Srila Prabhupada:** Bhagavad-gita, Srimad-Bhagavatam, Sri Caitanya-caritamrta, other books and purports, then authenticated lectures, conversations and letters. Preserve exact edition, verse/section and recording locators.
2. **Amarendra Prabhu (Amarendra Dasa):** catalogue his own audio/video classes and articles. ISKCON Boston's profile identifies him as a diksha disciple of HH Radha Govinda Dasa Goswami Maharaj and links his own website. Treat this as biographical provenance, not permission to copy or a reason to merge his words with his guru's.
3. **Srila Gour Govinda Swami Maharaj:** use Taptajivanam and the Ananda Sambada archive project as discovery/provenance leads for original lectures, videos, books and transcripts. Keep the recording as primary evidence and transcript version linked to it.
4. **HH Radha Govind Das Goswami Maharaj:** catalogue the channel and any authorised archive, retaining full video ID, title, date, language and timestamp locators.
5. **Other Vaishnava acharyas and speakers:** expand in a controlled teacher-by-teacher manner, retaining each person's tradition, lineage, institution, source authority and doctrinal distinctions.

### 11.1 Two separate outcomes: knowledge access and model training

- **Knowledge corpus first:** build the source catalogue, rights register, compact structured passage records, verse/purport parent-child links, lecture transcript timestamp links, and staged retrieval. This makes sources usable as cited information without requiring the entire corpus in model weights.
- **Training second:** use only documents/recordings for which the rights holder has explicitly permitted the intended training use, or material verified as public domain/open-licensed for that use. rights_verified=true must mean that model-training rights—not merely permission to view, quote, download, personally study or index—were checked.
- Do not use public webpages, YouTube videos, transcripts, Vedabase pages or freely downloadable archives as a training dataset merely because they are accessible. Vedabase's live page states that its content is used with permission of BBT International and that all rights are reserved. Obtain explicit BBT/rights-holder permission for any extraction, storage, indexing, transformation or model-training use not already granted.
- Where training permission is not available, retain bibliographic metadata, source URLs, exact locators and permitted short notes; retrieve from the source under its allowed terms rather than copying the protected content into training files.
- Do not train SAAF or another model on raw text before source identity, edition, rights, language, transcript accuracy and document-level train/validation/test splits are recorded.
- Never train the model to impersonate any named speaker. Train source attribution, doctrinal distinction, faithful summarisation and citation behaviour instead.

### 11.2 First acceptance gate

Before the first spiritual-text training run:
- a rights-reviewed manifest exists for every document and explicitly lists train among permitted operations;
- every record has an author/speaker, tradition, work/event, language, exact locator, canonical source and content hash;
- Prabhupada's verse, translation and complete purport remain linked but separately addressable;
- lecture transcript segments map to audio/video timestamps and unverified ASR is labelled unverified;
- the dataset split is by whole work/recording, not random chunks from the same lecture across train/test;
- test questions and answer keys are held out from training;
- source attribution, false-quotation, teacher-conflation and uncertainty tests pass.

### 11.3 Initial source discovery findings

- Vedabase's own landing page identifies it as a research tool for Prabhupada's teachings and states that content is used with permission of BBT International, all rights reserved. This is a high-priority canonical source lead, but not a training licence.
- Taptajivanam describes itself as an archive of Srila Gour Govinda Swami and lists books, more than 1,000 audio lectures, videos and transcripts in progress.
- Ananda Sambada documents the archive project and its stewardship history, and points to Taptajivanam as an archive collection.
- ISKCON Boston's Amarendra Dasa profile identifies his stated disciplic relationship and links his own website containing recordings and articles.
- The HH Radha Govind Das Goswami Maharaj YouTube channel is a discovery lead for Hindi/English kathas and recordings; video availability alone is not a transcript or training licence.
