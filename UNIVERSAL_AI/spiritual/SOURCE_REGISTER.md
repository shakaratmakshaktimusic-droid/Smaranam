# Spiritual Corpus — Source Register

**Status:** Initial source discovery only. No source is yet approved for bulk copying or model training.  
**Last reviewed:** 2026-12-07

This register separates a source's usefulness and provenance from permission to copy, index, redistribute or train on its contents. A public webpage is not automatically a licensed dataset. Verify current terms with the rights holder before ingestion.

| Source ID | Collection | Starting source | Why it matters | Provenance assessment | Rights / ingestion status | Next action |
|---|---|---|---|---|---|---|
| SP-SCRIPTURE-BBT | Core scripture / Prabhupada books | https://www.bbt.org/books | Publisher catalogue lists Bhagavad-gita As It Is, Srimad-Bhagavatam, Sri Caitanya-caritamrta and other titles | Publisher catalogue; edition-level verification still required | Not cleared for bulk copying or training | Identify official online text access and obtain written/explicit permitted-use terms |
| SP-BBT-ONLINE | Digital publications | https://www.bbt.org/online-publications | BBT points to Vedabase, Krishna.com, e-books, audiobooks and apps | Publisher's own directory of digital resources | Access is not a blanket reuse licence | Catalogue linked collections; check each site's terms |
| SP-ARCHIVE-ABOUT | Prabhupada archive | https://www.prabhupada.com/About/AAbout.html | Archives describes itself as repository for documents, manuscripts, correspondence, audio, photos and films | Strong archival source lead; item-level authenticity/provenance still to be recorded | No bulk-use permission assumed | Request or verify permitted scholarly indexing/transcript use |
| SP-ARCHIVE-DOCS | Letters / manuscripts / transcripts | https://www.prabhupada.com/Collections/Documents.html | Identifies manuscripts, audio transcripts, letters and other documents | Archive collection description | No blanket copying/training permission assumed | Build item catalogue and rights status per item |
| SP-ARCHIVE-AUDIO | Original audio and reverified transcripts | https://www.prabhupada.com/Collections/Audio2.html | Archive reports original 1966–1977 audio and transcripts reverified against original audio | High-value primary-recording lead; transcript edition/version must be captured | Download/use terms need verification | Catalogue recording IDs, dates, languages and transcript availability |
| SP-VEDABASE | Searchable BBT library | https://vedabase.io/ | Searchable scripture/book text collection | Widely used digital source; verify exact edition and text provenance per title | Terms and rights must be checked before extraction or training | Test citation locators and edition metadata; request permitted data access |
| SP-PRABHUPADA-IO | Digital text archive | https://prabhupada.io/ | Describes a downloadable offline text archive of books, verses, purports, lectures and letters | Useful secondary project lead; compare texts against authoritative editions | Its claim of free access does not itself establish copyright licence for redistribution/training | Inspect licence, terms, source history, version and text diffs before use |
| SP-ISKCON-EDU | ISKCON education | https://iskconeducation.org/ | Educational materials and learning resources | Institutional source lead; individual resources need author/date | Per-resource rights review required | Catalogue resources and source type |
| SP-ISKCON-GBC | ISKCON governance | https://gbc.iskcon.org/ | GBC resolutions and institutional decisions | Primary source for formal GBC resolutions only | Per-document rights review required | Capture resolution number, date, status and scope |
| SP-ISKCON-CONST | ISKCON constitution | https://constitution.iskcon.org/ | Institutional constitution and governance context | Official institutional source lead | Check current version and reuse terms | Record version/date and relevant clauses |
| SP-PREMANAND-VIDEO | Premanand Maharaj satsangs | https://www.youtube.com/@BhajanMarg | Channel identifies itself as Bhajan Marg and publishes Maharaj's satsangs / ekantik vartalaap | Official-channel lead; verify each video and attribution | YouTube availability is not permission to download, transcribe in bulk, train or redistribute | Catalogue metadata/timestamps; use permitted transcripts or obtain permission |
| SP-RADHAVALLABH-SECONDARY | Radhavallabh context | https://radhavallabhtimes.com/c/satsang | Secondary collection links to Bhajan Marg videos and identifies itself as non-official | Explicitly secondary, not an institutional authority | Per-item rights; no blanket reuse | Use only as discovery aid, verify with primary/official source |

## Rules for approving a source

A source is not ingestion-approved until the record includes:
1. Exact work/item title, author/speaker, publisher/archive/channel and stable URL or identifier.
2. Edition, date, language, transcript/version and exact locator (page, verse, timestamp or document section).
3. Provenance check against an authoritative source where possible.
4. Licence, copyright owner and permitted operations: view, quote, download, store, index, transform, train, redistribute.
5. Any restrictions, attribution wording, territory, expiry or permission contact.
6. Text integrity check and cryptographic hash for the acquired permitted file.
7. Reviewer and review date.

## First acquisition order

1. Build a complete bibliography of core scriptures and Prabhupada works, including all purports and edition information.
2. Verify authoritative text access and reuse permissions before bulk ingestion.
3. Catalogue authenticated Prabhupada audio and transcript records, keeping recording and transcript linked.
4. Catalogue official ISKCON institutional material separately from individual devotee publications.
5. Catalogue Premanand Maharaj's official-channel recordings with timestamps and Radhavallabh attribution; do not bulk-download.
6. Expand to other Vaishnava sampradaya collections only with equally careful provenance and attribution.

## Important copyright and integrity safeguard

A publisher/archive may provide access for reading while retaining rights over the text, audio, scans or database. The project must not assume that public access, a downloadable file, or a website's “free” claim grants permission for model training or redistribution. If permission is unclear, retain bibliographic metadata and links, and use only limited quotations where lawful.
