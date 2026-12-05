# ledger-aws — AWS promise-to-delivery ledger, re:Invent 2020–2025 (+2026 status)

DRAFT IN PROGRESS (as of 2026-12-05). Interim notes; final ledger tables, patterns and sources will replace this file.

## Verified so far (interim)
- Trainium announced 2020-12-01 for "second half of 2021" (EC2 + SageMaker); Trn1 preview re:Invent 2021; Trn1 GA 2022-10-10 (~12-15 month slip). Sources: TechCrunch 2020-12-01; AWS What's New 2022-10.
- Trainium2 announced 2023-11-28 ("up to 4x faster training than Trn1", "sometime next year"); Trn2 GA 2024-12-03 in us-east-2 only via Capacity Blocks; "30-40% better price performance than P5e/P5en" (AWS-CLAIM).
- Trainium3 announced 2024-12-03 "expected late 2025"; Trn3 UltraServers GA 2025-12-02 (on time).
- Project Rainier: announced Dec 2024; "fully operational" 2025-10-29 with ~500k Trainium2; >1M Trn2 targeted by end-2025 (AWS-CLAIM).
- BI internal doc (Nov 2025 reporting): Cohere found Trn1/Trn2 "underperforming" H100 (July 2025 doc); Stability AI found Trn2 less competitive; Trainium usage among large customers ~0.5% of Nvidia GPU usage (2024).
- 2026: Amazon $50B investment in OpenAI (Feb 2026), OpenAI commits ~2 GW Trainium; OpenAI models on Bedrock from 2026-04-28 (limited preview) -> GPT-5.6 GA 2026-07-09; GPT-6.2 GA 2026-11-17.
- re:Invent 2026 (Dec 1, 2026): Amazon Ergo open-weight model; Trainium3SR limited preview; Trainium4 H2 2027; Bedrock >300k customers (AWS-CLAIM); AgentCore "tens of thousands" customers (AWS-CLAIM); Greenlight / IAM for agents preview.
- Nova Premier GA 2025-04-30; Nova 2 (Dec 2025): Lite GA, Pro + Omni preview (Forge customers). Nova Canvas/Reel/Sonic v1 EOL Sept 2026.
- Amazon Q Developer IDE plugins: new subs blocked 2026-05-15, EOS 2027-04-30 -> Kiro. Q Business closed to new customers 2026-07-30/31 -> Amazon Quick.
- AWS Service Availability Update 2026-06-30: Bedrock Agents -> "Agents Classic" maintenance (closed to new 2026-07-30), Kendra, Q Business, SageMaker Clarify/Debugger/Model Monitor/Ground Truth etc. to maintenance.
- AWS Service Availability Update Oct 2025: CodeCatalyst, CodeGuru Reviewer, Fraud Detector, Glacier (vaults), S3 Object Lambda, Cloud Directory closed to new customers 2025-11-07; Proton EOS 2026-10-07.
- CodeCommit: de-emphasised Jul 2024, returned to GA 2025-11-24.
- AgentCore: preview 2025-07-16, GA 2025-10-13 (9 regions); A2A only in Runtime at GA.
- Bedrock Agents preview 2023-07, GA 2023-11-28; multi-agent collaboration preview 2024-12, GA 2025-03-10.
