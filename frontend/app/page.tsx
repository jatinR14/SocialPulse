"use client";

import { useEffect, useState, useCallback } from "react";

interface InfluencerSummary {
  id: string;
  name: string;
  display_name: string;
  handle: string;
  platform: string;
  niche: string | null;
  followers_count: number;
  tier: string;
  data_source: string;
}

interface ListResponse {
  results: InfluencerSummary[];
  total: number;
  page: number;
  limit: number;
  total_pages: number;
}

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";
const TIERS = ["Mega", "Macro", "Mid", "Micro"];

function formatFollowers(n: number): string {
  if (n >= 1_000_000) return `${(n / 1_000_000).toFixed(1)}M`;
  if (n >= 1_000) return `${(n / 1_000).toFixed(1)}K`;
  return String(n);
}

export default function Home() {
  const [search, setSearch] = useState("");
  const [debouncedSearch, setDebouncedSearch] = useState("");
  const [niche, setNiche] = useState("");
  const [tier, setTier] = useState("");
  const [page, setPage] = useState(1);

  const [niches, setNiches] = useState<string[]>([]);
  const [data, setData] = useState<ListResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const t = setTimeout(() => setDebouncedSearch(search), 400);
    return () => clearTimeout(t);
  }, [search]);

  useEffect(() => {
    setPage(1);
  }, [debouncedSearch, niche, tier]);

  useEffect(() => {
    fetch(`${API_URL}/api/influencers/niches`)
      .then((res) => res.json())
      .then((d) => setNiches(d.niches || []))
      .catch(() => {});
  }, []);

  const fetchInfluencers = useCallback(() => {
    setLoading(true);
    setError(null);
    const params = new URLSearchParams();
    if (debouncedSearch) params.set("search", debouncedSearch);
    if (niche) params.set("niche", niche);
    if (tier) params.set("tier", tier);
    params.set("page", String(page));
    params.set("limit", "20");

    fetch(`${API_URL}/api/influencers?${params.toString()}`)
      .then((res) => {
        if (!res.ok) throw new Error(`Backend returned ${res.status}`);
        return res.json();
      })
      .then((d: ListResponse) => setData(d))
      .catch((e) => setError(e.message || "Failed to load influencers"))
      .finally(() => setLoading(false));
  }, [debouncedSearch, niche, tier, page]);

  useEffect(() => {
    fetchInfluencers();
  }, [fetchInfluencers]);

  return (
    <main style={{ padding: "2rem", fontFamily: "sans-serif", maxWidth: 1000, margin: "0 auto" }}>
      <h1>SocialPulse AI</h1>
      <p style={{ color: "#666", marginBottom: "1.5rem" }}>
        {data ? `${data.total} influencer profiles` : "Loading..."}
      </p>

      <div style={{ display: "flex", gap: "0.75rem", marginBottom: "1.5rem", flexWrap: "wrap" }}>
        <input
          type="text"
          placeholder="Search by name or handle..."
          value={search}
          onChange={(e) => setSearch(e.target.value)}
          style={{ padding: "0.5rem", flex: "1 1 240px", border: "1px solid #ccc", borderRadius: 4 }}
        />
        <select value={niche} onChange={(e) => setNiche(e.target.value)} style={{ padding: "0.5rem", borderRadius: 4 }}>
          <option value="">All niches</option>
          {niches.map((n) => (
            <option key={n} value={n}>{n}</option>
          ))}
        </select>
        <select value={tier} onChange={(e) => setTier(e.target.value)} style={{ padding: "0.5rem", borderRadius: 4 }}>
          <option value="">All tiers</option>
          {TIERS.map((t) => (
            <option key={t} value={t}>{t}</option>
          ))}
        </select>
      </div>

      {error && (
        <p style={{ color: "#b00020" }}>
          Couldn&apos;t reach the backend ({error}). Is it running at {API_URL}?
        </p>
      )}

      {loading && !error && <p>Loading...</p>}

      {!loading && !error && data && data.results.length === 0 && (
        <p style={{ color: "#666" }}>No influencers match these filters.</p>
      )}

      {!loading && !error && data && data.results.length > 0 && (
        <>
          <div style={{ display: "grid", gap: "0.75rem" }}>
            {data.results.map((inf) => (
              <div
                key={inf.id}
                style={{
                  border: "1px solid #e0e0e0",
                  borderRadius: 6,
                  padding: "0.9rem 1.1rem",
                  display: "flex",
                  justifyContent: "space-between",
                  alignItems: "center",
                }}
              >
                <div>
                  <strong>{inf.display_name || inf.name}</strong>{" "}
                  <span style={{ color: "#888" }}>{inf.handle}</span>
                  <div style={{ fontSize: "0.85rem", color: "#666" }}>
                    {inf.platform} · {inf.niche || "Uncategorized"}
                  </div>
                </div>
                <div style={{ textAlign: "right" }}>
                  <div>{formatFollowers(inf.followers_count)} followers</div>
                  <span
                    style={{
                      fontSize: "0.75rem",
                      padding: "0.15rem 0.5rem",
                      borderRadius: 12,
                      background: "#eee",
                    }}
                  >
                    {inf.tier}
                  </span>
                </div>
              </div>
            ))}
          </div>

          <div style={{ display: "flex", justifyContent: "center", alignItems: "center", gap: "1rem", marginTop: "1.5rem" }}>
            <button disabled={page <= 1} onClick={() => setPage((p) => p - 1)}>
              Previous
            </button>
            <span>
              Page {data.page} of {data.total_pages}
            </span>
            <button disabled={page >= data.total_pages} onClick={() => setPage((p) => p + 1)}>
              Next
            </button>
          </div>
        </>
      )}
    </main>
  );
}