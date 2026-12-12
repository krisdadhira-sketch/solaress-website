// Solar ESS customer price list "Solar ESS Products" (13 Dec 2026), for registered customers.
//   GET /api/pricelist  with header "x-pricelist-password"  ->  the price list PDF
// Password: PRICELIST_PASSWORD (Netlify environment variable, sent to registered customers);
// the admin password (MEMBERS_ADMIN_PASSWORD) also opens it. Nothing here is public without a password.
// Update: python3 tools/prices_page.py path/to/new.pdf  (rewrites pricelist.json).
import crypto from "node:crypto";
import data from "./pricelist.json" with { type: "json" };

const json = (b, s = 200) => new Response(JSON.stringify(b), { status: s, headers: { "content-type": "application/json", "cache-control": "no-store" } });
function eq(a, b) { a = Buffer.from(String(a)); b = Buffer.from(String(b)); return a.length === b.length && crypto.timingSafeEqual(a, b); }
function ok(pw) {
  if (!pw) return false;
  const pl = String(process.env.PRICELIST_PASSWORD || "").trim(), ad = String(process.env.MEMBERS_ADMIN_PASSWORD || "").trim();
  return (pl && eq(pw, pl)) || (ad && eq(pw, ad));
}

export default async (req) => {
  const pw = String(req.headers.get("x-pricelist-password") || "").trim();
  if (!ok(pw)) { await new Promise(r => setTimeout(r, 800)); return json({ error: "unauthorized" }, 401); }
  return new Response(Buffer.from(data.b64, "base64"), {
    headers: { "content-type": "application/pdf", "content-disposition": `attachment; filename="${data.name}"`, "cache-control": "no-store" },
  });
};

export const config = { path: "/api/pricelist" };
