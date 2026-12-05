# JAPAC: Microsoft vs Google in AI (Ignite 2026 study, brief `japac`)

As of 2026-12-05. DRAFT IN PROGRESS: sections below are being filled progressively.

## Verified so far (interim notes)

- India: US$17.5B for CY2026–2029, announced 2025-12-09, "largest investment in Asia" (MSFT-CLAIM) [1]. Microsoft now cites
  US$20.5B (the earlier US$3B plus the US$17.5B) [2]. India South Central (Hyderabad, 3 AZ) live; Microsoft dates GA to
  2026-08-06 and formally launched it as "a strategic hub for Asia and the Global South" on 2026-09-21 [2][3].
- Microsoft 365 Copilot in-country processing: 2025-11-04 promise (AU, UK, IN, JP by end-2025; 11 more incl. Malaysia in 2026)
  narrowed on 2026-04-03: AU, IN, UAE, UK, US by end-2026; Canada 2027; **Japan 2028**; Malaysia not mentioned [4].
- Foundry deployment types: an **APAC Data Zone** exists (australiaeast, japaneast, koreacentral, southeastasia, southindia);
  it processes "within any Asia Pacific nation" [5][6]. Regional (in-country) pay-as-you-go for current frontier OpenAI
  models exists only in Australia East (gpt-5.6-sol) [6].
- APAC Data Zone prices 1.2x Global for GPT-6.x (same as EU, vs 1.1x US); Data Zone PTU $1.20/h (US $1.10) [7].
- Claude in Foundry: Global Standard and US Data Zone only; "Enterprise accounts in South Korea" and CSP subscriptions not
  supported [8].

- Japan: US$10B (~¥1.6T) for 2026–2029 announced 2026-04-03 (Brad Smith/PM Takaichi), on top of US$2.9B (Apr 2024); SoftBank and
  SAKURA internet to offer in-Japan GPU compute "through Azure" (SAKURA only "exploring"); GitHub Enterprise Cloud Japan data
  residency; claim "94 percent of Nikkei 225 firms" use M365 Copilot (MSFT-CLAIM).
  https://news.microsoft.com/source/asia/2026/04/03/microsoft-deepens-its-commitment-to-japan-with-10-billion-investment-in-ai-infrastructure-cybersecurity-workforce/
  NOTE: same day (2026-04-03) the Copilot in-country promise for Japan moved to 2028.
- Australia: A$25B (US$18B) to end-2029, announced 2026-04-23; footprint +140%; MACS extended (38,000+ gov accounts secured);
  2023 A$5B grew presence to 29 sites, 3 regions. https://news.microsoft.com/source/asia/2026/04/23/investing-in-australias-ai-future/
  MOU with Australian Government 2026-06-09: https://news.microsoft.com/source/asia/2026/06/09/microsoft-au-government-resiliency-mou/
  DTA Copilot trial Jan–Jun 2024: 7,769 licences, ~60 agencies, 77% optimistic, 1 in 3 daily. https://www.digital.gov.au/initiatives/copilot-trial
  APS AI Plan (2025-11-12): GovAI Chat for all APS, alpha Apr 2026, beta Jul 2026, onshore processing. https://www.finance.gov.au/about-us/news/2026/govai-chat-alpha-trial-now-open-sign-now
- Thailand: >US$1B 2026–2028 announced 2026-03-31; region partners Gulf, AIS, CP, True/True IDC; region NOT live (not on regions list).
  https://news.microsoft.com/source/asia/2026/03/31/microsoft-deepens-thailand-partnership-with-more-than-us1-billion-investment-spanning-technology-trust-and-talent/
- Korea: no 2026 Microsoft Korea investment figure found; KT 5-yr partnership (2024-09-29); AI Tour Seoul 2026-03-26 named KT (M365 Copilot),
  Hyundai Dept Store (Azure OpenAI HEYDI 80k/month), Yonsei, Hyundai AutoEver (GitHub Copilot); 2.72M developers (GitHub Innovation Graph).
- Azure regions list (updated 2026-11-22): APAC GA = Australia Central, Australia East, Australia Southeast, Central India, East Asia (HK),
  India South Central, Indonesia Central, Japan East, Japan West, Korea Central, Korea South, Malaysia West, New Zealand North,
  South India, Southeast Asia (SG), West India (+ restricted Australia Central 2); PREVIEW = Southeast Asia 3 (Senai, MY), Taiwan North.
  No Thailand, Philippines, Vietnam region. https://learn.microsoft.com/en-us/azure/reliability/regions-list
- Pricing (Azure Retail Prices API, 2026-12-05): APAC DZ = 1.2x Global for gpt-6.2-astra ($9.60/$48 vs $8/$40), gpt-6.2-sol, gpt-6.1-sol,
  gpt-5.6-sol (SEA input anomaly 1.1x); US DZ 1.1x. PTU/hour: Global $1.00, APAC DZ $1.20, Regional: AU East $2.28, South India $2.28,
  Japan East $2.46, Korea Central $2.46, Southeast Asia $2.72.
- Regional Provisioned (in-country with PTU) APAC: AU East gpt-5/5.1/5.2/5.4/5.6-sol/o3; Japan East gpt-5/5.1/5.2/5.4/o1/o4-mini;
  Korea Central gpt-5/5.2/5.4; SEA gpt-5.4-mini + 4.x; South India gpt-5/5.1/5.4-mini. No GPT-6.x regional in APAC (UAE North has gpt-6-sol).

- GCR: Azure China (21Vianet) still sells OpenAI models; Bloomberg (via Verse Studio, 2026-06-21): ByteDance on track to spend >$1B on
  Microsoft AI/cloud in 2026; Anthropic absent from Microsoft China line-up. https://buttondown.com/versestudio/archive/microsoft-is-openai-s-china-reseller/
  2024-05 WSJ: Microsoft offered relocation to 700–800 China staff (mostly ML), to US/Ireland/AU/NZ; MS: "optional internal transfer opportunity".
  https://www.theregister.com/2024/05/17/microsoft_china_staff_relocate/ ; https://siliconangle.com/2024/05/16/microsoft-offers-overseas-transfers-china-based-cloud-ai-staff-amid-geopolitical-tensions/
  HK: MS 2024 "no change to our Azure OpenAI service offerings in Hong Kong" (SCMP) https://www.scmp.com/tech/big-tech/article/3268233/microsoft-maintains-ai-services-hong-kong-openai-curbs-api-access-china
  CityU HK lists Azure OpenAI (Jun 2026). Google opened Gemini web app to all HK users 2026-03-16 (Caixin) https://www.caixinglobal.com/2026-03-17/google-to-open-gemini-to-all-users-in-hong-kong-102423987.html
  Microsoft HK: E7 Frontier Suite GA in HK 2026-05-01 https://news.microsoft.com/source/asia/2026/04/22/from-ai-experiments-to-frontier-success-microsoft-brings-agentic-ai-to-hong-kong-organizations/
- Local models: Sarvam-105B in Foundry (2026-03-30) https://techcommunity.microsoft.com/t5/microsoft-foundry-blog/now-in-foundry-nvidia-nemotron-3-super-120b-a12b-ibm-granite-4-0/ba-p/4506917
  tsuzumi 2 on Foundry from 2026-05-20 (evaluation purpose; managed compute; no tuning) https://www.nttdata.com/global/ja/news/topics/2026/052001 ; tsuzumi v1 MaaS from 2024-11-20.
- Copilot Business Japan: ¥3,148 list, promo ¥2,698 user/month (annual, ex tax); USD $21 list/$18 promo to 2026-12-31; suites from 2026-07-01.
  https://www.microsoft.com/ja-jp/microsoft-365/business/additional-services-plans-and-pricing ; https://blogs.windows.com/japan/2025/12/11/introducing-microsoft-365-copilot-business-empowering-small-and-medium-businesse/
- Octoverse 2025: India 21.9M+ developers, +5.2M in a year (14% of new), projected 57.5M by 2030 https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/ ; https://www.business-standard.com/industry/news/github-india-57-million-developers-2030-ai-growth-125102801381_1.html
- Japan groupware share: BOXIL (Jun 2025, n=1,704): M365 14.72%, Cybozu 12.86%, Workspace 7.21%; PIGNUS (Jul 2024, n=3,558): Microsoft 25.21%, Cybozu 14.67%, Workspace 9.0%.
  https://boxil.jp/mag/a7630/ ; https://webtan.impress.co.jp/n/2024/07/15/47329
- Singapore: US$5.5B 2025–2029 "on track to spend" (2026-04-01); free M365 Premium with Copilot 12 months for 200k+ tertiary students. GovTech LaunchPad
  built on Azure OpenAI (MS source); GovTech 2026 deck lists MS Copilot, Claude, ChatGPT, Gemini as productivity surfaces.
- Indonesia Central (3 AZ) + Malaysia West (3 AZ) opened 2025-05-27; US$1.7B (2024–28) and US$2.2B (2024–28). Southeast Asia 3 (Johor) preview.
  https://news.microsoft.com/source/asia/2025/05/27/microsoft-opens-indonesia-central/ ; https://azure.microsoft.com/en-us/blog/microsofts-commitment-to-supporting-cloud-infrastructure-demand-in-asia/
- M365 Copilot local inferencing roadmap RM571886: "In development", GA target December CY2026, AU/IN/UAE/UK/US (modified 2026-09-23) https://mc.merill.net/message/RM571886
- GPU VM list prices (Retail Prices API, 2026-12-05, Linux PAYG/h): ND128isr GB200 v6: eastus2 $108.16; koreasouth $124.40; indonesiacentral $126.54;
  koreacentral $146.00; australiaeast $156.84; southindia $163.32. ND96isr H200 v5: eastus2 $84.80; indonesia/malaysia $99.22; japaneast/koreasouth $106;
  SEA $110.24; AU East $122.96; japanwest $131.44. H100 priced also in jioindiacentral/jioindiawest (Reliance Jio partner regions). No GB300 meter anywhere.

## Sources (interim)

1. https://news.microsoft.com/source/asia/2025/12/09/microsoft-invests-us17-5-billion-in-india-to-drive-ai-diffusion-at-population-scale/
2. https://news.microsoft.com/source/asia/2026/09/21/ai-ambition-into-action-microsoft-brings-ai-ready-capabilities-across-its-india-cloud-infrastructure-establishes-india-south-central-region-as-a-strategic-hub-for-asia-and-global-south/
3. https://www.unite.ai/microsoft-brings-fourth-india-cloud-region-online-in-hyderabad/
4. https://www.microsoft.com/en-us/microsoft-365/blog/2025/11/04/microsoft-offers-in-country-data-processing-to-15-countries-to-strengthen-sovereign-controls-for-microsoft-365-copilot/
5. https://learn.microsoft.com/en-us/azure/ai-foundry/foundry-models/concepts/deployment-types
6. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability
7. https://prices.azure.com/api/retail/prices
8. https://learn.microsoft.com/en-us/azure/foundry/foundry-models/concepts/claude-models-hosting-comparison
