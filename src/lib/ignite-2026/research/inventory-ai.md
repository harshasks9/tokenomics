# inventory-ai — DRAFT (work in progress, raw notes)

As of 2026-12-05.

## Raw notes from the Ignite 2026 Book of News (https://news.microsoft.com/events/ignite/2026/book-of-news/), accessed 2026-12-05
Event: Microsoft Ignite 2026, 17–20 Nov 2026, San Francisco + online. Keynote 17 Nov.

Sections: Azure; Microsoft Foundry; GitHub; Microsoft Copilot; Microsoft Edge; Microsoft IQ; (Web IQ, Work IQ); Continuous improvement; Security (Agent 365, Codename MDASH, Defender, Entra, Intune, Perception, Purview); Windows.

Foundry
- Continuous improvement: multi-turn evaluation, production insights, agent optimizer GA; human annotation, Managed Training, Programmed Training (open-weight SFT + RL), safety evaluators preview
- Microsoft-Decision-1.1 GA — based on Gemma 4 26B A4B; AA Decision Index v2.1 score 68 (+6); >2x faster than v1; "same competitive price"
- MAI-Code-2 + MAI-Code-2-Flash GA on GitHub; Code-2-Flash private preview in Foundry
- MAI-Image-2.7 + 2.7-Flash preview; MAI-Cyber-2-Flash preview (Codename MDASH only)
- fal video models (Kling, LTX, MiniMax) preview; Baseten on Foundry preview (serverless PAYG)
- Model router: top 50 models; catalog >11,000 models
GitHub
- Microsoft Copilot SDK 2.0 GA (six languages, native Rust runtime)
- GitHub Copilot modernization rulebooks + BYOM GA; app/DB modernization, BizTalk->Logic Apps preview
Microsoft Copilot
- Agent 365 Cost Management preview (admins); forecasting/optimization Frontier; Dec expansion
- Agent 365 Business Analytics Frontier (needs >=1 M365 Copilot licence for MS services; Agent 365 licence for non-MS)
- Autopilot rolling out to Frontier
- Copilot Managed Runtime GA (optional Fabric data backend)
- Copilot Workspaces Frontier
- Copilot Code Frontier (Windows, web, iOS, Android; local sandbox on Windows; macOS soon); GA planned December
- Home in Copilot app rolling out worldwide (announced Sept 2026)
- Auto recommendations (Chat to Cowork) GA; Auto in Cowork using Decision-1.1 Frontier; Office in Copilot GA; Declarative agents in Cowork private preview (Frontier)
- Dynamics 365 Sales plugin GA; D365 ERP apps plugin GA; Dynamics 365 Activate (SAP ECC discovery rolling out; Salesforce CRM migration GA)
- Salesforce in Copilot preview (>38 prebuilt sales skills); Sales Cloud in Teams pilot; Salesforce Data Federation zero-copy with Fabric GA
- Today Brief private preview (Frontier, included with M365 Copilot licence); Today Feed private preview (requires Copilot credits)
Edge for Business: extension safety GA; skills recorder, managed agent browsing preview
Microsoft IQ: GA, no new SKU; Work/Fabric/Foundry/Web IQ context capabilities GA; business plugins Frontier
- Foundry IQ knowledge graphs, Microsoft-Retriever-1, Foundry IQ resource per project preview (usage-based serverless); SharePoint indexed knowledge source GA
- Fabric IQ in Copilot GA; Fabric IQ in Excel, ontologies in GitHub Copilot, ChatGPT and Claude connectors preview
- Web IQ GA to Azure customers at "new, lower price"; Auto/Auto Advanced GA; Places (207.5M entities) GA, Weather GA, Commerce private preview (>40B listings); health-aware ranking GA
- Work IQ: richer context GA, more ways to act GA, listen capability preview, enterprise controls preview, partner platforms GA (OpenAI and Anthropic integrations "coming soon")
Security (sibling owns; AI-agent-specific only)
- Agent 365: Dynamic Agent Risk preview (Check Point, Cyera, Darktrace, Zenity); management insights default GA; action center private preview Dec; Agent Map classification preview; plugins/skills governance GA; MCP server governance (Azure AI Gateway, LiteLLM) preview; local/shadow agent governance preview
- Codename MDASH agentic code security preview (>100 agents, four-stage pipeline)
- Defender runtime protection for local AI agents GA on Windows (Claude Code, GitHub Copilot CLI, Claude Desktop, VS Code ext; network-based for OpenClaw, Ollama, ChatGPT Desktop); needs Defender for Endpoint P2
- Entra Agent ID for local agents preview (Copilot CLI, Claude Code); for Microsoft cloud agents preview (Autopilot); Microsoft MCP Server for Enterprise GA; GSA MCP Firewall preview
- Microsoft Perception GA (formerly Project Perception)
Windows
- Copilot on Windows: local file management, PC diagnostics, Copilot in Windows Search — preview
- Windows 365 for Agents scales to Foundry; persistent Cloud PCs (Frontier preview); Copilot Studio harness available; M Copilot harness preview Dec; Foundry W365 for Agents MCP preview early 2027; eligible for Copilot Credits
- W365 Cloud PCs running local AI models up to 32 vCPU with GPU GA (Foundry Local)
- Windows agent isolation: process container preview; learning/permissive mode GA
