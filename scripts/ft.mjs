/**
 * Fantastic Treasures for 1e FRPG. Plain-words items from Allen Hammack's Fantastic Treasures and Fantastic
 * Treasures II (Mayfair Games Role Aids 719 and 730, 1984), their d1000 random treasure table, and a share of
 * the system treasure roller's magic items drawn from that table.
 */
import { MID, offerImport, importCompendia } from "./compendia.mjs";

let API = null;
let _items = null, _table = null;

async function load() {
  if (!_items) {
    const list = await (await fetch(`modules/${MID}/data/items.json`)).json();
    _items = new Map(list.map(i => [i.name, i]));
  }
  if (!_table) _table = await (await fetch(`modules/${MID}/data/table.json`)).json();
  return { items: _items, table: _table };
}

const kindOf = d => d?.flags?.[MID]?.kind ?? "misc";
const clean = d => { const c = foundry.utils.deepClone(d); delete c._id; delete c.folder; return c; };

/** Roll the d1000 table once. Returns { n, row, picks: [item data] } or null for "roll again" lines. */
export async function rollTable() {
  const { items, table } = await load();
  const n = (await new Roll("1d1000").evaluate()).total;
  const row = table.rows.find(r => n >= r.lo && n <= r.hi);
  if (!row?.items.length) return { n, row, picks: [] };
  const names = row.all ? row.items : [row.items[Math.floor(Math.random() * row.items.length)]];
  return { n, row, picks: names.map(x => items.get(x)).filter(Boolean) };
}

/** Treasure roller source: one item from the d1000 table, matching the DMG kinds asked for when it can. */
async function rollSource({ only = null, exclude = [] } = {}) {
  for (let i = 0; i < 60; i++) {
    const r = await rollTable();
    if (!r.picks.length) continue;
    const k = kindOf(r.picks[0]);
    if ((only && !only.includes(k)) || exclude.includes(k)) continue;
    const [first, ...rest] = r.picks.map(clean);
    const group = r.row.items.length > 1 && !r.row.all ? `; one of ${r.row.items.length} picked at random` : "";
    return { kind: "magic", label: r.picks.map(p => p.name).join(" and "), detail: `Fantastic Treasures d1000 ${String(r.n).padStart(3, "0")}: ${r.row.label}${group}`,
      value: null, data: first, more: rest, missing: false };
  }
  return null;
}

Hooks.once("frpg1e.init", api => {
  API = api;
  if (!api.registerMagicSource) { console.warn(`${MID} | the treasure roller link needs 1e FRPG 0.50.0 or later`); return; }
  api.registerMagicSource({ id: MID, label: "Fantastic Treasures", chance: () => game.settings.get(MID, "chance"), roll: rollSource });
});

Hooks.once("init", () => {
  game.settings.register(MID, "chance", {
    name: "Share of treasure-roller magic items from Fantastic Treasures (%)",
    hint: "Each magic item the system's Roll Treasure window makes rolls d% first; at or under this number it comes from the Fantastic Treasures d1000 table instead of the DMG or UA tables. 0 turns it off. The window can change it for one roll.",
    scope: "world", config: true, type: Number, default: 10, range: { min: 0, max: 100, step: 1 }
  });
  game.settings.register(MID, "compendiaVersion", { scope: "world", config: false, type: String, default: "" });
  game.settings.registerMenu(MID, "rebuild", { name: "Fantastic Treasures compendia", label: "Rebuild the Fantastic Treasures compendia", icon: "fa-solid fa-book",
    type: class extends foundry.applications.api.ApplicationV2 { render() { importCompendia({ confirm: true }); return this; } }, restricted: true });
  game.fantasticTreasures = { importCompendia, rollTable, rollItem: rollSource };
});

Hooks.once("ready", () => {
  if (!API?.registerMagicSource && game.user.isGM) ui.notifications.warn("Fantastic Treasures: the treasure roller link needs 1e FRPG 0.50.0 or later. The compendia still work.");
  if (game.user.isGM) offerImport();
});
