# Research Workflow

## Objective
Gather market intelligence and content research to inform the book's structure, positioning, and content quality.

## Required Inputs
- `manuscript/book-brief.md` - Defines what to research

## Tools
- **WebSearch** (primary): Built-in web search for market data, competitive analysis, and factual research
- **WebFetch** (primary): Read specific web pages and extract content
- **Playwright** (fallback): For JavaScript-heavy pages WebFetch can't render

## Research Phases

### Phase 1: Market Research
What to search:
- "best [genre] books [current year]" - Top sellers and trends
- "[topic] book reviews" - What readers say about existing books
- "[comparable title] criticism" - Gaps in existing books
- "[genre] publishing trends" - Market direction

What to extract:
- Top 5-10 comparable titles with strengths/weaknesses
- Common reader complaints (opportunities for our book)
- Market size and growth indicators
- Positioning opportunities

### Phase 2: Content Research (Non-Fiction Focus)
What to search:
- "[topic] statistics data [current year]" - Fresh data
- "[topic] expert interviews" - Authority quotes
- "[topic] case studies" - Real-world examples
- "[topic] research papers" - Academic backing

What to extract:
- Key statistics with sources
- Expert quotes with attribution
- Case studies or examples
- Counterarguments (to address proactively)

### Phase 3: Audience Research
What to search:
- "who reads [genre] demographics" - Reader profile
- "[genre] reader expectations" - What they want
- "[genre] book clubs discussions" - What resonates

What to extract:
- Reader demographics
- Purchase motivations
- Reading habits
- Community discussions and sentiments

## Web Research Notes

### Best Practices
- Use specific, targeted queries over broad ones
- Use WebSearch to find sources, then WebFetch to read the best ones in depth
- For JavaScript-heavy sites (SPAs, dashboards), fall back to Playwright MCP

### Source Quality
Prioritize:
1. Publisher data (Publishers Weekly, BookScan references)
2. Major review sites (Goodreads, Kirkus, Library Journal)
3. Industry reports and analyses
4. Reader communities (Reddit, book clubs)
5. Author/expert blogs and interviews

### Storing Research
- Final output: `manuscript/research-notes.md`
- Intermediate files: `.tmp/research/` (disposable)
- Always include source URLs for verification

## Edge Cases

### Niche topic with limited existing books
- Focus on adjacent markets and topics
- Research the broader category, not just exact matches
- Note the gap as a market opportunity

### Web search returns limited results
- Try alternative query phrasing
- Use WebFetch on known authoritative sites directly (e.g., goodreads.com, publishersweekly.com)
- Fall back to Playwright for sites that block simple fetches
- The pipeline can continue without exhaustive research

### Contradictory information found
- Document both sides with sources
- Flag for the author to decide which perspective to adopt
- Do not pick sides on subjective matters
