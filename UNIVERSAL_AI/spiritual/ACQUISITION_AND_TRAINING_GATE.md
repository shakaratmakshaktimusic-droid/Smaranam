# Spiritual Corpus Acquisition and Training Gate

**Date:** 2026-12-16  
**Status:** Source discovery started; no copyrighted lecture/book corpus ingested; no spiritual training run authorised yet.

## Collection order

| Priority | Collection | Canonical discovery lead | First action | Training gate |
|---|---|---|---|---|
| 1 | Vedabase / Srila Prabhupada books and purports | https://vedabase.io/en/ | Bibliography by book, edition, language, chapter and verse; retain translation/purport hierarchy | Written/explicit BBT and archive permission for train use |
| 2 | Srila Prabhupada lectures, conversations and letters | https://srimayapurdhama.com/srilaprabhupada/lectures-mayapur/ and https://www.prabhupada.com/ | Recording IDs, date/place, source audio, transcript version and timestamps | Rights-holder approval for transcript/audio processing and train use |
| 3 | Amarendra Prabhu / Amarendra Dasa | https://amarendradasa.com/ and https://iskconboston.org/people/amarendra-dasa | Catalogue individual classes and articles; confirm speaker and recording source | Permission from speaker/recording rights holder |
| 4 | Srila Gour Govinda Swami Maharaj | https://taptajivanam.com/ and https://www.gourgovindaswami.org/the-archives-project | Catalogue original audio/video, published books and verified transcripts | Permission from archive/publisher/rights holder |
| 5 | HH Radha Govind Das Goswami Maharaj | https://www.youtube.com/@HHRadhaGovindDasGoswami | Catalogue complete lectures, playlists, dates, languages and timestamp locators | Permission from channel/recording rights holder |
| 6 | Other Vaishnava acharyas and speakers | Teacher-specific official archives; e.g. https://harikatha.com/ and https://new.jayapatakaswamiarchives.net/ | Add one teacher/tradition at a time with authority and lineage metadata | Per-collection rights and provenance review |

## Source distinctions

- Srila Prabhupada's books, purports, lectures and letters are separate source types and should not be merged into one authorless text stream.
- Amarendra Prabhu's talks are attributed to him. ISKCON Boston describes him as a diksha disciple of HH Radha Govinda Dasa Goswami Maharaj; this biographical link does not make his words interchangeable with Maharaj's.
- Srila Gour Govinda Swami's own lectures/books are a distinct teacher collection, with audio/transcript links and his Gaudiya lineage context preserved.
- HH Radha Govind Das Goswami Maharaj's kathas are attributed to him, with full video IDs and timestamped passages.
- “Other Vaishnavas” is an extensible set, not a single blended author. Store sampradaya, lineage, institution and differences in emphasis/siddhanta explicitly.

## What we may do before permission

- Store source names, public URLs, bibliographic metadata, video IDs, recording dates, titles, durations, public catalogue information and links, subject to site terms.
- Build empty structured source records and retrieval/indexing code.
- Create synthetic fixtures to test verse/purport links, timestamps, attribution, rights gating and search.
- Create original evaluation questions and expected citation requirements without copying protected passages.
- Read/view sources through the normal authorised interface and write short factual metadata notes.

## What we must not do without permission

- Bulk-download books, lectures, videos, audio or transcripts.
- Scrape Vedabase or use a downloadable mirror as a proxy for BBT permission.
- Transcribe or store complete YouTube lectures automatically.
- Add copyrighted source text/audio to the model-training corpus.
- Treat “public”, “free”, “open in browser”, “available offline” or “download button” as permission for AI training.
- Claim a source is rights-cleared until the permitted operations explicitly include train.

## Training sequence once cleared

1. Rights-reviewed source manifest and SHA-256 content hashes.
2. Verify edition, speaker, language and transcript against audio.
3. Preserve whole-work boundaries and split by book/lecture, never random chunks from the same source across train/test.
4. Keep translation, purport, commentary, transcript and assistant-authored summary as distinct segment types.
5. Train from random initialisation only, using approved source text; no pretrained weights or cloud API.
6. Evaluate held-out works for next-token quality, faithful retrieval, source attribution, doctrinal distinction, quotation accuracy and abstention.
7. Compare retrieval-augmented knowledge access with weight-only learning. Do not assume weight training is the best storage mechanism for exact scriptural knowledge.
8. Only then continue the broader language/agent architecture programme.

## Permission request checklist

Ask each publisher/archive/speaker for written permission that explicitly covers:
- local digital storage and backup;
- text/audio/video transcription and transformation;
- indexing and retrieval in an offline Android application;
- use as training data for a model whose weights are trained from random initialisation;
- whether model weights/checkpoints may be distributed, and under what terms;
- attribution, quotation, territory, duration, derivative works and revocation conditions.

Permission for personal listening, reading, classroom use or website display is not assumed to cover any of the above.
