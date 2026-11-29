import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";
import { JAPANESE_HOST, isJapaneseSite } from "@/lib/i18n";
import { isOptionsRequestAuthenticated } from "@/lib/options/auth";
import { OFFERS_SESSION_COOKIE, isSessionValid } from "@/lib/offers/auth";
import {
  isGatePath,
  isOffersHost,
  isOffersPath,
  toAppPath,
} from "@/lib/offers/routes";
import {
  DEALCHECK_SESSION_COOKIE,
  isSessionValid as isDealCheckSessionValid,
} from "@/lib/deal-check/auth";
import {
  isDealCheckHost,
  isDealCheckPath,
  isGatePath as isDealCheckGatePath,
  toAppPath as toDealCheckAppPath,
} from "@/lib/deal-check/routes";
import { isMdesPath, toAppPath as toMdesAppPath } from "@/lib/mdes/routes";
import {
  gatePathFor as koreaFy27GatePathFor,
  isGatePath as isKoreaFy27GatePath,
  isKoreaFy27Path,
  toAppPath as toKoreaFy27AppPath,
} from "@/lib/korea-fy27/routes";
import { isAgentifyPath, toAppPath as toAgentifyAppPath } from "@/lib/agentify/routes";
import { isUnderTheHoodHost, toAppPath as toUnderTheHoodAppPath } from "@/lib/under-the-hood/routes";
import { isPeHost, toAppPath as toPeAppPath } from "@/lib/pe/routes";

function rewriteWithLanguage(url: URL) {
  return NextResponse.rewrite(url, {
    headers: {
      "Content-Language": "en",
      Vary: "Host",
    },
  });
}

async function handleOptionsRequest(request: NextRequest, optionsHost: boolean) {
  const path = request.nextUrl.pathname;
  const isLoginPath = path === "/login" || path === "/options/login";
  const targetUrl = request.nextUrl.clone();

  if (optionsHost) {
    if (path === "/") targetUrl.pathname = "/options";
    else if (path === "/login") targetUrl.pathname = "/options/login";
    else if (!path.startsWith("/options")) targetUrl.pathname = `/options${path}`;
  }

  if (!isLoginPath && !(await isOptionsRequestAuthenticated(request))) {
    const loginUrl = request.nextUrl.clone();
    loginUrl.pathname = optionsHost ? "/login" : "/options/login";
    loginUrl.searchParams.set("next", optionsHost ? path : `${path}${request.nextUrl.search}`);
    return NextResponse.redirect(loginUrl);
  }

  return rewriteWithLanguage(targetUrl);
}

/**
 * Offers (offers.aitokenomics.app) — passcode gate.
 *
 * Everything except /gate needs a valid signed session cookie. The gate never
 * fails open: an unconfigured SITE_PASSCODE/SESSION_SECRET means no cookie can
 * validate, so every request lands on /gate. noindex is asserted here as well
 * as in the route metadata.
 */
async function handleOffersRequest(request: NextRequest, hostname: string) {
  const path = request.nextUrl.pathname;
  const targetUrl = request.nextUrl.clone();
  targetUrl.pathname = toAppPath(hostname, path);

  const noindex = (response: NextResponse) => {
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    response.headers.set("Content-Language", "en");
    response.headers.set("Vary", "Host");
    return response;
  };

  if (isGatePath(hostname, path)) {
    return noindex(NextResponse.rewrite(targetUrl));
  }

  const authenticated = await isSessionValid(
    request.cookies.get(OFFERS_SESSION_COOKIE)?.value,
  );

  if (!authenticated) {
    const gateUrl = request.nextUrl.clone();
    gateUrl.pathname = isOffersHost(hostname) ? "/gate" : "/offers/gate";
    gateUrl.search = "";
    gateUrl.searchParams.set("next", `${path}${request.nextUrl.search}`);
    return noindex(NextResponse.redirect(gateUrl));
  }

  return noindex(NextResponse.rewrite(targetUrl));
}

/**
 * Deal check (dealcheck.aitokenomics.app · /deal-check) — passcode gate.
 *
 * Same shape as the Offers gate: everything except /gate needs a valid signed
 * session cookie, and an unconfigured DEALCHECK_PASSCODE / session secret
 * means no cookie can validate, so the gate never fails open.
 */
async function handleDealCheckRequest(request: NextRequest, hostname: string) {
  const path = request.nextUrl.pathname;
  const targetUrl = request.nextUrl.clone();
  targetUrl.pathname = toDealCheckAppPath(hostname, path);

  const noindex = (response: NextResponse) => {
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    response.headers.set("Content-Language", "en");
    response.headers.set("Vary", "Host");
    return response;
  };

  if (isDealCheckGatePath(hostname, path)) {
    return noindex(NextResponse.rewrite(targetUrl));
  }

  const authenticated = await isDealCheckSessionValid(
    request.cookies.get(DEALCHECK_SESSION_COOKIE)?.value,
  );

  if (!authenticated) {
    const gateUrl = request.nextUrl.clone();
    gateUrl.pathname = isDealCheckHost(hostname) ? "/gate" : "/deal-check/gate";
    gateUrl.search = "";
    gateUrl.searchParams.set("next", `${path}${request.nextUrl.search}`);
    return noindex(NextResponse.redirect(gateUrl));
  }

  return noindex(NextResponse.rewrite(targetUrl));
}

/**
 * MDES planner (mdes.aitokenomics.app · /mdes) — behind the Deal Check gate.
 *
 * Reuses the Deal Check session cookie and passcode: an unlocked Deal Check
 * session opens this site too, and a locked one lands on /deal-check/gate with
 * a return path. Same never-fails-open behaviour.
 */
async function handleMdesRequest(request: NextRequest, hostname: string) {
  const path = request.nextUrl.pathname;
  const targetUrl = request.nextUrl.clone();
  targetUrl.pathname = toMdesAppPath(hostname, path);

  const noindex = (response: NextResponse) => {
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    response.headers.set("Content-Language", "en");
    response.headers.set("Vary", "Host");
    return response;
  };

  const authenticated = await isDealCheckSessionValid(
    request.cookies.get(DEALCHECK_SESSION_COOKIE)?.value,
  );

  if (!authenticated) {
    const gateUrl = request.nextUrl.clone();
    gateUrl.pathname = "/deal-check/gate";
    gateUrl.search = "";
    gateUrl.searchParams.set("next", `${path}${request.nextUrl.search}`);
    return noindex(NextResponse.redirect(gateUrl));
  }

  return noindex(NextResponse.rewrite(targetUrl));
}

/**
 * Korea AI FY27 plan (korea.aitokenomics.app · /korea-fy27) — behind the Deal
 * Check gate, like MDES. Owns "/" and "/gate" on the Korea host; the Global
 * Sae-A site keeps /korea through the Korea host block further down.
 */
async function handleKoreaFy27Request(request: NextRequest, hostname: string) {
  const path = request.nextUrl.pathname;
  const targetUrl = request.nextUrl.clone();
  targetUrl.pathname = toKoreaFy27AppPath(hostname, path);

  const noindex = (response: NextResponse) => {
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    response.headers.set("Content-Language", "en");
    response.headers.set("Vary", "Host");
    return response;
  };

  if (isKoreaFy27GatePath(hostname, path)) {
    return noindex(NextResponse.rewrite(targetUrl));
  }

  const authenticated = await isDealCheckSessionValid(
    request.cookies.get(DEALCHECK_SESSION_COOKIE)?.value,
  );

  if (!authenticated) {
    const gateUrl = request.nextUrl.clone();
    gateUrl.pathname = koreaFy27GatePathFor(hostname);
    gateUrl.search = "";
    gateUrl.searchParams.set("next", `${path}${request.nextUrl.search}`);
    return noindex(NextResponse.redirect(gateUrl));
  }

  return noindex(NextResponse.rewrite(targetUrl));
}

/**
 * Agentify your Day (agentify.aitokenomics.app · /agentify) — host rewrite,
 * noindex. Not passcode-gated.
 */
function handleAgentifyRequest(request: NextRequest, hostname: string) {
  const targetUrl = request.nextUrl.clone();
  targetUrl.pathname = toAgentifyAppPath(hostname, request.nextUrl.pathname);
  const response = rewriteWithLanguage(targetUrl);
  response.headers.set("X-Robots-Tag", "noindex, nofollow");
  return response;
}

export async function proxy(request: NextRequest) {
  const forwardedHost = request.headers.get("x-forwarded-host");
  const host = forwardedHost ?? request.headers.get("host") ?? request.nextUrl.hostname;
  const hostname = host.split(":")[0].toLowerCase();
  const path = request.nextUrl.pathname;

  if (isOffersPath(hostname, path)) {
    return handleOffersRequest(request, hostname);
  }

  if (isDealCheckPath(hostname, path)) {
    return handleDealCheckRequest(request, hostname);
  }

  if (isMdesPath(hostname, path)) {
    return handleMdesRequest(request, hostname);
  }

  // Korea AI FY27 plan: takes "/" and "/gate" on korea.aitokenomics.app ahead
  // of the Korea host block below, which keeps serving the Sae-A site at /korea.
  if (isKoreaFy27Path(hostname, path)) {
    return handleKoreaFy27Request(request, hostname);
  }

  if (isAgentifyPath(hostname, path)) {
    return handleAgentifyRequest(request, hostname);
  }

  if (hostname === "options.aitokenomics.app" || path.startsWith("/options")) {
    return handleOptionsRequest(request, hostname === "options.aitokenomics.app");
  }

  if (hostname === "deck.aitokenomics.app") {
    const deckUrl = request.nextUrl.clone();
    deckUrl.pathname = "/deck/index.html";
    return rewriteWithLanguage(deckUrl);
  }

  if (hostname === "agentic.aitokenomics.app") {
    const agenticUrl = request.nextUrl.clone();
    agenticUrl.pathname = "/agentic/index.html";
    return rewriteWithLanguage(agenticUrl);
  }

  if (hostname === "gemini25.aitokenomics.app") {
    const geminiUrl = request.nextUrl.clone();
    if (geminiUrl.pathname === "/") {
      geminiUrl.pathname = "/gemini25";
    }
    return rewriteWithLanguage(geminiUrl);
  }

  if (
    hostname === "plus.aitokenomics.app" ||
    hostname === "value.aitokenomics.app" ||
    hostname === "enterprise.aitokenomics.app"
  ) {
    const plusUrl = request.nextUrl.clone();
    if (plusUrl.pathname === "/") {
      plusUrl.pathname = "/gemini-plus";
    }
    return rewriteWithLanguage(plusUrl);
  }

  if (hostname === "voice.aitokenomics.app") {
    const voiceUrl = request.nextUrl.clone();
    if (voiceUrl.pathname === "/") {
      voiceUrl.pathname = "/voice";
    } else if (!voiceUrl.pathname.startsWith("/voice")) {
      voiceUrl.pathname = `/voice${voiceUrl.pathname}`;
    }
    return rewriteWithLanguage(voiceUrl);
  }

  if (hostname === "onedesk.aitokenomics.app") {
    const oneDeskUrl = request.nextUrl.clone();
    if (oneDeskUrl.pathname === "/") {
      oneDeskUrl.pathname = "/onedesk";
    } else if (!oneDeskUrl.pathname.startsWith("/onedesk")) {
      oneDeskUrl.pathname = `/onedesk${oneDeskUrl.pathname}`;
    }
    return rewriteWithLanguage(oneDeskUrl);
  }

  if (hostname === "campus.aitokenomics.app") {
    const campusUrl = request.nextUrl.clone();
    if (campusUrl.pathname === "/") {
      campusUrl.pathname = "/campus";
    } else if (!campusUrl.pathname.startsWith("/campus")) {
      campusUrl.pathname = `/campus${campusUrl.pathname}`;
    }
    return rewriteWithLanguage(campusUrl);
  }

  if (hostname === "natives.aitokenomics.app") {
    const nativesUrl = request.nextUrl.clone();
    if (nativesUrl.pathname === "/") {
      nativesUrl.pathname = "/natives";
    } else if (!nativesUrl.pathname.startsWith("/natives")) {
      nativesUrl.pathname = `/natives${nativesUrl.pathname}`;
    }
    return rewriteWithLanguage(nativesUrl);
  }

  if (hostname === "brief.aitokenomics.app") {
    const briefUrl = request.nextUrl.clone();
    if (briefUrl.pathname === "/") {
      briefUrl.pathname = "/brief";
    }
    return rewriteWithLanguage(briefUrl);
  }

  if (hostname === "strategy.aitokenomics.app") {
    const strategyUrl = request.nextUrl.clone();
    if (strategyUrl.pathname === "/") {
      strategyUrl.pathname = "/strategy/index.html";
    } else if (!strategyUrl.pathname.startsWith("/strategy")) {
      strategyUrl.pathname = `/strategy${strategyUrl.pathname}`;
    }
    return NextResponse.rewrite(strategyUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }

  if (hostname === "agents.aitokenomics.app" || hostname === "agent.aitokenomics.app") {
    const agentsUrl = request.nextUrl.clone();
    if (agentsUrl.pathname === "/") {
      agentsUrl.pathname = "/agents/index.html";
    } else if (!agentsUrl.pathname.startsWith("/agents")) {
      agentsUrl.pathname = `/agents${agentsUrl.pathname}`;
    }
    return NextResponse.rewrite(agentsUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }

  if (hostname === "gemini25.aitokenomics.app") {
    const geminiUrl = request.nextUrl.clone();
    if (geminiUrl.pathname === "/") {
      geminiUrl.pathname = "/gemini25";
    }
    return NextResponse.rewrite(geminiUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }

  if (
    hostname === "plus.aitokenomics.app" ||
    hostname === "value.aitokenomics.app" ||
    hostname === "enterprise.aitokenomics.app"
  ) {
    const plusUrl = request.nextUrl.clone();
    if (plusUrl.pathname === "/") {
      plusUrl.pathname = "/gemini-plus";
    }
    return NextResponse.rewrite(plusUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }
  if (hostname === "data.aitokenomics.app") {
    const dataUrl = request.nextUrl.clone();
    if (dataUrl.pathname === "/") {
      dataUrl.pathname = "/data";
    }
    return rewriteWithLanguage(dataUrl);
  }

  if (hostname === "casestudies.aitokenomics.app") {
    const caseUrl = request.nextUrl.clone();
    caseUrl.pathname =
      caseUrl.pathname === "/"
        ? "/casestudies/index.html"
        : `/casestudies${caseUrl.pathname}`;
    return NextResponse.rewrite(caseUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }

  if (hostname === "news.aitokenomics.app") {
    const newsUrl = request.nextUrl.clone();
    if (newsUrl.pathname === "/") {
      newsUrl.pathname = "/brief";
    }
    return NextResponse.rewrite(newsUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }

  if (hostname === "prudential.aitokenomics.app") {
    const prudentialUrl = request.nextUrl.clone();
    if (prudentialUrl.pathname === "/") {
      prudentialUrl.pathname = "/prudential";
    }
    return NextResponse.rewrite(prudentialUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }

  if (hostname === "korea.aitokenomics.app") {
    const koreaUrl = request.nextUrl.clone();
    if (koreaUrl.pathname === "/") {
      koreaUrl.pathname = "/korea";
    }
    return NextResponse.rewrite(koreaUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
  }

  // MODELCOMP. The brief named the .com host; the rest of the family lives on
  // .app, so both are routed here rather than guessing which DNS record exists.
  if (
    hostname === "modelcomp.aitokenomics.com" ||
    hostname === "modelcomp.aitokenomics.app"
  ) {
    const modelcompUrl = request.nextUrl.clone();
    if (modelcompUrl.pathname === "/") {
      modelcompUrl.pathname = "/modelcomp";
    } else if (!modelcompUrl.pathname.startsWith("/modelcomp")) {
      modelcompUrl.pathname = `/modelcomp${modelcompUrl.pathname}`;
    }
    const response = NextResponse.rewrite(modelcompUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // FrontierOps — multi-cloud AI FinOps dashboard (DAIT).
  if (hostname === "dait.aitokenomics.app") {
    const daitUrl = request.nextUrl.clone();
    if (daitUrl.pathname === "/") {
      daitUrl.pathname = "/finops";
    } else if (!daitUrl.pathname.startsWith("/finops")) {
      daitUrl.pathname = `/finops${daitUrl.pathname}`;
    }
    const response = NextResponse.rewrite(daitUrl, {
      headers: {
        "Content-Language": "en",
        Vary: "Host",
      },
    });
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // AI Governance field guide.
  if (hostname === "governance.aitokenomics.app") {
    const governanceUrl = request.nextUrl.clone();
    if (governanceUrl.pathname === "/") {
      governanceUrl.pathname = "/governance";
    } else if (!governanceUrl.pathname.startsWith("/governance")) {
      governanceUrl.pathname = `/governance${governanceUrl.pathname}`;
    }
    const response = rewriteWithLanguage(governanceUrl);
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // LLM Landscape & Model Evolution Explorer.
  if (hostname === "models.aitokenomics.app") {
    const modelsUrl = request.nextUrl.clone();
    if (modelsUrl.pathname === "/") {
      modelsUrl.pathname = "/llm-landscape";
    } else if (!modelsUrl.pathname.startsWith("/llm-landscape")) {
      modelsUrl.pathname = `/llm-landscape${modelsUrl.pathname}`;
    }
    const response = rewriteWithLanguage(modelsUrl);
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // HARNESS CHOICE — AI harness architecture guide.
  if (hostname === "harness.aitokenomics.app") {
    const harnessUrl = request.nextUrl.clone();
    if (harnessUrl.pathname === "/") {
      harnessUrl.pathname = "/harness";
    } else if (!harnessUrl.pathname.startsWith("/harness")) {
      harnessUrl.pathname = `/harness${harnessUrl.pathname}`;
    }
    const response = rewriteWithLanguage(harnessUrl);
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // IRAS — AI for the Modern Tax Authority (account microsite).
  if (hostname === "iras.aitokenomics.app") {
    const irasUrl = request.nextUrl.clone();
    if (irasUrl.pathname === "/") {
      irasUrl.pathname = "/iras";
    } else if (!irasUrl.pathname.startsWith("/iras")) {
      irasUrl.pathname = `/iras${irasUrl.pathname}`;
    }
    const response = rewriteWithLanguage(irasUrl);
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // THE DEPARTMENT STORE FOR AI — the platform explained as a department store.
  if (hostname === "store.aitokenomics.app") {
    const storeUrl = request.nextUrl.clone();
    if (storeUrl.pathname === "/") {
      storeUrl.pathname = "/store";
    } else if (!storeUrl.pathname.startsWith("/store")) {
      storeUrl.pathname = `/store${storeUrl.pathname}`;
    }
    const response = rewriteWithLanguage(storeUrl);
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // PRICING — model pricing, capability and value explorer (daily-refreshed).
  if (hostname === "pricing.aitokenomics.app") {
    const pricingUrl = request.nextUrl.clone();
    if (pricingUrl.pathname === "/") {
      pricingUrl.pathname = "/pricing";
    } else if (!pricingUrl.pathname.startsWith("/pricing") && !pricingUrl.pathname.startsWith("/api/")) {
      pricingUrl.pathname = `/pricing${pricingUrl.pathname}`;
    }
    const response = rewriteWithLanguage(pricingUrl);
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // ATLAS — AI Intelligence Atlas (knowledge graph of 30 AI thinkers, 2012 → Oct 2026).
  if (hostname === "atlas.aitokenomics.app") {
    const atlasUrl = request.nextUrl.clone();
    if (atlasUrl.pathname === "/") {
      atlasUrl.pathname = "/atlas";
    } else if (!atlasUrl.pathname.startsWith("/atlas") && !atlasUrl.pathname.startsWith("/api/")) {
      atlasUrl.pathname = `/atlas${atlasUrl.pathname}`;
    }
    const response = rewriteWithLanguage(atlasUrl);
    response.headers.set("X-Robots-Tag", "noindex, nofollow");
    return response;
  }

  // ANTHROPIC: UNDER THE HOOD — S-1 teardown + Google Cloud AI GTM companion page.
  if (isUnderTheHoodHost(hostname)) {
    const underTheHoodUrl = request.nextUrl.clone();
    underTheHoodUrl.pathname = toUnderTheHoodAppPath(underTheHoodUrl.pathname);
    return rewriteWithLanguage(underTheHoodUrl);
  }

  // JAPAC PE INTELLIGENCE — PE firm × micro-vertical portfolio map and AI GTM.
  if (isPeHost(hostname)) {
    const peUrl = request.nextUrl.clone();
    peUrl.pathname = toPeAppPath(peUrl.pathname);
    return rewriteWithLanguage(peUrl);
  }

  const japanese = isJapaneseSite(host, request.nextUrl.search);
  const response = NextResponse.next();
  const english = `https://aitokenomics.app${path}`;
  const japaneseUrl = `https://${JAPANESE_HOST}${path}`;

  response.headers.set("Content-Language", japanese ? "ja" : "en");
  response.headers.set("Vary", "Host");
  response.headers.set(
    "Link",
    `<${english}>; rel="alternate"; hreflang="en", <${japaneseUrl}>; rel="alternate"; hreflang="ja", <${english}>; rel="alternate"; hreflang="x-default"`,
  );

  return response;
}

export const config = {
  matcher: ["/((?!api|_next/static|_next/image|favicon.ico|.*\\..*).*)"],
};
