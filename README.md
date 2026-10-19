# Agency Tool Stack

The 89 tools that [Cube Creative Design](https://cubecreative.design/) runs on one Mac to do SEO, content, research and reporting for pest control companies and private schools. Most of it is driven through [Claude Code](https://github.com/anthropics/claude-code).

**Browse and filter the list:** https://cubecreativedesign.github.io/agency-tool-stack/  
**Download:** [tools.csv](tools.csv)

Last updated 2026-10-19. Each row links to the GitHub repo, or to the vendor site when there's no public repo.

## Contents

- [AI & LLM](#ai--llm) (3)
- [Claude add-ons](#claude-add-ons) (17)
- [Search & scraping](#search--scraping) (9)
- [SEO & web audits](#seo--web-audits) (3)
- [Data & docs](#data--docs) (17)
- [Media](#media) (9)
- [Dev & CLI](#dev--cli) (19)
- [Build toolchain](#build-toolchain) (12)

## AI & LLM

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **claude-code** | Anthropic's agentic coding tool for the terminal. Runs everything else on this list. | [anthropics/claude-code](https://github.com/anthropics/claude-code) | CLI |
| **notebooklm-mcp-cli** | Unofficial CLI and MCP server for Google NotebookLM notebooks, sources and audio overviews. | [jacob-bd/gemini-notebook-mcp-cli](https://github.com/jacob-bd/gemini-notebook-mcp-cli) | CLI |
| **ollama** | Runs open-weight LLMs locally. We use it for bulk, low-stakes text jobs. | [ollama/ollama](https://github.com/ollama/ollama) | CLI |

## Claude add-ons

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **chrome-devtools-mcp** | Google's MCP server for Chrome DevTools: debug, trace and automate Chrome. | [ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp) | Claude plugin |
| **chrome-mcp-server** | Local MCP server for the Ruminer Chrome extension, which archives AI chats to Markdown. | [casterkay/ruminer-browser-agent](https://github.com/casterkay/ruminer-browser-agent) | MCP server |
| **claude-md-management** | Plugin that audits CLAUDE.md files and saves session learnings into project memory. | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Claude plugin |
| **dataforseo-mcp** | DataForSEO's MCP server for SERP, keyword and backlink data. | [dataforseo/mcp-server-typescript](https://github.com/dataforseo/mcp-server-typescript) | MCP server |
| **exa-mcp** | Exa's MCP server for neural web search and page fetch. | [exa-labs/exa-mcp-server](https://github.com/exa-labs/exa-mcp-server) | MCP server |
| **firecrawl-mcp** | Firecrawl's MCP server. Points at the cloud API or a self-hosted instance. | [firecrawl/firecrawl-mcp-server](https://github.com/firecrawl/firecrawl-mcp-server) | MCP server |
| **frontend-design** | Plugin skill for distinctive, production-grade front-end UI that avoids generic AI looks. | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | Claude plugin |
| **marketing** | Anthropic's marketing plugin: content drafts, campaign plans, brand voice, competitor analysis and reporting. | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Claude plugin |
| **mcp-gsc** | MCP server for Google Search Console: queries, pages, indexing and sitemaps. | [AminForou/mcp-gsc](https://github.com/AminForou/mcp-gsc) | MCP server |
| **mcp-searxng** | MCP server that searches through a SearXNG instance. | [ihor-sokoliuk/mcp-searxng](https://github.com/ihor-sokoliuk/mcp-searxng) | MCP server |
| **qmd** | Local hybrid (keyword + vector) search over Markdown notes. CLI, MCP server and Claude plugin. | [tobi/qmd](https://github.com/tobi/qmd) | CLI + MCP + plugin |
| **runpod** | RunPod's Claude plugin and MCP server for managing GPU pods. | [runpod/runpod-plugins-official](https://github.com/runpod/runpod-plugins-official) | Claude plugin |
| **sales** | Anthropic's sales plugin: call prep, follow-ups, account research, pipeline review and forecasts. | [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | Claude plugin |
| **screaming-frog-mcp** | Screaming Frog SEO Spider's built-in MCP server: crawl and export from Claude. | no public repo, [website](https://www.screamingfrog.co.uk/seo-spider/) | MCP server |
| **superpowers** | Claude Code plugin with skills for planning, TDD, debugging and code review. | [obra/superpowers](https://github.com/obra/superpowers) | Claude plugin |
| **superpowers-chrome** | Claude Code plugin that drives Chrome over the DevTools Protocol, as a skill or a light MCP server. | [obra/superpowers-chrome](https://github.com/obra/superpowers-chrome) | Claude plugin |
| **tavily-mcp** | Tavily's MCP server for search, extract, crawl and research. | [tavily-ai/tavily-mcp](https://github.com/tavily-ai/tavily-mcp) | MCP server |

## Search & scraping

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **beautifulsoup4** | Forgiving HTML parser for pulling data out of web pages. | no public repo, [website](https://www.crummy.com/software/BeautifulSoup/) | Python library |
| **curl_cffi** | Python HTTP client that mimics real browser TLS fingerprints to get past bot checks. | [lexiforest/curl_cffi](https://github.com/lexiforest/curl_cffi) | Python library |
| **ddgs** | DuckDuckGo and multi-engine search from Python, the CLI, or as an MCP server. | [deedy5/ddgs](https://github.com/deedy5/ddgs) | Python library |
| **firecrawl** | Open-source web scraping engine. We self-host it so scrapes cost nothing. | [firecrawl/firecrawl](https://github.com/firecrawl/firecrawl) | Self-hosted server |
| **firecrawl-cli** | Firecrawl CLI: scrape, crawl, map and search websites as clean Markdown. | [firecrawl/cli](https://github.com/firecrawl/cli) | CLI |
| **html2text** | Converts HTML to clean Markdown text. | [Alir3z4/html2text](https://github.com/Alir3z4/html2text) | Python library |
| **playwright** | Headless browser automation for Chromium, Firefox and WebKit. | [microsoft/playwright-python](https://github.com/microsoft/playwright-python) | Python library |
| **searxng** | Self-hosted metasearch engine that queries many search engines at once. | [searxng/searxng](https://github.com/searxng/searxng) | Self-hosted server |
| **trafilatura** | Extracts the main article text and metadata from a web page. | [adbar/trafilatura](https://github.com/adbar/trafilatura) | Python library |

## SEO & web audits

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **lighthouse** | Google's audit tool for performance, Core Web Vitals, accessibility and SEO. | [GoogleChrome/lighthouse](https://github.com/GoogleChrome/lighthouse) | CLI |
| **pa11y** | Command-line accessibility tester for web pages. | [pa11y/pa11y](https://github.com/pa11y/pa11y) | CLI |
| **textstat** | Readability scores (Flesch, Gunning Fog, SMOG) for blog copy. | [textstat/textstat](https://github.com/textstat/textstat) | Python library |

## Data & docs

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **brotli** | Brotli compression for Python HTTP clients. | [google/brotli](https://github.com/google/brotli) | Python library |
| **datasketch** | MinHash and LSH for fast near-duplicate detection across many pages. | [ekzhu/datasketch](https://github.com/ekzhu/datasketch) | Python library |
| **gcloud-cli** | Google Cloud SDK: gcloud and bq for BigQuery and other Google Cloud services. | no public repo, [website](https://cloud.google.com/sdk) | CLI |
| **google-api-python-client** | Official Python client for Google APIs, including Sheets and Drive. | [googleapis/google-api-python-client](https://github.com/googleapis/google-api-python-client) | Python library |
| **google-auth-oauthlib** | OAuth login helper for Google API scripts. | [googleapis/google-auth-library-python-oauthlib](https://github.com/googleapis/google-auth-library-python-oauthlib) | Python library |
| **google-cloud-bigquery** | Python client to query and load data in BigQuery, where our Search Console exports live. | [googleapis/python-bigquery](https://github.com/googleapis/python-bigquery) | Python library |
| **googleworkspace-cli** | Google's CLI for Drive, Docs, Sheets, Gmail and Calendar. | [googleworkspace/cli](https://github.com/googleworkspace/cli) | CLI |
| **jsonschema** | Validates JSON data against a JSON Schema. | [python-jsonschema/jsonschema](https://github.com/python-jsonschema/jsonschema) | Python library |
| **kaleido** | Exports Plotly charts to PNG, SVG or PDF without a browser. | [plotly/kaleido](https://github.com/plotly/kaleido) | Python library |
| **Markdown** | Converts Markdown to HTML in Python. | [Python-Markdown/markdown](https://github.com/Python-Markdown/markdown) | Python library |
| **orjson** | Fast JSON library for Python. | [ijl/orjson](https://github.com/ijl/orjson) | Python library |
| **pandoc** | Converts documents between Markdown, HTML, DOCX, PDF and dozens of other formats. | [jgm/pandoc](https://github.com/jgm/pandoc) | CLI |
| **plotly** | Interactive charts in Python, exported to HTML or images. | [plotly/plotly.py](https://github.com/plotly/plotly.py) | Python library |
| **poppler** | PDF tools: pdftotext, pdftoppm, pdfinfo and more. | no public repo, [website](https://poppler.freedesktop.org/) | CLI |
| **pyairtable** | Python client for the Airtable API. | [gtalarico/pyairtable](https://github.com/gtalarico/pyairtable) | Python library |
| **pypdf** | Pure-Python library to read, split, merge and watermark PDFs. | [py-pdf/pypdf](https://github.com/py-pdf/pypdf) | Python library |
| **PyYAML** | YAML parser for Python. | [yaml/pyyaml](https://github.com/yaml/pyyaml) | Python library |

## Media

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **exiftool** | Reads and writes image metadata (EXIF, IPTC, XMP). | [exiftool/exiftool](https://github.com/exiftool/exiftool) | CLI |
| **ffmpeg** | Converts, cuts and filters almost any audio or video file. | [FFmpeg/FFmpeg](https://github.com/FFmpeg/FFmpeg) | CLI |
| **fonttools** | Python font toolkit. We use it to measure text width for title pixel limits. | [fonttools/fonttools](https://github.com/fonttools/fonttools) | Python library |
| **imagemagick** | Batch-converts, resizes and crops images from the command line. | [ImageMagick/ImageMagick](https://github.com/ImageMagick/ImageMagick) | CLI |
| **jpeg-xl** | JPEG XL and jpegli encoders for smaller images at the same quality. | [libjxl/libjxl](https://github.com/libjxl/libjxl) | CLI |
| **opencv-python-headless** | OpenCV computer vision for Python, without the GUI parts. | [opencv/opencv-python](https://github.com/opencv/opencv-python) | Python library |
| **pillow** | Python imaging library: open, resize, convert and draw on images. | [python-pillow/Pillow](https://github.com/python-pillow/Pillow) | Python library |
| **resvg** | Renders SVG files to PNG with high accuracy. | [linebender/resvg](https://github.com/linebender/resvg) | CLI |
| **yt-dlp** | Downloads video, audio and subtitles from YouTube and many other sites. | [yt-dlp/yt-dlp](https://github.com/yt-dlp/yt-dlp) | CLI |

## Dev & CLI

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **ast-grep** | Searches and rewrites code by syntax-tree pattern instead of plain text. | [ast-grep/ast-grep](https://github.com/ast-grep/ast-grep) | CLI |
| **colima** | Free, lightweight container runtime for macOS that runs Docker without Docker Desktop. | [abiosoft/colima](https://github.com/abiosoft/colima) | CLI |
| **composer** | PHP dependency manager. We use it for Joomla extensions and PHP libraries. | [composer/composer](https://github.com/composer/composer) | CLI |
| **coreutils** | GNU versions of core shell utilities on macOS, such as gdate, gls and gsort. | [coreutils/coreutils](https://github.com/coreutils/coreutils) | CLI |
| **docker** | Docker command-line client for building and running containers. | [docker/cli](https://github.com/docker/cli) | CLI |
| **docker-buildx** | Docker CLI plugin for multi-platform builds with BuildKit. | [docker/buildx](https://github.com/docker/buildx) | CLI |
| **docker-compose** | Runs multi-container apps from one YAML file. | [docker/compose](https://github.com/docker/compose) | CLI |
| **gh** | GitHub's official CLI for repos, PRs, issues and the API. | [cli/cli](https://github.com/cli/cli) | CLI |
| **gitleaks** | Scans repos and folders for hardcoded secrets before you push. | [gitleaks/gitleaks](https://github.com/gitleaks/gitleaks) | CLI |
| **node** | Node.js JavaScript runtime, used for browser automation and MCP servers. | [nodejs/node](https://github.com/nodejs/node) | CLI |
| **nvm** | Node Version Manager. Installs and switches Node.js versions. | [nvm-sh/nvm](https://github.com/nvm-sh/nvm) | CLI |
| **p7zip** | 7-Zip archiver for the command line. | [p7zip-project/p7zip](https://github.com/p7zip-project/p7zip) | CLI |
| **runpodctl** | CLI to create, manage and tear down RunPod GPU pods. | [runpod/runpodctl](https://github.com/runpod/runpodctl) | CLI |
| **shellcheck** | Lints shell scripts and flags common bash bugs. | [koalaman/shellcheck](https://github.com/koalaman/shellcheck) | CLI |
| **tailscale** | Private WireGuard network that links our Macs and servers. | [tailscale/tailscale](https://github.com/tailscale/tailscale) | CLI |
| **tmux** | Terminal multiplexer. Long jobs keep running after you disconnect. | [tmux/tmux](https://github.com/tmux/tmux) | CLI |
| **typescript** | Typed JavaScript. tsc type-checks and compiles our Node scripts. | [microsoft/TypeScript](https://github.com/microsoft/TypeScript) | CLI |
| **uv** | Very fast Python package and tool manager. uvx runs tools without installing them. | [astral-sh/uv](https://github.com/astral-sh/uv) | CLI |
| **yq** | jq-style processor for YAML, JSON, XML and TOML. | [mikefarah/yq](https://github.com/mikefarah/yq) | CLI |

## Build toolchain

| Tool | What it does | Repo | Type |
|---|---|---|---|
| **asciidoc** | Converts AsciiDoc text files to HTML, DocBook and man pages. | [asciidoc-py/asciidoc-py](https://github.com/asciidoc-py/asciidoc-py) | CLI |
| **cabal-install** | Builds and installs Haskell packages from Hackage. | [haskell/cabal](https://github.com/haskell/cabal) | CLI |
| **cmake** | Cross-platform build system generator for C and C++ projects. | [Kitware/CMake](https://github.com/Kitware/CMake) | CLI |
| **ghc** | The Glasgow Haskell Compiler. Needed to build pandoc and other Haskell tools from source. | [ghc/ghc](https://github.com/ghc/ghc) | CLI |
| **go** | The Go programming language and toolchain. | [golang/go](https://github.com/golang/go) | CLI |
| **libgit2** | C library for Git, used by tools that read repos without the git binary. | [libgit2/libgit2](https://github.com/libgit2/libgit2) | CLI |
| **llvm** | Compiler infrastructure: clang, lld and related tools. | [llvm/llvm-project](https://github.com/llvm/llvm-project) | CLI |
| **meson** | Fast build system used by many open-source C projects. | [mesonbuild/meson](https://github.com/mesonbuild/meson) | CLI |
| **nasm** | x86 assembler, needed to build fast media codecs from source. | [netwide-assembler/nasm](https://github.com/netwide-assembler/nasm) | CLI |
| **pkgconf** | Reports compiler and linker flags for installed libraries. | [pkgconf/pkgconf](https://github.com/pkgconf/pkgconf) | CLI |
| **sphinx-doc** | Builds documentation sites from reStructuredText and Markdown. | [sphinx-doc/sphinx](https://github.com/sphinx-doc/sphinx) | CLI |
| **texinfo** | GNU documentation format and tools, needed by some source builds. | no public repo, [website](https://www.gnu.org/software/texinfo/) | CLI |

## What's left out

- Package plumbing that came along with something else (npm, pip, wheel, corepack, type stubs, X.Org macros).
- Our own in-house skills, scripts and private repos.
- Desktop apps and hosted SaaS connectors. This list covers command-line tools, Python libraries and Claude add-ons.

## Rebuild it on your own machine

```bash
python3 collect.py   # reads brew, uv, npm -g, pip and Claude plugins -> inventory.json
# curate inventory.json into tools.json (drop private items, write descriptions)
python3 build.py     # tools.json -> tools.csv, README.md, index.html
```

`collect.py` never reads MCP server configs, because those often hold API keys.

## License

MIT. Each listed tool has its own license. Check its repo.
