"""Journal pages (plain words). Built into data/journals.json by build.py."""
PAGES = [
("About this module", """
<p>This module restates the magic items, beings and places of two Mayfair Games Role Aids books by Allen Hammack (1984), <em>Fantastic Treasures</em> (Role Aids 719, entries A to L) and <em>Fantastic Treasures II</em> (Role Aids 730, entries M to Z), in plain words for 1E Fantasy RPG.</p>
<p>The books gather treasures from myth, legend, folklore and religion worldwide and give them game numbers. Each entry here keeps the book's numbers (bonuses, dice, chances, durations, values) and says what the item does; the long retellings of the myths are cut to a line. You need the books for their original text, art and full stories.</p>
<h3>What is in the compendia</h3>
<ul>
<li><strong>Fantastic Treasures (items)</strong>: every entry as an item, in folders by book and kind. Weapons and armor are built on the system's own weapon and armor records with the book's bonus, so the sheet rolls them. Arrows and bullets are ammunition with their bonus. Everything else is a magic item with its description, the book's value as the sale value, and roll buttons for its dice and tables.</li>
<li><strong>Fantastic Treasures (tables)</strong>: the book's Random Treasure Determination Table (d1000) as a roll table, with sub-tables where a line names a group.</li>
<li>This journal.</li>
</ul>
<h3>Treasure roller</h3>
<p>The system's Roll Treasure window gains a line, "Fantastic Treasures (% of magic items)". Each magic item the roller makes first rolls d%: at or under that number, the item comes from the d1000 table instead of the DMG or UA tables. The default comes from the world setting (Configure Settings, Fantastic Treasures); the window lets you change it for one roll. 0 turns it off. When a treasure type asks for a kind (potions, scrolls, "no swords"), only Fantastic Treasures items of that kind are used; if none fits, the normal tables are used.</p>
<p>Items rolled this way go into the chat card like any other, and "Give to selected token" hands them over.</p>
"""),
("Reading the entries", """
<p>The books were written for any fantasy game, so a few of their terms are put into 1E Fantasy RPG words here:</p>
<ul>
<li><strong>HTK</strong> (hits to kill) is hit points. <strong>THACO</strong> is "to-hit AC 0". <strong>Skill level</strong> is level.</li>
<li><strong>Intellect</strong> is intelligence, <strong>Insight</strong> is wisdom, <strong>Stamina</strong> is constitution and <strong>Appeal</strong> is charisma.</li>
<li>The books give most bonuses twice, as +1 and as +5%. Only the plus is kept; on d% each +1 is 5%.</li>
<li>"Save vs. magic" is given as save vs. spells. "Save vs. turning to stone" is petrification. Other saves the books name that have no column of their own (vs. dexterity, fear, crushing, disintegration, lightning, magical fire) are kept in the book's words; the DM picks the roll.</li>
<li>Movement is in inches as in the PHB. Metric distances are kept, with the rough mile or acre in parentheses.</li>
<li>Monster statistics in an entry are given in one line: armor class, hit dice, move, alignment, intelligence, attacks and damage, to-hit AC 0, specials and magic resistance.</li>
<li>The books give a sale value for most items and no experience points, so the items here have no experience value.</li>
</ul>
<h3>Choices made here</h3>
<ul>
<li>Where the book gives a weapon's bonus but not its exact kind ("a +4 sword"), a long sword is used, and the description says so. Change the base weapon on the item if you like. Likewise a shield of unstated size is a small shield.</li>
<li>Where an item does damage the system's weapon record cannot show (Fragarach's 1d10/2d10, a branding iron's fire), the description says so and the item has a roll button with the book's dice.</li>
<li>Some entries cover several items (Aladdin's Treasures, Thor's Items); each is a separate item here, named for its owner.</li>
<li>Where the summary box and the text of an entry disagree, the text is followed and the difference noted.</li>
<li>Places and beings (Avalon, Kor, Sleipnir, the Puca) are kept as reference entries in their own folder, so the DM can drop them into play.</li>
</ul>
<h3>The author's advice</h3>
<ul>
<li>Many of these items are very powerful. Each DM decides whether to allow them, and whether to keep or weaken their powers.</li>
<li>The books assume player characters of about 3rd to 7th level, though many items are far stronger or weaker than that.</li>
<li>A god or famous hero will not be happy to find a personal treasure missing, and may come looking for it. Decide the consequences before the item is found. Gods rarely gave their things away; more often they lent them for a dangerous quest.</li>
<li>Something that feeds an army may be worth more than something that kills one.</li>
</ul>
"""),
]
