# Fantastic Treasures for 1e FRPG, v0.1.0

An add-on module for the 1e FRPG system for Foundry VTT (system 0.50.0 or later). It restates the magic items, beings and places of Allen Hammack's *Fantastic Treasures* and *Fantastic Treasures II* (Mayfair Games Role Aids 719 and 730, 1984) in plain words, adds the books' d1000 random treasure table, and lets the system's treasure roller draw a share of its magic items from that table. Turn the module on or off in Manage Modules.

The books gather treasures from myth, legend, folklore and religion worldwide (Aladdin's Lamp, Excalibur, Gungnir, the Golden Fleece, Baba Yaga's hut and hundreds more). The module keeps the books' numbers and says what each item does; the long retellings are cut to a line. You need the books for their original text, art and stories.

## Install

In Foundry's Setup screen, go to Add-on Modules, Install Module, and paste this manifest URL:

`https://github.com/gmjeremynow/frpg1e-fantastic-treasures/releases/latest/download/module.json`

## What it adds

- **582 items** in a world compendium, in folders by book and kind (weapons, armor and shields, arrows and ammunition, potions, herbs and foods, rings, rods, staves and wands, scrolls and books, wondrous items, artifacts, and places, beings and lore). Weapons and armor are built on the system's own records with the book's bonus, so the sheet rolls them; ammunition carries its bonus; other items have their description, the book's sale value, charges where the book gives them, and roll buttons for their dice and tables.
- **The Random Treasure Determination Table** (Fantastic Treasures II, pp.80-84) as a d1000 roll table, with sub-tables for lines that name a group. The printed table has some misprints, gaps and missing items; the journal lists how each is read.
- **A treasure roller setting.** The system's Roll Treasure window gets a line "Fantastic Treasures (% of magic items)" (default 10%, set in Configure Settings). Each magic item the roller makes first rolls d%; at or under that number it comes from the d1000 table. When a treasure type asks for a kind of item (potions, scrolls, no swords), only items of that kind are used. 0 turns it off.
- **A journal** in plain words: what the module holds, how the books' terms read in 1E Fantasy RPG (hits to kill, insight, stamina, appeal, saves), the choices made, the author's advice, and the table notes.

On first load the GM is offered the compendia; they can be rebuilt later from Configure Settings.

## Choices made here

- The books' terms are put into 1E Fantasy RPG words: hits to kill are hit points, insight is wisdom, stamina is constitution, appeal is charisma, "save vs. magic" is save vs. spells. Saves the books name that have no column of their own (vs. dexterity, fear and so on) are kept in the books' words for the DM to rule.
- Where a book gives a weapon's bonus but not its kind ("a +4 sword"), a long sword is used and the item says so. A shield of unstated size is a small shield.
- Where an item's damage differs from the system's weapon record, the item says so and has a roll button with the book's dice.
- Entries that cover several items (Aladdin's Treasures, Thor's Items) are split into separate items.
- Where an entry's summary box and its text disagree, the text is followed and the difference noted.
- The books give sale values but no experience points, so the items have no experience value.

## License

The module's code is the author's. The item descriptions restate game rules from the books in new words and do not reproduce their text; *Fantastic Treasures* and *Role Aids* belong to their owners.
