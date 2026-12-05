import type { Metadata } from "next";
import { notFound } from "next/navigation";
import DocPage from "@/components/reinvent-2026/DocPage";
import { availableDocs } from "@/lib/reinvent-2026/docs";

export const dynamicParams = false;

export function generateStaticParams() {
  return availableDocs().map((d) => ({ doc: d.slug }));
}

export async function generateMetadata({ params }: { params: Promise<{ doc: string }> }): Promise<Metadata> {
  const { doc } = await params;
  const d = availableDocs().find((x) => x.slug === doc);
  return { title: d ? `${d.title} · re:Invent 2026 study (internal and confidential)` : "re:Invent 2026 study" };
}

export default async function Page({ params }: { params: Promise<{ doc: string }> }) {
  const { doc } = await params;
  const docs = availableDocs();
  const i = docs.findIndex((x) => x.slug === doc);
  if (i < 0) notFound();
  return <DocPage doc={docs[i]} prev={docs[i - 1]} next={docs[i + 1]} />;
}
