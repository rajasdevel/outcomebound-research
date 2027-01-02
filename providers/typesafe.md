---
last_checked: 2026-10-04
volatility: VOLATILE (a provider's catalogue, prices, limits and feature support change often)
kind: first-party lab API
sources:
  - https://docs.typesafe.ai/models (read 2027-01-02)
  - https://openrouter.ai/api/v1/models/typesafe/jev-1.16/endpoints (read 2027-01-02)
  - https://docs.typesafe.ai/models (read 2026-12-20)
  - https://docs.typesafe.ai/models
  - https://docs.typesafe.ai/api
  - https://docs.typesafe.ai/sdk/python/usage
  - https://docs.typesafe.ai/sdk/javascript/api/interfaces/RequestOptions
  - https://docs.typesafe.ai/sdk/javascript/api/interfaces/RetryPolicy
  - https://docs.typesafe.ai/sdk/python/api/retries
  - https://docs.typesafe.ai/legal
  - https://typesafe.ai/legal/mca
  - https://status.typesafe.ai
  - https://typesafe.ai/blog/introducing-system-one-models-and-jev
  - https://openrouter.ai/typesafe/jev-1.13
  - https://community.vercel.com/t/typesafe-ai-jev-requests-shed-with-429-and-providerattemptcount-0-per-team-throttling/49779
  - https://typesafe.ai/blog/jev-1-14
  - https://docs.typesafe.ai/images.md
  - https://docs.typesafe.ai/models (read 2026-12-22)
  - https://docs.typesafe.ai/changelog (read 2026-12-22)
  - https://typesafe.ai/blog/jev-1-16 (read 2026-12-22)
  - https://docs.typesafe.ai/api/regional-endpoints (read 2026-12-22)
  - https://www.netlify.com/changelog/typesafe-jev-1-16-0-ai-gateway/ (read 2026-12-22)
  - https://openrouter.ai/api/v1/models/typesafe/jev-1.16/endpoints (read 2026-12-22)
  - https://docs.typesafe.ai/concepts/system-one (read 2026-12-22)
---

# TypeSafe API

first-party lab API

TypeSafe AI's own API serves its System One decision model, Jev. A request sends a text state and
typed questions and gets back typed answers with probabilities; there is no chat or completion
endpoint. The maker folder is [../models/typesafe/README.md](../models/typesafe/README.md), and the
category is described in [../practices/decision-models.md](../practices/decision-models.md). [models, api]

## Models offered

| Model | File |
| --- | --- |
| Jev 1.16 (`jev-1.16.0`, alias `jev-preview`) [as-of 2026-12-22] | [../models/typesafe/jev-1.16.0.md](../models/typesafe/jev-1.16.0.md) |
| Jev 1.14 (`jev-1.14.0`, alias `jev-latest`, the SDK default) [as-of 2026-12-22] | [../models/typesafe/jev-1.14.0.md](../models/typesafe/jev-1.14.0.md) |
| Jev 1.13 (`jev-1.13.0`; no alias) | Removed from this library; [archived copy](https://github.com/rajasdevel/outcomebound-research/blob/fbfabe28269ab27de294ebebc4ce5ba6fcf588e8/models/typesafe/jev-1.13.0.md) |

[models-dec22]. **Price [as-of 2027-01-02].** $0.042 per million input tokens and free output,
for `jev-1.16.0` too: its half-price offer of $0.021 ended on 2026-12-31 UTC [models-jan2]. **Support [as-of 2026-12-22].** 1.16 is
guaranteed through at least 2028-12-16, with 12 months' notice before retirement [models-dec22]. The
launch post expects deprecation notices for 1.13 and 1.14 within a month of 2026-12-16; the changelog
says this release deprecates neither [jev116, changelog].

## API surface

- **Protocol.** TypeSafe's own: `POST https://api.typesafe.ai/v1/systemone` with `state`, `model` and
  a map of `questions` (types `choice`, `score`, `noul`); `GET /v1/models` lists the aliases. TypeSafe
  documents no OpenAI- or Anthropic-compatible endpoint. [api, models]
- **Auth.** `Authorization: Bearer <key>`; the SDKs read `TYPESAFE_API_KEY`. [api]
- **SDKs.** Python `typesafe-sdk` and JavaScript `@typesafe-ai/sdk`. The Python SDK takes a base URL,
  so the same SDK can call a gateway. [gateways]
- **Errors.** 401, 422 (validation), 429 (rate limit) and 529 (overloaded); TypeSafe advises
  exponential backoff on 429 and 529. [api]
- **Gateways.** TypeSafe documents OpenRouter (model `~typesafe/jev-latest`), Vercel AI Gateway (a
  TypeSafe-compatible API) and Pydantic AI Gateway. OpenRouter serves Jev through its own
  decisions endpoint, not chat completions. [gateways, openrouter] **[as-of 2026-10-27]** Netlify's
  AI Gateway also serves `jev-1.14.0`, with usage billed to Netlify credits. [netlify]
  [as-of 2026-12-22] Netlify also serves `jev-1.16.0`, and OpenRouter serves it as `typesafe/jev-1.16`
  with a context of 262,144. [netlify116, openrouter116] [as-of 2027-01-02] OpenRouter's price is US$0.042
  per million input tokens, with no discount. [openrouter-jan2]

## Feature parity

First-party, so the full feature set. Against a generative API, much does not exist:

- **Reasoning and effort.** None.
- **Tools.** None; function choice is done by asking a Choice over the function names. [api]
- **Structured output.** Every answer is typed by design.
- **Caching.** None documented, and no cached price.
- **Batch.** No batch-job API. Many questions over one state in one request is the documented
  batching. [api]
- **Long context.** 64k tokens per request for the state plus every question, and 32k for the state
  plus the longest question; OpenRouter lists 32K for `jev-1.13`. [models, openrouter] [as-of 2026-12-22]
  For `typesafe/jev-1.16` OpenRouter lists 262,144. TypeSafe's default limits are unchanged, and it says
  1.16 handles long context better but still slows down. [openrouter116, models-dec22] **[as-of 2026-10-27]** The
  header `TypeSafe-Danger-Zone-Long-Context: true` raises both limits to 262k tokens at the same price;
  TypeSafe says it is slower and less accurate. [models-oct27]
- **Vision, audio.** **[as-of 2026-10-27]** Images (PNG or JPEG) are accepted by 1.13 and 1.14 as a
  preview behind the header `TypeSafe-Danger-Zone-Images: true`, and 1.14 adds a preview Box question;
  TypeSafe calls neither ready for production. The System One concept page said text only on
  2026-10-28. No audio. [images, jev114, system-one-oct28] [as-of 2026-12-22] 1.16 takes images and
  Box questions too, behind the same header on each request and still not called ready for production
  (<https://docs.typesafe.ai/images.md>, read 2026-12-22); the concept page now says Jev understands
  images. [models-dec22, system-one-dec22]
- **Streaming.** Not found in the pages read.

## Pricing

Per input token only; output tokens are reported but free. No pricing page exists (the docs' Models
page holds the price), no free tier is documented, and no per-question fee or minimum was found. The
customer agreement describes prepaid credits that expire after 12 months or at the end of the term,
whichever comes first, and promotional credits at TypeSafe's discretion. The price is on the card. [models, mca]

## Limits and data

- **Rate limits.** 100K tokens a second and 80 requests a second on 2026-10-04, "adjusting
  dynamically" and changeable without notice; higher limits on custom plans. Wayback captures show other
  figures on 2026-09-26 and 2026-10-02 (see the maker README). [models] **[as-of 2026-10-27]** The page
  no longer gives numbers: limits are set for each organization and shown in the developer console,
  and a request over either limit gets a 429. [models-oct27]
- **Through gateways.** From 2026-09-26, some Vercel AI Gateway teams got 429 errors with no provider
  attempt; Vercel staff said access to Jev may be limited for some accounts to protect service
  reliability. [vercel-429] (A)
- **Availability.** Short incidents on 2026-09-21, 09-23 and 09-28 on the status page. [status]
- **Training and retention.** No training on customer requests is documented; zero data retention is
  offered to enterprise customers. No default retention period is stated, and the customer agreement
  lets TypeSafe derive telemetry from customer data in perpetuity. [legal, mca] **[as-of 2026-10-27]**
  The agreement still carries the date 2026-09-23 and these terms. [mca-oct27]
- **Regions.** The announcement says the service is based on the US West Coast; no region choice is
  documented. [announcement] [as-of 2026-12-22] There is now a choice: `api.us.typesafe.ai` processes
  in the US only, at 1.1 times the rate, and `api.typesafe.ai` routes by location and load. The launch
  post says the default host will also process in the EU and APAC from mid-January 2027, not before
  2027-01-16, to be confirmed. [regions, jev116]

## Notes for agents and harnesses

- A Jev answer is a probability, not a verdict. TypeSafe advises setting thresholds from the user's
  own data and pinning a versioned id once they are tuned, because the aliases move when a release
  ships; on 2026-10-27 both aliases had moved to `jev-1.14.0`. [models, models-oct27] [as-of 2026-12-22]
  `jev-preview` has since moved to `jev-1.16.0`; `jev-latest` has not. [models-dec22]
- The JavaScript SDK's timeout is per attempt, with 2 retries by default and no total budget, so the
  worst case is several timeouts plus backoff; the SDK accepts an `AbortSignal`, and only the
  application's own deadline bounds the total wait. The Python SDK's 30 s timeout is a total budget
  for the call. [js-retry, py-retry]
- Jev is not a coding-agent model and cannot sit behind a harness's chat endpoint.

## Sources

- [models-jan2] <https://docs.typesafe.ai/models>, read 2027-01-02.
- [openrouter-jan2] <https://openrouter.ai/api/v1/models/typesafe/jev-1.16/endpoints>, read 2027-01-02.
- [models-dec22] <https://docs.typesafe.ai/models>, read 2026-12-22.
- [changelog] <https://docs.typesafe.ai/changelog>, read 2026-12-22.
- [jev116] <https://typesafe.ai/blog/jev-1-16>, read 2026-12-22.
- [regions] <https://docs.typesafe.ai/api/regional-endpoints>, read 2026-12-22.
- [netlify116] <https://www.netlify.com/changelog/typesafe-jev-1-16-0-ai-gateway/>, read 2026-12-22.
- [openrouter116] <https://openrouter.ai/api/v1/models/typesafe/jev-1.16/endpoints>, read 2026-12-22.
- [system-one-dec22] <https://docs.typesafe.ai/concepts/system-one>, read 2026-12-22.
- [models] <https://docs.typesafe.ai/models>, read 2026-10-04.
- [api] <https://docs.typesafe.ai/api>, read 2026-10-04.
- [gateways] <https://docs.typesafe.ai/sdk/python/usage>, read 2026-10-04.
- [js-retry] <https://docs.typesafe.ai/sdk/javascript/api/interfaces/RetryPolicy> and
  <https://docs.typesafe.ai/sdk/javascript/api/interfaces/RequestOptions>, read 2026-10-04.
- [py-retry] <https://docs.typesafe.ai/sdk/python/api/retries>, read 2026-10-04.
- [legal] <https://docs.typesafe.ai/legal>, read 2026-10-04.
- [mca] <https://typesafe.ai/legal/mca>, last updated 2026-09-23, read 2026-10-04.
- [status] <https://status.typesafe.ai>, read 2026-10-04.
- [announcement] <https://typesafe.ai/blog/introducing-system-one-models-and-jev>, read 2026-10-04.
- [openrouter] <https://openrouter.ai/typesafe/jev-1.13>, read 2026-10-04.
- [vercel-429] <https://community.vercel.com/t/typesafe-ai-jev-requests-shed-with-429-and-providerattemptcount-0-per-team-throttling/49779>,
  forum thread opened 2026-09-26, read 2026-10-04.
- [models-oct27] <https://docs.typesafe.ai/models>, read 2026-10-27.
- [jev114] <https://typesafe.ai/blog/jev-1-14>, release post for Jev 1.14 dated 2026-10-14, read
  2026-10-27.
- [images] <https://docs.typesafe.ai/images.md>, read 2026-10-27.
- [system-one-oct28] <https://docs.typesafe.ai/concepts/system-one>, read 2026-10-28.
- [mca-oct27] <https://typesafe.ai/legal/mca>, last updated 2026-09-23, read 2026-10-27.
- [netlify] <https://netlify.com/changelog/typesafe-jev-1-14-0-ai-gateway>, page updated 2026-10-27,
  read 2026-10-28.
