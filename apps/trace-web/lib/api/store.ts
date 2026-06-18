const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

type Store = {
  id: string;
  slug: string;
  name: string;
  nameJp: string | null;
  area: string;
  address: string | null;
  mapUrl: string | null;
  priceMin: number;
  priceMax: number;
  priceBand: string;
  priceRange: string;
  styles: string[];
  colors: string[];
  description: string | null;
  tagline: string | null;
  vibes: string[];
};

export async function getStores(): Promise<Store[]> {
  const res = await fetch(`${API_BASE}/stores`, {
    next: { revalidate: 60 },
  });

  if (!res.ok) {
    throw new Error(`Failed to get stores ${res.status}`);
  }

  return res.json();
}

export async function getStore(slug: string): Promise<Store | null> {
  const res = await fetch(`${API_BASE}/stores/${slug}`, {
    next: { revalidate: 60 },
  });

  if (res.status === 404) return null;
  if (!res.ok) {
    throw new Error(`Failed to get store ${slug}: ${res.status}`);
  }
  return res.json();
}
