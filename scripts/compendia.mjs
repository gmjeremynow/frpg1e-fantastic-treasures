/** World compendia built from the module's JSON (same approach as the system: no compiled LevelDB packs). */
export const MID = "frpg1e-fantastic-treasures";
export const DATA_VERSION = "1";

const ITEMS = { name: "ft-items", label: "Fantastic Treasures (items)", type: "Item" };
const TABLES = { name: "ft-tables", label: "Fantastic Treasures (tables)", type: "RollTable" };
const JOURNAL = { name: "ft-journal", label: "Fantastic Treasures (rules)", type: "JournalEntry" };

export async function offerImport() {
  if (game.settings.get(MID, "compendiaVersion") === DATA_VERSION) return;
  const ok = await foundry.applications.api.DialogV2.confirm({
    window: { title: "Fantastic Treasures: Compendia" },
    content: "<p>Create the Fantastic Treasures world compendia (the items of both books, the d1000 random treasure table, and notes in plain words)?</p><p class=\"hint\">You can do this later from Game Settings → Configure Settings → Fantastic Treasures.</p>",
    rejectClose: false
  });
  if (ok) await importCompendia();
  else await game.settings.set(MID, "compendiaVersion", DATA_VERSION);
}

async function fresh(def) {
  const CC = foundry.documents.collections.CompendiumCollection;
  const existing = game.packs.get(`world.${def.name}`);
  if (existing) await existing.deleteCompendium();
  return CC.createCompendium({ name: def.name, label: def.label, type: def.type });
}

const json = async f => (await fetch(`modules/${MID}/data/${f}`)).json();

export async function importCompendia({ confirm = false } = {}) {
  if (!game.user.isGM) return;
  if (confirm) {
    const ok = await foundry.applications.api.DialogV2.confirm({ window: { title: "Rebuild the Fantastic Treasures Compendia" },
      content: "<p>Rebuild the Fantastic Treasures compendia? Existing copies in this world are replaced.</p>", rejectClose: false });
    if (!ok) return;
  }
  const [items, table, journals] = await Promise.all([json("items.json"), json("table.json"), json("journals.json")]);

  // Items, in folders by book and kind.
  const ipack = await fresh(ITEMS);
  const fnames = [...new Set(items.map(i => i.folder))].sort();
  const folders = await Folder.createDocuments(fnames.map((name, i) => ({ name, type: "Item", sorting: "a", sort: i * 10 })), { pack: ipack.collection });
  const fid = new Map(folders.map(f => [f.name, f.id]));
  const uuid = new Map();
  for (let i = 0; i < items.length; i += 50) {
    const made = await Item.createDocuments(items.slice(i, i + 50).map(({ folder, ...d }) => ({ ...d, folder: fid.get(folder) ?? null })), { pack: ipack.collection });
    for (const d of made) uuid.set(d.name, d.uuid);
  }

  // The d1000 table, with sub-tables for lines that name a group.
  const tpack = await fresh(TABLES);
  const sub = [];
  for (const r of table.rows) if (r.items.length > 1 && !r.all) sub.push(r);
  const subDocs = await RollTable.createDocuments(sub.map(r => ({
    name: `Fantastic Treasures: ${r.label}`, formula: `1d${r.items.length}`, replacement: true, displayRoll: true,
    description: `<p>One item of the group on line ${String(r.lo).padStart(3, "0")}${r.hi > r.lo ? `-${String(r.hi).padStart(3, "0")}` : ""} of the d1000 table, picked at random.</p>`,
    results: r.items.map((n, i) => ({ type: "document", documentUuid: uuid.get(n), name: n, img: items.find(x => x.name === n)?.img, range: [i + 1, i + 1], weight: 1 }))
  })), { pack: tpack.collection });
  const subUuid = new Map(sub.map((r, i) => [r.lo, subDocs[i].uuid]));
  const link = n => `@UUID[${uuid.get(n)}]{${n}}`;
  const results = table.rows.map(r => {
    const range = [r.lo, r.hi], weight = r.hi - r.lo + 1;
    if (!r.items.length) return { type: "text", name: "Roll again", description: `<p>Roll again (${r.label}).</p>`, range, weight };
    if (r.all) return { type: "text", name: r.label, description: `<p>${r.items.map(link).join(" and ")}</p>`, range, weight };
    if (r.items.length > 1) return { type: "document", documentUuid: subUuid.get(r.lo), name: r.label, range, weight };
    const it = items.find(x => x.name === r.items[0]);
    return { type: "document", documentUuid: uuid.get(r.items[0]), name: r.items[0], img: it?.img, range, weight };
  });
  const fixes = `<ul>${table.fixes.map(f => `<li>${f}</li>`).join("")}</ul>`;
  await RollTable.createDocuments([{
    name: "Fantastic Treasures: Random Treasure (d1000)", formula: "1d1000", replacement: true, displayRoll: true,
    description: `<p>The Random Treasure Determination Table of Fantastic Treasures II (pp.80-84), covering both books. Roll for magic first; the DM may always roll again or choose another item. Group lines roll on their own sub-table.</p>${fixes}`,
    results
  }], { pack: tpack.collection });

  // Notes.
  const jpack = await fresh(JOURNAL);
  await JournalEntry.createDocuments(journals, { pack: jpack.collection });

  ui.notifications.info(`Fantastic Treasures: ${items.length} items, the d1000 table and ${sub.length} group tables.`);
  await game.settings.set(MID, "compendiaVersion", DATA_VERSION);
}
