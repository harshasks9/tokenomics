/**
 * JAPAC PE INTELLIGENCE (pe.aitokenomics.app · /pe) — host-aware routing.
 *
 * The brief named "PE.aitokenomcis.app"; hostnames are case-insensitive and the
 * family's only apex is aitokenomics.app, so pe.aitokenomics.app is the host.
 * Static files under /pe/… (downloads, data) bypass the proxy matcher and are
 * served from public/pe/ on every host.
 */
export const PE_HOSTS = ["pe.aitokenomics.app"] as const;
export const PE_PREFIX = "/pe";

export function isPeHost(hostname: string): boolean {
  return (PE_HOSTS as readonly string[]).includes(hostname.toLowerCase());
}

/** Browser path → App Router path on the PE host. Paths already under /pe and API routes pass through. */
export function toAppPath(pathname: string): string {
  if (pathname === "/") return PE_PREFIX;
  if (pathname === PE_PREFIX || pathname.startsWith(`${PE_PREFIX}/`) || pathname.startsWith("/api/")) return pathname;
  return `${PE_PREFIX}${pathname}`;
}
