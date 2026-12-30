import { describe, expect, it } from "vitest";
import { Gigstack, Page, type FetchLike } from "../src/index.js";

describe("Pagination across all 4 API v2 styles", () => {
  it("supports style 1 (`next`) while preserving filters and top-level metadata", async () => {
    const urls: URL[] = [];
    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        const u = new URL(String(url));
        urls.push(u);
        const next = u.searchParams.get("next");
        if (!next) {
          return new Response(
            JSON.stringify({
              success: true,
              data: [{ id: "c1" }, { id: "c2" }],
              has_more: true,
              next: "cursor_2",
              total_results: 3,
              livemode: false,
            }),
            { status: 200, headers: { "content-type": "application/json" } },
          );
        }
        return new Response(
          JSON.stringify({
            success: true,
            data: [{ id: "c3" }],
            has_more: false,
            next: null,
            total_results: 3,
            livemode: false,
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }) as FetchLike,
    });

    // Single page preserves metadata
    const first = await client.clients.list({ limit: 2, "created[gte]": 1700000000 });
    expect(first).toBeInstanceOf(Page);
    expect(first.totalResults).toBe(3);
    expect(first.hasMore).toBe(true);
    expect(first.next).toBe("cursor_2");
    expect(first.raw.livemode).toBe(false);

    // Auto-pagination collects all 3 and preserves original filter on page 2
    urls.length = 0;
    const all = await client.clients
      .listAutoPaging({ limit: 2, "created[gte]": 1700000000 })
      .toArray();
    expect(all.map((c) => c.id)).toEqual(["c1", "c2", "c3"]);
    expect(urls).toHaveLength(2);
    expect(urls[1]!.searchParams.get("created[gte]")).toBe("1700000000");
    expect(urls[1]!.searchParams.get("next")).toBe("cursor_2");
  });

  it("supports style 2 (`cursor` / `next_cursor`) including extra metadata like scanned_count", async () => {
    const urls: URL[] = [];
    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        const u = new URL(String(url));
        urls.push(u);
        const cursor = u.searchParams.get("cursor");
        if (!cursor) {
          return new Response(
            JSON.stringify({
              success: true,
              data: [{ id: "wh_1" }],
              has_more: true,
              next_cursor: "c_page_2",
              scanned_count: 10,
            }),
            { status: 200, headers: { "content-type": "application/json" } },
          );
        }
        return new Response(
          JSON.stringify({
            success: true,
            data: [{ id: "wh_2" }],
            has_more: false,
            next_cursor: null,
            scanned_count: 15,
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }) as FetchLike,
    });

    const page1 = await client.webhooks.list({ limit: 1 });
    expect(page1.nextCursor).toBe("c_page_2");
    expect(page1.raw.scanned_count).toBe(10);

    urls.length = 0;
    const items = await client.webhooks.listAutoPaging({ limit: 1 }).toArray();
    expect(items.map((w) => w.id)).toEqual(["wh_1", "wh_2"]);
    expect(urls[1]!.searchParams.get("cursor")).toBe("c_page_2");
  });

  it("supports style 3 (`page` / `found` / `per_page`)", async () => {
    const urls: URL[] = [];
    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        const u = new URL(String(url));
        urls.push(u);
        const page = Number(u.searchParams.get("page") ?? "1");
        if (page === 1) {
          return new Response(
            JSON.stringify({
              success: true,
              data: [{ code: "84111506" }, { code: "81112100" }],
              found: 3,
              page: 1,
              per_page: 2,
            }),
            { status: 200, headers: { "content-type": "application/json" } },
          );
        }
        return new Response(
          JSON.stringify({
            success: true,
            data: [{ code: "43231500" }],
            found: 3,
            page: 2,
            per_page: 2,
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }) as FetchLike,
    });

    const codes = await client.satCatalogs
      .searchProductKeysAutoPaging({ q: "software", limit: 2 })
      .toArray();
    expect(codes.map((c) => c.code)).toEqual(["84111506", "81112100", "43231500"]);
    expect(urls).toHaveLength(2);
    expect(urls[1]!.searchParams.get("q")).toBe("software");
    expect(urls[1]!.searchParams.get("page")).toBe("2");
  });

  it("supports style 4 (`starting_after`) and respects maxItems cap", async () => {
    const urls: URL[] = [];
    const client = new Gigstack({
      apiKey: "test_key",
      fetch: (async (url) => {
        const u = new URL(String(url));
        urls.push(u);
        const sa = u.searchParams.get("starting_after");
        if (!sa) {
          return new Response(
            JSON.stringify({
              success: true,
              data: [{ uuid: "u1" }, { uuid: "u2" }],
              has_more: true,
              next: "u2",
            }),
            { status: 200, headers: { "content-type": "application/json" } },
          );
        }
        return new Response(
          JSON.stringify({
            success: true,
            data: [{ uuid: "u3" }, { uuid: "u4" }],
            has_more: false,
            next: null,
          }),
          { status: 200, headers: { "content-type": "application/json" } },
        );
      }) as FetchLike,
    });

    const capped = await client.satBulkDownload
      .listSatInvoicesAutoPaging({ limit: 2 })
      .toArray(3);
    expect(capped.map((i) => i.uuid)).toEqual(["u1", "u2", "u3"]);
    expect(urls[1]!.searchParams.get("starting_after")).toBe("u2");
  });
});
