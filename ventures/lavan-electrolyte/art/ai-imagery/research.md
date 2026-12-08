# AI imagery and video for Lavan (working name "maximus"): what works, what to use, what it costs

Date: 2026-12-07. Author: Art Director. Status: **DRAFT, desk research plus one local CPU test.** Feeds: the founder's decision on tools and spend, and step 4 (home-page rebuild) imagery.
Rate used throughout: **US$1 = ₹96** (latest dated figure found: Policybazaar, 20 Jul 2026, ₹96.47; BankBazaar 21 May 2026, ₹94.66; no December 2026 figure found). Foreign AI services billed to an Indian card usually add **18% GST (OIDAR)** and, on some cards, a 1 to 3.5% forex mark-up; totals below include the 18%.

**Founder decision (relayed by the CEO, 2026-12-07; not seen in the founder's own words):** for the **internal concept page** the founder wants the best possible look. AI-generated people, hands and prepared-drink colour are **allowed** in the concept. The pipeline below is optimised for visual quality on that basis.

## The answer in three lines
1. **Yes, for the concept.** Current reference-image models (Google's Nano Banana Pro and Nano Banana 2.1, FLUX.2, GPT Image) make photo-grade lifestyle scenes, people holding a product and a prepared drink in minutes. What none of them reliably does is keep **small pack text** exact (net quantity, "electrolyte mix", the 3 flavour names at small size). That is fixed by a cheap, mechanical step: re-project our exact label art onto the generated pack ("label lock"), shown working in the local test below.
2. **Pipeline:** our Blender render + flat pack art as references → **Nano Banana Pro** (scenes, people, hands, drink) → **label lock** from our art files → 4K output and grade → **Veo 3.1** image-to-video for 4 to 8 s loops from the approved stills (pack nearly still, so the label can be locked per frame if it drifts).
3. **Cost:** about **₹9k to ₹10k all-in** for a full concept set (about 40 finished stills and 6 finished loops, with roughly 4x exploration), on one Google pay-as-you-go API account with a hard budget cap. One founder OK covers it.

<details><summary>Challenge to the premise (read this)</summary>

- "AI can make really good images" is true for **scenes and people**. It is not yet true for **our exact pack**: models redraw the product, and small type, ring fill levels and colour blocks drift. Every serious product pipeline I found treats the label as a separate locked layer, not something the model draws.
- The images will be of a **pack that does not exist yet** (dimensions provisional, label content missing, name unclear). Polishing beautiful AI scenes of it is concept work. It sells the idea to the founder; it does not settle the pack. Re-doing the label layer is cheap if the art changes (the lock step reads the art files), so this risk is manageable.
- For **anything public**, ASCI's 2026 guidelines put "demonstrating a product that does not currently exist" and "realistic settings created entirely with AI" in the **label-required** tier, and fabricated testimonials in the **prohibited** tier regardless of label. A ₹2 to 5k printed mock-up plus a half-day phone shoot is still the only route to quality-bar W2/W11/W12/B11/B12/A2 and to an honest ad. AI makes the concept page beautiful; it does not replace the real photo for launch.
</details>

## 1. Tool comparison (desk research, December 2026)

Legend: **C** = claimed by vendor or press; **T** = tested by me; **-** = not researched this round (low priority for the decision). No tool below was tested on our pack except the open-weights test in section 4; all cloud tools need an account, a key and uploading our art, which needs founder OK.

### Images

| Tool | Keeps a supplied pack exact? | Cost per image (₹ at 96) | API from India | Commercial use, indemnity | Provenance marks | Source (accessed 2026-12-07) |
|---|---|---|---|---|---|---|
| **Google Nano Banana Pro** (`gemini-3-pro-image`) | Strongest text rendering of the Google line (C, third-party guides); up to 14 reference images per request (C). Small text still drifts in practice (C, community reports; untested by me). | ~₹12.9 at 1K/2K ($0.134); ~₹23 at 4K ($0.24) | Yes, Gemini API (paid tier only; no free API tier) | Google does not claim ownership of output (Gemini API terms). **IP indemnity** for generally available Gemini/Imagen/Veo models on Vertex (Google Cloud), not on the consumer app | SynthID invisible watermark (C, not confirmed in the terms page I read) | [Google Cloud model page](https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/gemini/3-pro-image); [magichour pricing summary](https://magichour.ai/blog/nano-banana-pro-pricing); [Gemini API terms](https://ai.google.dev/gemini-api/terms); [Google indemnified services](https://cloud.google.com/terms/generative-ai-indemnified-services) |
| **Google Nano Banana 2.1** (`gemini-nano-banana-2.1`, released 6 Oct 2026) | Better text and editing than Nano Banana 2; Google's own preference test puts it above Pro (C, Google's test) | ~₹4.8 at 2K ($0.0504); ~₹7 to ₹11 at 4K (sources differ: $0.0756 or $0.113) | Yes, Gemini API, paid only | As above | As above | [YourStory](https://yourstory.com/ai-story/nano-banana-21-google-ai-image-generation-cheaper); [Decrypt](https://decrypt.co/380257/google-launches-nano-banana-2-1?amp=1); [TechRepublic](https://www.techrepublic.com/article/news-google-nano-banana-2-1-image-editing-pricing/) |
| **Black Forest Labs FLUX.2 [pro]/[max]** (and FLUX.1 Kontext, previous generation) | Up to 8 reference images by API (C). Also offers masked fill (edit only outside the pack), which pixel-protects the pack | FLUX.2 pro edit from ~₹4.3 per megapixel ($0.045); max ~₹6.7 ($0.07); Kontext pro ₹3.8, max ₹7.7 | Yes (BFL API, also via fal/OpenRouter) | Commercial use allowed on the paid API tiers (C, third-party guide). No indemnity found | C2PA on API output (C, not confirmed) | [BFL pricing](https://docs.bfl.ai/quick_start/pricing); [BFL models overview](https://help.bfl.ai/articles/9364115800-flux-models-overview); [invideo guide, Aug 2026](https://invideo.io/blog/flux-ai-image-generator/) |
| **OpenAI GPT Image 1.5 / 2.5** | OpenAI says 1.5 "does a better job preserving brand logos" with `input_fidelity: high` (C). Independent img.ly benchmark: 2.9/5 logos, 3.4/5 typography, "not reliably production-ready without editing" | Token-billed; roughly ₹3 to ₹20 per image depending on quality (no official per-image figure found) | Yes | OpenAI assigns output rights to the user (standard terms); no product-specific indemnity checked | C2PA metadata (C; users report a `softwareAgent` field) | [OpenAI model page](https://developers.openai.com/api/docs/models/gpt-image-1.5); [OpenAI forum, GPT Images 2.5, 8 Sep 2026](https://community.openai.com/t/introducing-gpt-images-2-5-in-the-api-and-chatgpt/1395897); [img.ly benchmark](https://img.ly/ai-benchmarks/models/gpt-image-1-5.md) |
| **Adobe Firefly** (incl. custom models) | Firefly native models are trained on licensed content; partner models (Google, OpenAI) inside Firefly are **excluded** from Firefly's own indemnity, covered only on certain paid licences | Creative Cloud plan; not priced this round | Yes | Indemnity only on eligible enterprise plans and non-beta native features; custom models are "internal use only" | C2PA Content Credentials | [Adobe partner-model terms, eff. 8 May 2026](https://helpx.adobe.com/legal/product-descriptions/partner-model.html); [Adobe custom model terms 2026](https://www.adobe.com/cc-shared/assets/pdf/legal/terms/enterprise/pdfs/pslt-custommodelsterms-ww-2026v1.pdf) |
| **Photoroom** (and Pebblely, Flair, Claid type tools) | Cut-out of the real product photo is kept and only the background is generated, so the pack is pixel-exact by design; weaker at people holding the product | Max plan ₹779/month (₹334/month yearly) per a third-party capture of the India page, Oct 2026; API 1,000 free sandbox images | Yes | Not checked | Not checked | [usagepricing capture, 5 Oct 2026](https://www.usagepricing.com/blueprint/activity/photoroom-2026-10-05-local-currency-app-prices); [Photoroom API pricing](https://www.photoroom.com/api/pricing) |
| **Qwen-Image-Edit-2511** (open weights, Apache 2.0, 20B) | Multi-image reference, reduced drift (C). Text preservation unconfirmed | Free weights; needs a GPU with about 24 GB+ (not runnable on our 4-core, 15 GB CPU container) | n/a | Apache 2.0 | None | [Hugging Face model card](https://huggingface.co/Qwen/Qwen-Image-Edit-2511) |
| **IC-Light** (open weights relighting) | Relights a cut-out to match a background; V1 OpenRAIL-M, **V2 non-commercial** | Free; GPU advised | n/a | V1 only for commercial | None | [GitHub lllyasviel/IC-Light](https://github.com/lllyasviel/IC-Light); [ComfyUI wiki](https://comfyui-wiki.com/en/models/ic-light) |
| Midjourney, Ideogram, Recraft, Krea, Freepik, Higgsfield | - (not researched this round). Midjourney has no public API; Krea, Freepik and Higgsfield are front-ends that resell the models above (Nano Banana, FLUX, Kling, Veo). Buying direct is cheaper and keeps one set of terms | - | - | - | - | - |

### Video

| Tool | Keeps the pack? | Cost (₹ at 96) | API from India | Notes | Source |
|---|---|---|---|---|---|
| **Google Veo 3.1** (Standard, Fast, Lite) | Image-to-video from a first frame; up to 3 reference images on some tiers (sources disagree which) | Fast 1080p ~₹11.5/s ($0.12) → **8 s ≈ ₹92**; Standard ~₹38/s ($0.40) → 8 s ≈ ₹307; Lite 1080p ~₹7.7/s | Yes, Gemini API, paid only | Indemnified on Google Cloud (GA). SynthID | [Google developers blog](https://developers.googleblog.com/introducing-veo-3-1-and-new-creative-capabilities-in-the-gemini-api/); [benchlm pricing (read Google page 2026-09-11)](https://benchlm.ai/md/media-pricing/veo.md); [Veo 3.1 Lite](https://blog.google/innovation-and-ai/technology/ai/veo-3-1-lite/) |
| **Kling 3.0 / Omni** | "Elements" keep an object consistent (C); logo consistency claimed for the image model, not the video model | Pro ~₹10.8/s ($0.112) without audio, via fal → 5 s ≈ ₹54 | Via fal, Novita, Atlas (Kuaishou official API not checked) | Reference fields depend on the reseller | [fal guide](https://fal.ai/learn/tools/how-to-use-kling-3-0-pro); [Kling user guide](https://kling.ai/quickstart/klingai-video-3-omni-model-user-guide); [Krea API note](https://www.krea.ai/blog/kling-3-0-api-access-guide-pricing-code-examples-for-multi-shot-ai-video) |
| OpenAI Sora, Runway, Luma, Pika, Hailuo, Seedance | - (not researched this round; Veo is the best-documented option with indemnity and the same account as the image model) | - | - | - | - |

**Subscriptions instead of API (India page, checked 2026-12-07):** Google AI Plus ₹399/month (200 Flow credits), **Google AI Pro ₹1,950/month (1,000 Flow credits)**, AI Ultra from ₹6,500/month. These give interactive access to Nano Banana Pro and Veo in Gemini/Flow. I prefer the **API** for us: paid-tier API inputs are **not used to train Google's models** (Gemini API terms), which matters because we would upload unreleased pack art; it is scriptable from this container (so I can run the label lock and QA automatically); and it is billed per use with a cap. [Google India subscriptions](https://gemini.google/in/subscriptions/?hl=en-IN).

## 2. How good product pipelines handle text fidelity

Two routes, used together. Both treat the pack art as the source of truth and the model as the scene-maker.

| Route | Best for | How the label stays exact | Weakness |
|---|---|---|---|
| **A. Plate first (pack locked, AI paints around it)** | Still life, flat-lays, desk and kitchen scenes, the hero | Start from our Blender render (exact geometry, camera, light). Mask the pack; the model only fills everything else (FLUX fill, or Nano Banana with "keep the product unchanged" plus a paste-back). Pack pixels are pasted back from the render | Light and shadow from the new scene may not match the render; fixed by matching the render light to the brief (we control it in Blender) and a gentle harmonising pass outside the label |
| **B. Generate then lock (AI draws everything, label re-projected)** | People holding a stick or carton, hands tearing a stick, a glass being stirred, travel and commute scenes | Model generates the whole frame using our render and flat art as references. Then the exact flat art is warped onto each visible pack face (4-point perspective for the carton, mesh warp for a bent stick) and multiplied with the generated shading so the light stays | Needs per-image corner picking (2 to 5 minutes each); curved or partly occluded sticks are harder; if the model got the pack shape wrong, discard and regenerate |

Video: generate from an approved, label-locked still. Keep the pack nearly static and the motion elsewhere (hand, pour, light, steam is a no: it implies hot), 4 to 8 s, camera locked or slow push. If the label drifts, either regenerate, or track the pack and lock the label per frame (simple when the pack does not move).

## 3. Legal and honesty (India + Meta)

| Rule | What it says (as read) | What it means for us | Source |
|---|---|---|---|
| **ASCI, Guidelines for Responsible Labelling of Synthetically Generated Content in Advertising** (draft 8 May 2026; final reported 29 Sep 2026; effective date reported as 3 months after publication or 1 Jan 2027, sources differ) | Prohibited even with a label: fabricated endorsements or testimonials; exaggerated results; fake realistic locations; deepfakes; fake authority figures. **Label required:** synthetic influencers; synthetic performance visuals; realistic settings created entirely with AI; **"demonstrating a product that does not currently exist"**. No label: minor edits, purely decorative backgrounds, obvious fantasy. Labels such as "created using AI" / "enhanced using AI", platform labels accepted | Our pack does not exist yet, so any public AI image of it needs a visible label. AI people may appear as models in a scene with a label; never as customers or giving a quote | [ASCI draft PDF](https://www.ascionline.in/wp-content/uploads/2026/05/asci-ai-labelling-guidelines.pdf) (read in full); [exchange4media on the final, 29 Sep 2026](https://www.exchange4media.com/advertising-news/asci-issues-guidelines-on-responsible-labelling-of-ai-generated-ad-content-158710.html) (page blocked to me; summary from search); [medianews4u](https://www.medianews4u.com/asci-issues-guidelines-for-labelling-ai-generated-content-in-advertising/) |
| **IT (Intermediary Guidelines) Amendment Rules 2026** (notified 10 Feb 2026, in force 20 Feb 2026) | Defines "synthetically generated information"; platforms must label it prominently, keep provenance metadata, and collect user declarations | Platforms (Meta, YouTube) will ask us to declare AI content and will label it; keep C2PA/SynthID intact, never strip metadata | [Business Today, 10 Feb 2026](https://www.businesstoday.in/technology/story/govt-tightens-rules-on-ai-generated-content-mandates-labels-and-faster-takedowns-515505-2026-02-10); [Nishith Desai analysis](https://www.nishithdesai.com/research-and-articles/hotline/technology-law-analysis/deepfakes-disclosure-and-due-diligence-unpacking-indias-sgi-amendments-15532); [DSCI](https://www.dsci.in/resource/content/it-amendment-rules-2026) |
| **Meta** | Labels ads made with its own generative tools; from **1 Jun 2026** also detects third-party AI media (industry signals) and shows "AI info"; **photorealistic AI humans get a label next to "Sponsored"** | An AI person in a Lavan ad would be visibly labelled by Meta. Fine for honesty, weak for trust | [Meta help: AI images in ads](https://www.meta.com/en-gb/help/artificial-intelligence/355108217670024/); [Meta newsroom, Feb 2025](https://about.fb.com/news/2025/02/gen-ai-transparency-metas-ads-products/) |
| **CCPA Guidelines for Prevention of Misleading Advertisements 2022; Consumer Protection Act 2019** | An ad must not misrepresent the product | The pack, colour and drink shown must be what ships. A drink colour invented by a model is a misrepresentation until a real sample matches it | CLAUDE.md §7 (not re-read at source this round) |
| **FSSAI Labelling and Display Regulations 2020** | No label or pictorial device that is false or misleading about the food's character; flavours declared by class (natural, nature-identical, artificial) | Pack art and any fruit imagery must match the declared flavouring (a whole fresh mango beside "aam panna" implies fruit content if we only use flavouring). Not a ban on images; a check for the label owner | [FSSAI compendium](https://www.fssai.gov.in/upload/uploadfiles/files/Compendium_Labelling_Display_04_01_2022.pdf); [FSSAI FAQ](https://fssai.gov.in/upload/uploadfiles/files/FAQ_Labelling_Display_23_06_2022.pdf) |

### The gate (applies the moment anything leaves the founder and the CEO)
The concept page is **internal and private**. Nothing in it limits the concept. Before any image or video from it goes **public, into an ad, to a co-packer or anywhere outside the studio**:
1. **AI people** are models in a scene only: never presented as customers, never quoted, never shown giving a result, never an expert or doctor. Label as AI.
2. **Prepared drink colour and texture** must match a **real, dated sample** photographed in daylight; otherwise the glass is removed or shown out of focus with a note.
3. **AI-content label** visible on the image ("Image created using AI" or "Concept image created using AI"), provenance metadata kept, licence-log row `ai-composite`.
4. **The pack shown** is our real current art, label-locked, and either exists or is labelled as planned.
5. No sport, sweat, gym or performance cues; no before/after; no clinical settings (unchanged).
6. Quality-bar photo items W2, W11, W12, B11, B12 and A2 stay **FAIL** until real photos of the real product exist. AI composites do not pass them.

## 4. Local test (open weights, CPU only)

**What was runnable here:** a 4-core CPU, 15 GB RAM, no GPU. The strong open models (Qwen-Image-Edit 20B, FLUX.2) do not fit. I ran the small, old **Stable Diffusion 1.5 inpainting** (CreativeML OpenRAIL-M, from the `stable-diffusion-v1-5` organisation on Hugging Face, licence checked 2026-12-07) on CPU, about 3 minutes per 640 px image. Nothing was uploaded anywhere; no account was used. The point was to test the **method** (does the pack survive, does label lock work), not to judge cloud-model quality. Files, settings and a log line per image: `tests/` and `tests/LOG.csv`. Scripts: `tests/sd_test.py`, `tests/label_lock.py`.

| Test | What I did | Label at 100% | Look |
|---|---|---|---|
| **B** Let the model redraw the whole frame (strength 0.45) | Model repaints everything, pack included | **FAIL.** "maximus" became "inaramgs"; flavour names became gibberish; veg mark and ring fill levels lost | Pack shape kept, all branding destroyed |
| **A** Mask the pack, model paints only the surroundings | Window, plants, wooden sill | **FAIL inside the mask too** (mean pixel change 6.5/255, small text softened) because the image passes through the model's encoder | Plausible scene, low resolution |
| **A + paste-back** (route A) | Original render pixels pasted back over the pack | **PASS: identical pixels** (max difference 0) | Seams: light and shadow do not match the pack, the render's floor shows at the base, background soft from upscaling |
| **B + label lock** (route B) | Exact flat art warped onto the carton face, shading from the AI image | **PASS: every word, ring fill and the veg mark exact** | Paper too bright, slight blotches in the yellow; needs a 10-minute grade pass |

**What this proves:** (1) any model that is allowed to draw the pack will damage small text, so the label must be locked from our art files, and (2) both locking routes work mechanically, scripted, at ₹0. **What it does not prove:** cloud-model scene quality, people, hands or drink. Those need the founder's OK to run (section 6). These test images are not concept images and must not be shown as such.

## 5. Recommended pipeline, step by step

Inputs I already have: exact flat pack art (`art/renders/textures/`), nine Blender renders with known camera and light (`art/renders/`), the round-6 palette and fonts.

1. **Shot list (me, ₹0).** 12 to 15 concept shots across: hero (hand holding the carton at a desk by a window), tear (hands tearing a nimbu stick over a steel tumbler), pour (powder into water, glass in focus), commute (stick in a tote outside a Bengaluru metro platform, no logos), kitchen counter (three flavours with prepared glasses), travel (carry-on, hotel desk), flat-lay range, macro. People: Indian adults 25 to 40, everyday clothes, no sportswear, no sweat. Each with lens, angle, light, crops (4:5, 3:2, 1:1), per my T2 rules.
2. **References (me, ₹0).** For each shot: the closest Blender render as geometry and light reference, the flat front art, one text brief. For hand shots, render the pack at the needed angle in Blender first so the model sees the true shape.
3. **Generate (Nano Banana Pro, 2K).** 4 to 8 variants per shot; I pick. Nano Banana 2.1 for cheap exploration, Pro for finals. Budget about 4 exploration images per final.
4. **Label lock (me, ₹0, scripted).** Route A (paste back from render, using a pack-only alpha mask rendered from Blender with a transparent film, so no render floor or box edge comes along) for still life; route B (`label_lock.py`, 4-point warp with shading kept) for hands and angles. Then a 100% check against the art file: every word, ring fill level, colour block and the veg mark.
5. **Finish.** 4K output or a 2x upscale, one grade across the set (match the Blender set: slightly warm, PBR Neutral look), crops. Export WebP/AVIF at 200 KB or less for the hero.
6. **Video (Veo 3.1).** From 4 to 6 approved stills: Fast for drafts (~₹92 per 8 s), Standard for 2 to 3 finals (~₹307 per 8 s). Muted, at most 10 s, poster frame, pause control. Check the label frame by frame; lock or regenerate.
7. **Log and label.** Every file into `image-licence-log.csv` as `ai-composite` with model, date, prompt file, references used and what was locked; keep provenance metadata; caption "Concept image, created using AI" on the internal page.
8. **Swap plan.** When a printed mock-up and real sample exist: shoot the real pack on a phone, and either replace the AI stills or re-run the same shots with the real photo as the reference (same pipeline, now honest for public use with the label).

Time: about 2 working days for 15 stills and 4 loops once the key exists.

### Budget for one concept round (₹ at 96, incl. 18% GST)

| Item | Qty | Unit | Subtotal |
|---|---|---|---|
| Nano Banana 2.1 exploration (2K) | 150 | ₹4.8 | ₹720 |
| Nano Banana Pro finals and retries (4K) | 60 | ₹23 | ₹1,380 |
| Veo 3.1 Fast drafts, 8 s | 30 | ₹92 | ₹2,760 |
| Veo 3.1 Standard finals, 8 s | 8 | ₹307 | ₹2,456 |
| Subtotal | | | ₹7,316 |
| GST 18% | | | ₹1,317 |
| **Total** | | | **≈ ₹8,600; cap at ₹10,000** |

Token-based billing means actual cost per image varies; the hard budget cap on the account is the control.

## 6. What needs the founder's OK (one approval)

| # | What | Why | Cost |
|---|---|---|---|
| 1 | **Create a Google Cloud billing account and a Gemini API key** (Google AI Studio, paid tier), on the founder's card, with a **budget alert and hard cap of ₹10,000** for December | Access to Nano Banana Pro, Nano Banana 2.1 and Veo 3.1; paid tier keeps our uploads out of training | ≈ ₹8,600 expected, ₹10,000 cap |
| 2 | **Upload our unreleased pack art and renders to Google** through that API | The model needs the pack as a reference | ₹0 |
| 3 | **Give me the key through the session's secure credential form** (host `generativelanguage.googleapis.com`), never in chat | So I can run generation, label lock and QA from here | ₹0 |
| 4 (optional, only if Veo fails on the pack) | fal.ai prepaid credit for Kling 3.0 and FLUX.2 fill | Second opinion on video and masked fill | ₹1,920 ($20) + GST ≈ ₹2,270 |
| Not recommended | Google AI Pro subscription (₹1,950/month) | Interactive only, not scriptable from here, consumer terms | - |

## 7. Proposed quality-bar change (`playbooks/quality-bar.md`, row "AI-assisted imagery")

**Current:** "Allowed only for backgrounds, textures and mood. Never for the product, never for a result, never for people presented as customers. Label it where a viewer could take it as real."

**Proposed:**
> **AI-assisted imagery.** (a) **Internal concept work** (seen only by the founder and the studio): any AI imagery is allowed, including our pack in AI scenes, AI people and hands, and AI drink colour; every file is captioned "Concept image, created using AI" and logged. (b) **Public pages and ads:** AI may make the scene, props, background and people as models **only if** the pack shown is our current art, label-locked from the art file and checked at 100%; no AI person is presented as a customer, reviewer or expert, or shown giving a quote or a result; prepared-drink colour and texture match a real, dated sample; the image carries a visible AI label wherever ASCI's label-required tier applies (always while the product does not yet exist) and keeps its provenance metadata; never for results, before/after, health or performance. (c) AI imagery never passes the real-photo items (W2, W11, W12, B11, B12, A2).

**Why:** (1) the old rule blocked the best concept tool for no legal reason inside the studio; (2) ASCI 2026 explicitly allows AI product depiction with a label and draws the line where we already draw it (testimonials, results, fake people as proof); (3) label lock removes the one technical reason for the old rule (the model inventing our pack); (4) keeping (c) protects the "show the real thing" principle for launch.

Also proposed: update `decisions/2026-11-25-no-third-party-images.md` with a pointer that AI-generated scenes of our own pack are a separate, permitted category (they are not images from other websites). Needs the founder's OK and a CEO decision record.

## 8. Unverified items
- No cloud model was tested on our pack. Text-fidelity statements for Nano Banana, FLUX.2, GPT Image and Kling are vendor or third-party claims.
- Prices are from third-party pages for several tools (Google's own pricing page was not fetched); token billing varies per image.
- ASCI final (29 Sep 2026) text not read directly; the draft was. Effective date unclear.
- Meta help page text not readable to my fetcher; summary from search snippets of that page and Meta's Feb 2025 post.
- Whether SynthID / C2PA is embedded in Gemini API image output: not confirmed in a primary source this round.
- Exchange rate is from July 2026.
