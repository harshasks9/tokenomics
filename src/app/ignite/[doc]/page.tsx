import type { Metadata } from "next";
import { notFound } from "next/navigation";
import DocPage from "@/components/ignite-2026/DocPage";
import { availableDocs } from "@/lib/ignite-2026/docs";

export const dynamicParams = false;

export function generateStaticParams() {
  return availableDocs().map((d) => ({ doc: d.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ doc: string }> }): Promise<Metadata> {
  const { doc } = await params;
  const d = availableDocs().find((x) => x.slug === doc);
  return { title: d ? `${d.title} · Ignite 2026 study (internal and confidential)` : "Ignite 2026 study" };
}

export default async function Page({ params }: { params: Promise<{ doc: string }> }) {
  const { doc } = await params;
  const docs = availableDocs();
  const i = docs.findIndex((x) => x.slug === doc);
  if (i < 0) notFound();
  return <DocPage doc={docs[i]} prev={docs[i - 1]} next={docs[i + 1]} />;
}
