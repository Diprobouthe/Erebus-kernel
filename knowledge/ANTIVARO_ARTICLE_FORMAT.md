# ANTIVARO_ARTICLE_FORMAT 1.0

Paste the entire TOML into the article admin import field. Validate and preview, then create a draft. Existing drafts accept imports with matching locale and slug; saving and publication remain explicit.

```toml
format_name = "ANTIVARO_ARTICLE_FORMAT"
format_version = "1.0"
[article]
locale = "EL"
slug = "example-article"
title = "Τίτλος"
subtitle = ""
author = "ΑΝΤΙΒΑΡΟ"
category = "international"
kind = "news"
body = '''
## Κείμενο
Το άρθρο σε Markdown.
'''
coverUrl = ""
coverAlt = ""
[[sources]]
label = "Example source"
url = "https://example.com/"
```

Categories: international, politics, economy, science, technology, society. Kinds: news, analysis, research. Sources are optional; exact duplicate URLs retain the first label. Only HTTP(S) URLs are accepted. URL syntax validation does not establish source availability or factual accuracy. No publication is performed by the parser.

## Kernel retrieval and authoring contract (2027-01-02)
Source: ANTIVARO PR #7, merged commit 784c817ebd3f9e0786f9414054ba1c422c310752; CI run 53272393394 passed. This is a versioned reference, not a second implementation. Before exporting, check current canonical files if accessible:
- https://github.com/Diprobouthe/ANTIVARO/blob/main/ARTICLE_FORMAT.md
- https://github.com/Diprobouthe/ANTIVARO/blob/main/server/antivaro/articleImport.ts
- https://github.com/Diprobouthe/ANTIVARO/blob/main/shared/articles.ts
- https://github.com/Diprobouthe/ANTIVARO/blob/main/server/antivaro/toml.ts
- https://github.com/Diprobouthe/ANTIVARO/blob/main/server/antivaro/acf.ts (ACF, not article schema)
- https://github.com/Diprobouthe/ANTIVARO/blob/main/client/src/pages/AdminArticles.tsx

Both ACF and AAF use the same TOML decoder, with distinct schemas. AAF accepts EL or EN, slug lowercase ASCII alphanumeric segments separated by single hyphens, 1–100 chars. All article fields shown above are required, even empty optional-content strings. Top-level and article unknown keys rejected. Limits (JS string lengths): raw 500000; title 250; subtitle 500; author 160; body 100000; coverAlt 300; URL 2048; sources max 100 before deduplication, labels 1–250. Publication requires nonempty title, author, body and coverAlt if coverUrl supplied. Parser trims text fields. Use TOML multiline literal strings for Markdown where safe; if content contains triple single quotes, use properly escaped TOML basic strings instead. Preserve user text and source labels/URLs when converting, do not silently rewrite or invent sources. Separate source list into [[sources]] records. Deliver raw TOML without surrounding prose in the copied payload. Syntax acceptance is not evidence verification. Explicitly distinguish unverified sources. No automatic slug generation; supply slug, match existing draft identity when editing. No automatic publishing. Direct ingestion API activation is separate and not assumed. No credentials or private case content belong here.
