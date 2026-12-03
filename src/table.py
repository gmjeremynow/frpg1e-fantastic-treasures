"""Random Treasure Determination Table (Fantastic Treasures II, pp.80-84), d1000.

Each row: (lo, hi, label, items). items is a list of item names from the src files; more than one name means the
book lists a group without saying which, so one is picked at random. FIX notes record where the printed table
is wrong (misprinted ranges, overlaps or missing lines) and what was done.
"""
ALL = {326}  # rows that give every listed item, not one of them
FIXES = [
    "007-022: the printed table has no lines here. The items between Abracadabra Amulet and Agaric (Achilles' Shield, Achilles' Spear, Aconite, Adam Bell's Bow, Aegir's Charm, Aegis and the Bag of the Winds) fill it, one picked at random.",
    "Ailric's Longbow is printed as 436-437; it belongs in the gap at 031-033.",
    "Wings of Flying is printed as 256-266; read as 265-266.",
    "Loaves of Satiation is printed as 313-313; read as 313-314 (314 is otherwise missing).",
    "346-355: the printed table has no lines here. Fenda Maria's Lamp, Fionn MacCumal's Mantle, Firbolg Bags, Flint and Flying Chariots fill it, one picked at random.",
    "Harpalyce's Sandals (436-437) and Harpoon of Horus (437-438) overlap; read Harpalyce as 436.",
    "These Book I items are not on the printed table, so they never come up on a roll: Bifrost Helm, Cap of Invisibility (Hades), Cloak of Darkness, Devil's Club, Discus of Perseus, Fakir's Rope, Horn of Farspeaking and Lamp of Detecting Lies.",
    "Excalibur (326) gives the sword and its scabbard together.",
    "Sword of Cutting is printed as 551-551; read as 551-552.",
    "Knotted Handkerchief is printed as 569-569; read as 568-569.",
]

ROWS = [
(1, 1, "Aaron's Rod", ["Aaron's Rod"]),
(2, 3, "Aarvak's Shoe", ["Aarvak's Shoe"]),
(4, 6, "Abracadabra Amulet", ["Abracadabra Amulet"]),
(7, 22, "Achilles to Aeolus (not printed)", ["Achilles' Shield", "Achilles' Spear", "Aconite", "Adam Bell's Bow", "Aegir's Charm", "Aegis", "Aeolus' Bag of the Winds"]),
(23, 25, "Agaric", ["Agaric"]),
(26, 27, "Agni's Javelin of Flame", ["Agni's Javelin of Flame"]),
(28, 30, "Ahayuta Achis' Staves", ["Ahayuta achi's Staff of Weather"]),
(31, 33, "Ailric's Longbow", ["Ailric's Longbow"]),
(34, 36, "Aine's Magical Peas", ["Aine's Magical Peas"]),
(37, 39, "Airi's Hidden Treasure Map", ["Airi's Hidden Treasure Map"]),
(40, 41, "Aitvaras", ["Aitvaras"]),
(42, 43, "Akonda", ["Akonda"]),
(44, 45, "Akpou", ["Akpou"]),
(46, 47, "Al's Scissors of Blinding", ["Al's Scissors of Blinding"]),
(48, 50, "Aladdin's Flying Carpet", ["Aladdin's Flying Carpet"]),
(51, 52, "Aladdin's Jewel Trees", ["Aladdin's Jewel Tree"]),
(53, 54, "Aladdin's Lamp", ["Aladdin's Lamp"]),
(55, 56, "Aladdin's Ring", ["Aladdin's Ring"]),
(57, 58, "Alberich's Belt", ["Alberich's Belt of Strength"]),
(59, 60, "Alberich's Sword", ["Alberich's Sword of Invincibility"]),
(61, 62, "Tarnkappe", ["Tarnkappe (Alberich's Cloak of Invisibility)"]),
(63, 63, "Alexander's Cup", ["Alexander's Cup"]),
(64, 65, "Ali Baba's Charm", ["Ali Baba's Charm"]),
(66, 68, "Alicanto", ["Alicanto"]),
(69, 70, "Alimagba Charm", ["Alimagba Charm"]),
(71, 74, "Allheal", ["Allheal"]),
(75, 76, "Alligator Teeth", ["Alligator Teeth Necklace"]),
(77, 78, "Allison Gross's Wand", ["Allison Gross's Wand"]),
(79, 81, "Alraun's Good Luck Charm", ["Alraun (Good Luck Charm)"]),
(82, 83, "Ama-tsu-mara's Mirror", ["Ama-tsu-mara's Mirror"]),
(84, 84, "Ambrosia", ["Ambrosia"]),
(85, 87, "Amethyst", ["Amethyst of Sobriety"]),
(88, 89, "Anapel", ["Anapel"]),
(90, 91, "Ankh", ["Ankh"]),
(92, 93, "Inexhaustible Cauldron", ["Inexhaustible Cauldron of Annwfyn"]),
(94, 95, "Well of Sweet Water", ["Sweet Water of Annwfyn"]),
(96, 98, "Antaeus' Boots of Wrestling", ["Antaeus' Boots of Wrestling"]),
(99, 100, "Antero Vipunen's Gift", ["Antero Vipunen's Gift"]),
(101, 102, "Aphrodite's Girdle", ["Aphrodite's Girdle"]),
(103, 104, "Apples of Ate", ["Apples of Ate"]),
(105, 106, "Apple of Conle", ["Apple of Conle"]),
(107, 108, "Apples of the Hesperides", ["Apples of the Hesperides"]),
(109, 110, "Apple of Prince Ahmed", ["Apple of Prince Ahmed"]),
(111, 112, "Aqhat's Bow", ["Aqhat's Bow"]),
(113, 114, "Arachne's Tapestry", ["Arachne's Tapestry"]),
(115, 116, "Argus's Figureheads", ["Argus' Figurehead"]),
(117, 118, "Arjuna's Magic Bow", ["Arjuna's Magic Bow"]),
(119, 121, "Arjuna's Magic Tome", ["Arjuna's Magical Tome"]),
(122, 122, "Ark of the Covenant", ["Ark of the Covenant"]),
(123, 124, "Arrows of Artemis & Apollo", ["Arrow of Artemis and Apollo"]),
(125, 126, "Arrow of Earthquake Creation", ["Arrow of Earthquake Creation"]),
(127, 128, "Arrow of Flying", ["Arrow of Flying"]),
(129, 130, "Arrow of Island Creation", ["Arrow of Island Creation"]),
(131, 133, "Arrow Ladder", ["Arrow Ladder"]),
(134, 135, "Arrow of Loha Penu", ["Arrow of Loha Penu"]),
(136, 138, "Arrow of Passage Detection", ["Arrow of Passage Detection"]),
(139, 140, "Arrow of Ten Geris", ["Arrow of Ten Geris"]),
(141, 142, "Arrow of Whistling", ["Arrow of Whistling"]),
(143, 144, "Arrow Without Bow", ["Arrow Without Bow"]),
(145, 146, "Asklepios's Staff", ["Asklepios' Staff"]),
(147, 148, "Atalanta's Sandals", ["Atalanta's Sandals"]),
(149, 150, "Autolycus's Boots of Silence", ["Autolycus' Boots of Silence"]),
(151, 151, "Avalon", ["Avalon"]),
(152, 153, "Avenger's Sword", ["Avenger's Sword"]),
(154, 155, "Awl Boy's Corn", ["Awl Boy's Corn"]),
(156, 157, "Ax of Paul Bunyan", ["Ax of Paul Bunyan"]),
(158, 159, "Ayar Magic Items", ["Ayar-Cachi's Ring of Superhuman Strength", "Ayar-manco's Rod of Fortress Construction"]),
(160, 160, "Baba Yaga's Hut", ["Baba Yaga's Hut"]),
(161, 161, "Baba Yaga's Well", ["Baba Yaga's Well of Life"]),
(162, 162, "Baba Yaga's Iron Kettle", ["Baba Yaga's Iron Kettle"]),
(163, 165, "Bag of Crushing", ["Bags of Crushing"]),
(166, 168, "Bagpipes of Charming", ["Bagpipes of Charming"]),
(169, 170, "Bagpipes of Time Distortion", ["Bagpipes of Time Distortion"]),
(171, 172, "Balmung", ["Balmung"]),
(173, 173, "Balor's Eye", ["Balor's Eye"]),
(174, 175, "Barashnum", ["Barashnum"]),
(176, 178, "Basil", ["Basil"]),
(179, 180, "Beans of Magic", ["Beans of Magic"]),
(181, 183, "Bear's Ears", ["Bear's Ears"]),
(184, 186, "Bell of Driving", ["Bells of Driving"]),
(187, 188, "Bellerophon's Bridle", ["Bellerophon's Bridle"]),
(189, 191, "Beltane Cakes", ["Beltane Cake"]),
(192, 193, "Beowulf's Sword", ["Beowulf's Sword"]),
(194, 196, "Berries of Stamina", ["Berries of Stamina"]),
(197, 198, "Bhumiya's Ring", ["Bhumiya's Ring"]),
(199, 200, "Biersal", ["Biersal"]),
(201, 202, "Bodn", ["Bodn"]),
(203, 204, "Borneo Magic Spells", ["Borneo Spell: Cure Animal Bites", "Borneo Spell: Clot Blood"]),
(205, 206, "Boxing Gloves of Polydeuces", ["Boxing Gloves of Polydeuces"]),
(207, 209, "Bracers of Defense", ["Bracers of Defense (Adamant)"]),
(210, 210, "Bragi's Harp of Life", ["Bragi's Harp of Life"]),
(211, 212, "Bran's Boots", ["Bran's Boots of Water Walking"]),
(213, 213, "Bran's Cauldron", ["Bran's Cauldron of Regeneration"]),
(214, 215, "Bran's Silver Staff", ["Bran's Silver Staff"]),
(216, 216, "Brazen Serpent", ["Brazen Serpent"]),
(217, 217, "Brisingamen", ["Brisingamen"]),
(218, 219, "Bucephalus", ["Bucephalus"]),
(220, 221, "al-Buraq", ["al-Buraq"]),
(222, 224, "Caduceus", ["Caduceus"]),
(225, 226, "Caeneus's Spear", ["Caeneus' Spear"]),
(227, 229, "Cap o' Rushes", ["Cap o' Rushes"]),
(230, 231, "Carbuncle of Power", ["Carbuncle of Power"]),
(232, 233, "Cardea's Charm", ["Cardea's Charm"]),
(234, 235, "Cassandra's Crown", ["Cassandra's Crown"]),
(236, 237, "Castle of Floating Granite", ["Castle of Floating Granite"]),
(238, 239, "Caswallan's Sword", ["Caswallan's Sword"]),
(240, 241, "Catseye of Power", ["Catseye of Power"]),
(242, 243, "Cephalus' Perfect Spear", ["Cephalus' Perfect Spear"]),
(244, 244, "Chang Kuo Lao's White Donkey", ["Chang Kuo Lao's White Donkey"]),
(245, 245, "Peach of Immortality", ["Peach of Immortality"]),
(246, 247, "Charm of Death", ["Charm of Death"]),
(248, 250, "Chang Tao-Ling's Spell Book", ["Chang Tao-ling's Spell Book"]),
(251, 252, "Clim of the Clough's Longbow", ["Clim of the Clough's Longbow"]),
(253, 255, "Clover Charm", ["Clover Charm"]),
(256, 257, "Cormac's Cup", ["Cormac's Cup"]),
(258, 258, "Cornucopia", ["Cornucopia"]),
(259, 260, "Cu Roi's Robe of Disguise", ["Cu Roi's Robe of Disguise"]),
(261, 262, "Cuchulain's Spears & Horse", ["Cuchulain's +1 Spear", "Cuchulain's +2 Spear", "Gae Bulg", "Gray of Macha"]),
(263, 264, "Daedalus' Ball of String", ["Daedalus' Endless Ball of String"]),
(265, 266, "Daedalus' Wings of Flying", ["Daedalus' Wings of Flying"]),
(267, 267, "Dagda Mor's Cauldron", ["Dagda's Everfull Cauldron"]),
(268, 268, "Dagda Mor's Pigs", ["Dagda's Two Magic Pigs"]),
(269, 269, "Dagda Mor's Fruit Tree", ["Dagda's Fruit Tree of Plenty"]),
(270, 270, "Dagda Mor's Harp", ["Dagda's Harp"]),
(271, 271, "Dagda Mor's Club", ["Dagda's Club"]),
(272, 273, "Daikoku-ten's Wooden Mallet", ["Daikoku-ten's Wooden Mallet"]),
(274, 275, "David's Cuirass", ["David's Cuirass"]),
(276, 277, "David's Shield", ["David's Shield"]),
(278, 279, "David's Sling", ["David's Sling of Slaying"]),
(280, 281, "David's Helm", ["David's Helm of Understanding"]),
(282, 283, "Diamond King's Sword", ["Blue Cloud (Sword of Speed)"]),
(284, 284, "Diamond King's Parasol", ["Diamond King's Parasol of Power"]),
(285, 285, "Diamond King's Guitar", ["Diamond King's Guitar"]),
(286, 286, "Diamond King's White Rat", ["Diamond King's White Rat"]),
(287, 287, "Diancecht's Spring", ["Water of Diancecht's Spring"]),
(288, 290, "Didi Charm", ["Didi Charm"]),
(291, 292, "Doc Cu'o'c's Axe", ["Doc Cu'o'c's Battle Axe"]),
(293, 294, "Doc Cu'o'c's Charm", ["Doc Cu'o'c's Charm"]),
(295, 296, "Doctor Li's Talisman", ["Doctor Li's Talisman"]),
(297, 298, "Dor-Je", ["Dor-je"]),
(299, 301, "Dracaena", ["Dracaena"]),
(302, 303, "Dragon's Teeth", ["Dragon's Teeth"]),
(304, 304, "Draupnir", ["Draupnir"]),
(305, 306, "Dvalin's Smithy Tools", ["Dvalin's Smithy Tools"]),
(307, 308, "Dvergar's Cap & Cloak", ["Dvergar's Cap", "Dvergar's Cloak"]),
(309, 310, "Dwarven Stones", ["Dwarven Stone of Trapping"]),
(311, 312, "Dwarven Iron Rod", ["Dwarven Iron Rod of Opening"]),
(313, 314, "Dwarven Loaves", ["Dwarven Loaf of Satiation"]),
(315, 316, "Eira's Amulet", ["Eira's Amulet"]),
(317, 317, "El Dorado", ["El Dorado"]),
(318, 319, "Eros' Weapons", ["Eros' Arrow of Desire", "Eros' Whip", "Eros' Axe"]),
(320, 321, "Everfull Bottle", ["Everfull Bottle"]),
(322, 323, "Everfull Horn of Freyja", ["Everfull Horn of Freyja"]),
(324, 325, "Everlasting Loaf", ["Everlasting Loaf"]),
(326, 326, "Excalibur", ["Excalibur", "Scabbard of Excalibur"]),
(327, 329, "Fairy Cap & Cloak of Invisibility", ["Fairy Cap of Invisibility", "Fairy Cloak of Invisibility"]),
(330, 331, "Fairy Ointment", ["Fairy Ointment"]),
(332, 332, "Fairy Harp of Charming", ["Fairy Harp of Charming"]),
(333, 333, "Fairy Spells", ["Fairy Book of Spells"]),
(334, 335, "Faet Fiada", ["Faet Fiada"]),
(336, 337, "Fakir's Butter Jar", ["Fakir's Butter Jar"]),
(338, 339, "Faustian Spells", ["Book of Faust"]),
(340, 342, "Feathers of Attack", ["Feathers of Attack"]),
(343, 345, "Forgall Manach's Magic Castle", ["Forgall Manach's Magic Castle"]),
(346, 355, "Fenda Maria to Flying Chariots (not printed)", ["Fenda Maria's Lamp", "Fionn MacCumal's Mantle", "Firbolg Bag", "Thunderstone (Magic Flint)", "Flying Chariot"]),
(356, 358, "Forseti's Charm", ["Forseti's Charm"]),
(359, 360, "Fountain of Hippocrene", ["Water of Hippocrene"]),
(361, 361, "Fragarach", ["Fragarach"]),
(362, 362, "Freyja's Falcon Skin Cloak", ["Freyja's Falcon Skin Cloak"]),
(363, 363, "Gullin-bursti", ["Gullin-bursti"]),
(364, 364, "Skidbladnir", ["Skidbladnir"]),
(365, 365, "Blodug-hofi", ["Blodug-hofi"]),
(366, 366, "Freyr's Dancing Sword", ["Freyr's Dancing Sword"]),
(367, 367, "Freyr's Charm", ["Freyr's Charm"]),
(368, 369, "Fudo-myoo's Magic Lasso", ["Fudo-myoo's Magic Lasso"]),
(370, 371, "Fudo-myoo's Sword of Mercy", ["Fudo-myoo's Sword of Mercy"]),
(372, 374, "Friar Tuck's Quarterstaff", ["Friar Tuck's Quarterstaff"]),
(375, 377, "Frithiof's Sword", ["Angurvadel (Frithiof's Sword)"]),
(378, 379, "Frodi's Magic Millstones", ["Grotti (Frodi's Magic Millstones)"]),
(380, 380, "Gabriel's Sword", ["Gabriel's Flaming Sword"]),
(381, 381, "Gabriel's Trumpet", ["Gabriel's Trumpet"]),
(382, 383, "Gagates", ["Gagates"]),
(384, 385, "Galahad's Shield", ["Galahad's Shield"]),
(386, 387, "Gandharva Weapons", ["Gandharva Weapon"]),
(388, 388, "Ganymede's Horses", ["Ganymede's Horse"]),
(389, 390, "Garuda's Charm", ["Garuda's Charm"]),
(391, 392, "Gawain's Magic Girdle", ["Gawain's Magic Girdle"]),
(393, 393, "Geush Urvan's Relics", ["Relic of Geush Urvan"]),
(394, 395, "Giant-Slaying Club", ["Giant-slaying Club"]),
(396, 396, "Gigantes' Herb of Invulnerability", ["Gigantes' Herb of Invulnerability"]),
(397, 397, "Gjall", ["Gjall"]),
(398, 399, "Glas Gaibleann", ["Glas Gaibleann"]),
(400, 401, "Glass Mountain", ["Glass Mountain"]),
(402, 402, "Gleipnir", ["Gleipnir"]),
(403, 403, "Golden Fleece", ["Golden Fleece"]),
(404, 404, "Goose of Golden Eggs", ["Goose of Golden Eggs"]),
(405, 405, "The Grail", ["The Grail"]),
(406, 407, "Gran", ["Gran"]),
(408, 409, "Grimhild's Forgetfulness", ["Grimhild's Potion of Forgetfulness"]),
(410, 414, "Grimhild's Sleep", ["Grimhild's Potion of Sleep"]),
(415, 416, "Grimhild's Suggestion", ["Grimhild's Potion of Suggestion"]),
(417, 418, "Grougaldr Spells", ["Grougaldr"]),
(419, 420, "Gullveig's Charm", ["Gullveig's Charm"]),
(421, 421, "Gungnir", ["Gungnir"]),
(422, 423, "Gwydion's Crystal Sphere", ["Gwydion's Crystal Sphere"]),
(424, 425, "Gyges' Ring of Invisibility", ["Gyges' Ring of Invisibility"]),
(426, 426, "Hades's Helm", ["Hades' Helm"]),
(427, 427, "Hag of Beare's Elixir of Regeneration", ["Hag of Beare's Elixir of Regeneration"]),
(428, 430, "Halak's Petrification Powder", ["Halak's Petrification Powder"]),
(431, 432, "Halomancic Salt", ["Halomancic Salt"]),
(433, 434, "Han Hsiang-tzu's Plants", ["Han Hsiang-tzu's Plant"]),
(435, 435, "Harmonia's Necklace", ["Harmonia's Necklace"]),
(436, 436, "Harpalyce's Sandals", ["Harpalyce's Sandals"]),
(437, 438, "Harpoon of Horus", ["Harpoon of Horus"]),
(439, 439, "Harut and Marut", ["Harut and Marut"]),
(440, 441, "Hasan's Bird-Garment", ["Hasan of Bassorah's Bird-garment"]),
(442, 443, "Hasan's Turban", ["Hasan of Bassorah's Turban of Invisibility"]),
(444, 445, "Hasan's Staff", ["Hasan of Bassorah's Staff of Djinni Summoning"]),
(446, 446, "Hatupatu's Sword", ["Hatupatu's Sword"]),
(447, 449, "Hatupatu's Cape", ["Hatupatu's Sacred Cape"]),
(450, 451, "Hecate's Flame", ["Hecate's Flame"]),
(452, 453, "Hedley Kow", ["Hedley Kow"]),
(454, 455, "Helios Lens", ["Helios Lens"]),
(456, 456, "Helm of Heimdall", ["Helm of Heimdall"]),
(457, 457, "Hephaestus' Throne", ["Hephaestus' Magic Throne"]),
(458, 458, "Hephaestus' Net", ["Hephaestus' Magic Net"]),
(459, 459, "Hephaestus' Branding Irons", ["Hephaestus' Branding Iron"]),
(460, 460, "Talos", ["Talos"]),
(461, 462, "Herakles' Club", ["Herakles' Club"]),
(463, 464, "Herakles' Bow", ["Herakles' Bow"]),
(465, 465, "Herakles' Sword", ["Herakles' Golden Sword"]),
(466, 466, "Herakles' Armor & Helm", ["Herakles' Lionskin Armor and Helm"]),
(467, 467, "Hydra's Blood Poison", ["Hydra's Blood Poison"]),
(468, 468, "Hermes' Sandals", ["Hermes' Winged Sandals"]),
(469, 470, "Hermes' Traveler's Pouch", ["Hermes' Traveler's Pouch"]),
(471, 471, "Hermod's Coat & Helm", ["Hermod's Coat and Helm"]),
(472, 473, "Herne the Hunter's Silver Arrow", ["Herne the Hunter's Silver Arrow"]),
(474, 475, "Hiawatha's Moccasins", ["Hiawatha's Moccasins"]),
(476, 477, "Hkaung-beit-set", ["Hkaung-beit-set"]),
(478, 478, "Hlidskajalf", ["Hlidskjalf"]),
(479, 480, "Hodmimer's Forest", ["Wood of Hodmimer's Forest"]),
(481, 482, "Hoo's Baldercake", ["Baldercake"]),
(483, 483, "Hoo's Girdle of Victory", ["Hoo's Girdle of Victory"]),
(484, 484, "Hreidmar's Spells", ["Hreidmar's Book of Spells"]),
(485, 486, "Hylas' Gloves", ["Hylas' Gloves"]),
(487, 489, "Hyperborean Cloak", ["Hyperborean Cloak"]),
(490, 491, "Illa", ["Illa"]),
(492, 492, "Inexhaustible Nut", ["Inexhaustible Nut"]),
(493, 493, "Inexhaustible Purse", ["Inexhaustible Purse"]),
(494, 494, "Izanagi's Sword", ["Izanagi's Sword"]),
(495, 496, "Jacinth of Power", ["Jacinth of Power"]),
(497, 498, "Jack", ["Jack Charm"]),
(499, 500, "Jacob's Ladder", ["Jacob's Ladder"]),
(501, 503, "Jade", ["Blue Jade", "Lavender Jade", "White Jade", "Black Jade", "Vermilion-flecked Jade", "Gold-flecked Jade"]),
(504, 505, "Jarl's Runes", ["Jarl's Rune: Heal/Remove Pain", "Jarl's Rune: Extinguish Fire", "Jarl's Rune: Calm Seas", "Jarl's Rune: Speak with Birds"]),
(506, 508, "Jasper", ["Mottled Jasper"]),
(509, 509, "Jericho Horn", ["Jericho Horn"]),
(510, 510, "Jewel-Producing Potion", ["Jewel-producing Potion"]),
(511, 512, "Jimsonweed", ["Jimsonweed"]),
(513, 513, "Joe Magarac's Gloves", ["Joe Magarac's Gloves"]),
(514, 514, "John Henry's Hammer", ["John Henry's Hammer"]),
(515, 515, "Jonah's Diamond", ["Jonah's Diamond"]),
(516, 516, "Joseph's Shirt", ["Joseph's Shirt"]),
(517, 517, "Kaaba", ["Kaaba"]),
(518, 519, "Kalevala", ["Kalevala"]),
(520, 521, "Kanaima", ["Kanaima"]),
(522, 522, "Kantele of Vainamoinen", ["Kantele of Vainamoinen"]),
(523, 524, "Karshipta", ["Karshipta Bird"]),
(525, 525, "Kay's Pendant", ["Kay's Pendant"]),
(526, 527, "Keresaspa's Gauntlets", ["Keresaspa's Gauntlets"]),
(528, 530, "Keys", ["Key of Black Iron"]),
(531, 532, "Khidr's Charms", ["Charm of Khidr"]),
(533, 534, "Khvarenanh", ["Khvarenanh"]),
(535, 536, "Killing by Pointing Stone", ["Killing by Pointing Stone"]),
(537, 538, "King of Ireland's Son's Bow", ["Bow of Marksmanship (King of Ireland's Son)"]),
(539, 540, "King of Ireland's Son's Hood", ["Hood of Hearing"]),
(541, 542, "King of Ireland's Son's Hose", ["Hose of Speed"]),
(543, 544, "King of Ireland's Son's Tunic", ["Tunic of Mighty Lungs"]),
(545, 546, "King of Ireland's Son's Gloves", ["Gloves of Stone-breaking"]),
(547, 548, "King of Ireland's Son's Cap", ["Day Cap of Invisibility"]),
(549, 550, "King of Ireland's Son's Shoes", ["Shoes of Teleportation"]),
(551, 552, "King of Ireland's Son's Sword", ["Sword of Cutting"]),
(553, 554, "King of Ireland's Son's Pin", ["Pin of Sleeping"]),
(555, 556, "Kintaro's Ring", ["Kintaro's Ring"]),
(557, 558, "Kipriano Prayer Roll", ["Kipriano Prayer Roll"]),
(559, 560, "Klieng's Breastplate", ["Klieng's Breastplate"]),
(561, 562, "Knife of Death", ["Knife of Death"]),
(563, 565, "Knife of Poison Detection", ["Knife of Poison Detection"]),
(566, 567, "Knots of Sorcery", ["Knots of Sorcery"]),
(568, 569, "Knotted Handkerchief", ["Knotted Handkerchief"]),
(570, 571, "Kokkara", ["Kokkara"]),
(572, 572, "Kor's Flame of Immortality", ["Kor's Flame of Immortality"]),
(573, 574, "Kotwal's Charm", ["Kotwal's Charm"]),
(575, 576, "Kresnik's Ring", ["Kresnik's Ring"]),
(577, 577, "Krishna's Fiery Discus", ["Chakra (Krishna's Fiery Discus)"]),
(578, 579, "Kuan Ti's Talisman", ["Kuan Ti's Talisman"]),
(580, 581, "Kubera's Staff", ["Kubera's Staff of Treasure Finding"]),
(582, 582, "Pushpaka", ["Pushpaka"]),
(583, 584, "Kubera's Honey", ["Wondrous Honey of Kubera"]),
(585, 586, "Kun's Swelling Soil", ["Kun's Swelling Soil"]),
(587, 589, "Kusa Grass", ["Kusa Grass Seed"]),
(590, 590, "Laevateinn", ["Laevateinn"]),
(591, 592, "Lancelot du Lac's Magic Saddle", ["Lancelot du Lac's Magic Saddle"]),
(593, 594, "Leander's Girdle of Swimming", ["Leander's Girdle of Swimming"]),
(595, 596, "Leg Grease", ["Leg Grease"]),
(597, 598, "Leprechaun Magic", ["Leprechaun's Crock of Treasure", "Leprechaun's Three Wishes", "Leprechaun's Staff", "Charmed Shilling", "Leprechaun's Talisman of Teleportation"]),
(599, 600, "Lha-K'a's Arrow", ["Lha-K'a's Arrow"]),
(601, 601, "Lia Fail", ["Lia Fail"]),
(602, 603, "Lif's Medallion", ["Lif's Medallion of Total Protection"]),
(604, 606, "Life Token", ["Life Token"]),
(607, 609, "Linden Bark", ["Linden Bark"]),
(610, 611, "Llew Llaw Gyffes' Bracelet", ["Llew Llaw Gyffes' Truesilver Bracelet"]),
(612, 613, "Lodestone of Power", ["Lodestone of Power"]),
(614, 614, "Loki's Shoes", ["Loki's Shoes of Travel"]),
(615, 615, "Loki's Belt", ["Loki's Belt of Shapeshifting"]),
(616, 617, "Lotus of Enchantment", ["Lotus of Enchantment"]),
(618, 620, "Love Potion", ["Love Potion"]),
(621, 623, "Luck Ball", ["Luck Ball"]),
(624, 625, "Lugh's Healing Herbs", ["Lugh's Healing Herbs"]),
(626, 627, "Lugh's Sling", ["Lugh's Sling"]),
(628, 629, "Lukuman's Charms", ["Lukuman's Charm"]),
(630, 631, "Lung Wang's Tokens", ["Lung Wang's Token"]),
(632, 632, "Lu-tsu's Wonderful Sword", ["Lu-tsu's Wonderful Sword"]),
(633, 635, "Lycanthropy Medallion", ["Lycanthropy Medallion"]),
(636, 637, "Lyre of Building", ["Lyre of Building"]),
(638, 640, "Lychnis", ["Lychnis"]),
]

# Book II rows as printed (labels only; matched to item names once Book II is written).
PRINTED_2 = """641|641|Medyr's Gloves
642|642|Drem's Lenses
643|643|Sgilti Lightfoot's Boots
644|644|Macha's Talisman of Speed
645|645|Magic Cauldron
646|647|Magic Comb
648|648|Magic Ship
649|649|Magsawi
650|650|Mannanan's Awl
651|652|Mannanan's Cloak
653|653|Mannanan's Chariot
654|654|Mannanan's Helm
655|655|Mannanan's Mantle
656|657|Mannanan's Pouch
658|659|Mandrake
660|661|Mani
662|663|Marsk Stig's Sword
664|665|Marsyas' Cursed Aulos
666|667|Marut's Spear
668|669|Marut's Helmet
670|672|Marut's Poultice
673|674|Maui's Fishing Line
675|676|Medea's Potion
677|678|Medea's Robe
679|680|Melampus' Necklace of Animal Communication
681|682|Merlin's Spells
683|685|Mermaid's Cap
686|687|Midas Magic
688|689|Milesian Amulet of Sea Safety
690|690|Mimir's Well
691|692|Mirror of al-Asnam
693|694|Mirror of Body Trapping
695|697|Mistletoe
698|698|Mjollnir
699|702|Moly
703|704|Moonstone
705|705|Moon Tree and Sun Tree
706|707|Mordred's Pendant of Persuasiveness
708|709|Morgan le Fay's Ring
710|711|Morgan le Fay's Crystal Orb
712|713|Mriganka
714|716|Mustard Seeds
717|717|Naga's Elixir
718|718|Naga's Image
719|720|Nag-pa's Armor of Demon Resistance
721|721|Naglfar
722|723|Nakali Charm
724|725|Nala's Chariot
726|727|Narmada River Water
728|730|Nettle
731|732|Ngona Horn
733|734|Nguneme
735|735|Nibelungen Treasure
736|738|Nightingale Poison
739|740|Nimrod's Robe
741|742|Niord's Glove
743|744|No-Cha's Trousers
745|746|No-Cha's Bracelet
747|747|No-Cha's Bow
748|749|Nuts of Knowledge
750|751|Ob
752|754|Obstacle Brush
755|757|Obstacle Thorn
758|759|Obstacle Mirror
760|760|Odin's Auger
761|761|Odin's Whetstone
762|762|Odin's Gungnir
763|763|Charm (any one)
764|765|(roll again)
766|769|Oenone's Unguents
770|771|Old Man of the Mountain's Belt
772|773|Opal of Power
774|775|Ophir
776|777|Orpheus' Lyre
778|778|Osiris' Scale of Truth
779|780|Pan's Pipes
781|784|Pande Weapons
785|785|Parasurama's Axe
786|787|Parijata
788|788|Peaches of Immortality
789|791|Pearl
792|793|Periclymenus' Girdle
794|795|Perkunas' Bullets
796|797|Perseus' Sickle
798|799|Perseus' Kibisis
800|801|Philosophers' Stone
802|804|Philtre of Stamina & Endurance
805|806|Phurbu
807|808|Pleiadic Rain Charm
809|810|Polyidus' Herb of Resurrection
811|812|Pot of Capturing
813|815|Potion of Curing
816|818|Potion of Healing
819|822|Potion of Aging
823|825|Potion of Dispelling
826|826|Prester John's Emerald Scepter
827|828|Prince Kobo's Brush
829|830|(roll again)
831|832|Puca
833|833|Qaf
834|837|Quirin Stone
836|836|Ragnar Lodbrok's Armor
839|840|Rahab's Amulet
841|842|Ran's Net
843|843|Raphael's Sword
844|845|Ravana's Phylactery
846|848|Rip van Winkle Potion
849|850|Rishi's Ring
851|852|Rising Rock
853|854|Robin Hood's Longbow
855|856|Robin Hood's Longsword
857|858|Robin Hood's Cloak
859|860|Roland's Horn & Sword
861|863|Rosemary
864|864|Round Table
865|866|Ruby of Foretelling
867|869|Rue & Vervain
870|870|Rumplestiltskin's Spinning Wheel
871|872|Sabdabhedi Bolt
873|874|Saga's Charm
875|875|Saint George's Lance
876|877|Saint Nicholas' Sack
878|879|Sampo
880|880|Sani's Eye
881|881|(not printed)
882|883|Sapphire
884|885|(roll again)
886|887|Scarab Ring
888|889|Scythes' Exercises
890|891|Seide
892|893|Seven-League Boots
894|895|Sferra Cavallo
896|896|Shapeshifting Skin
897|897|Shirt of Nessus
898|898|Shoes of Vidar
899|900|Shu
901|902|Silver Bullets
903|903|Silver Nails
904|905|Silver Branch
906|906|Skanda's Javelin
907|907|Skofnung
908|908|Sleipnir
909|910|Solomon's Seal
911|911|Solomon's Mine
912|912|Spear of Bishamon-ten
913|914|Spear of Armor Piercing
915|915|Spike of Huang Tien Hua
916|918|Spruce Cone
919|920|Staff of Multiple Striking
921|922|Stromkarl's Tunes
923|924|Sword of Distance Cutting
925|926|Sword of Light
927|928|Sword of Sir Balin
929|930|Tai-i-Chen-jen's Miraculous Sphere
931|933|Talisman of Mapping
934|935|Thjalfi's Ring of Fleetness
936|937|Thimble Boat
938|938|Thor's Iarn Greiper
939|939|Thor's Megin-gjord
940|940|Thor's Staff
941|942|Thunder Boomerang
943|945|Thyme
946|947|Tiresias' Staff
948|949|Tobacco
950|951|Topaz
951|952|Trumpet of Demon Resistance
953|954|Trumpet of Fear
955|956|(T) of Warning
957|957|(T) of Wishes
958|959|Turquoise
960|960|Tyrfing
961|961|Ull's Bow
962|962|Ull's Skis
963|964|Unicorn's Horn
965|966|Vainamoinen's Unguents
967|967|Vainamoinen's Scythe
968|968|Valkyries' Arm Bracelet
969|969|Varuna's Noose
970|971|Vishnu's Mace
972|973|Water from Underworld Rivers
974|975|Well de D'yerree
976|977|Were-Shifting Ointment
978|979|Whetstone of Obstruction
980|980|White Staff of Meldorf
981|982|William of Cloudesly's Bow
983|983|William Tell's Crossbow
984|985|Witch's Flying Broom/Staff/Pitchfork
986|987|Witch's Ring
988|989|Witch's Wand
990|991|Wooden Head of Warding
992|993|Xanthos & Balios
994|994|Yama's Noose
995|996|Yarrow
997|998|Yech's Cap
999|999|Yima's Ring
1000|1000|Zlotababa"""

MAP_2 = {
    "Mannanan's Awl": ["Manannan's Awl"], "Mannanan's Cloak": ["Manannan's Cloak"], "Mannanan's Chariot": ["Manannan's Chariot"],
    "Mannanan's Helm": ["Manannan's Helm"], "Mannanan's Mantle": ["Manannan's Mantle of Shapeshifting"], "Mannanan's Pouch": ["Manannan's Pouch"],
    "Merlin's Spells": ["Book of Merlin"], "Mimir's Well": ["Water of Mimir's Well"], "Mjollnir": ["Mjolnir"], "Moonstone": ["Moonstone of Power"],
    "Mustard Seeds": ["Mustard Seed Potion"], "Naga's Elixir": ["Elixir of the Nagas"], "Naga's Image": ["Naga Image"],
    "Nag-pa's Armor of Demon Resistance": ["Nag-pa's Hat of Demon Resistance", "Nag-pa's Breastplate of Demon Resistance"],
    "Nettle": ["Nettle Potion"], "No-Cha's Bow": ["No-Cha's Bow of Demon Slaying"], "Nuts of Knowledge": ["Nut of Knowledge"],
    "Obstacle Brush": ["Obstacle Hair Brush"], "Odin's Gungnir": ["Odin's Spear Gungnir"],
    "Charm (any one)": ["Odin's Charm: Healing", "Odin's Charm: Blunt Blade and Soften Staff", "Odin's Charm: Freeing Prisoners", "Odin's Charm: Stopping Missiles",
                        "Odin's Charm: Reversing Effect", "Odin's Charm: Extinguishing Fires", "Odin's Charm: Storms", "Odin's Charm: Magician Trapping",
                        "Odin's Charm: Invulnerable Allies", "Odin's Charm: Speaking with Dead", "Odin's Charm: Seduction", "Odin's Charm: Faithfulness", "Odin's Charm: Foreknowledge"],
    "Oenone's Unguents": ["Oenone's Unguent"], "Pande Weapons": ["Pande Weapon"], "Peaches of Immortality": ["Peach of Immortality (Hsi Wang Mu)"],
    "Pearl": ["Pearl of Protection"], "Perkunas' Bullets": ["Perkunas' Bullet"], "Perseus' Sickle": ["Sickle of Perseus"], "Perseus' Kibisis": ["Kibisis"],
    "Philtre of Stamina & Endurance": ["Philtre of Stamina and Endurance"], "Potion of Healing": ["Potion of Healing (Arabian Nights)"],
    "Rishi's Ring": ["Rishi's Ring of Transference"], "Roland's Horn & Sword": ["Roland's Horn", "Durendal"], "Rosemary": ["Rosemary Tea"],
    "Round Table": ["The Round Table"], "Rue & Vervain": ["Rue and Vervain"], "Sapphire": ["Healing Sapphire"], "Silver Bullets": ["Silver Bullet (or Weapon)"],
    "Spear of Armor Piercing": ["Goruba-Dike (Spear of Armor Piercing)"], "Spike of Huang Tien Hua": ["Spike of Huang T'ien Hua"],
    "Stromkarl's Tunes": ["Stromkarl's Eleventh Tune"], "Tai-i-Chen-jen's Miraculous Sphere": ["T'ai-i-Chen-jen's Miraculous Sphere"],
    "Talisman of Mapping": ["Talisman of Mapping (Type 1)", "Talisman of Mapping (Type 2)"], "Thor's Iarn Greiper": ["Iarn Greiper"], "Thor's Megin-gjord": ["Megin-gjord"],
    "Thyme": ["Thyme Potion"], "Tobacco": ["Tobacco Poultice"], "Topaz": ["Topaz of Thirst"], "(T) of Warning": ["Trumpet of Warning"], "(T) of Wishes": ["Trumpet of Wishes"],
    "Turquoise": ["Turquoise of Riding"], "Vainamoinen's Unguents": ["Vainamoinen's Unguent"], "Water from Underworld Rivers": ["Water of the Lethe", "Water of the Styx"],
    "Well de D'yerree": ["Water of the Well de D'yerree"], "Were-Shifting Ointment": ["Were-shifting Ointment"], "Witch's Flying Broom/Staff/Pitchfork": ["Witch's Broom of Flying"],
    "Witch's Ring": ["Witch's Ring of Protection"], "Xanthos & Balios": ["Xanthos", "Balios"], "Yarrow": ["Yarrow Poultice"],
    "(roll again)": [], "(not printed)": [], "Solomon's Mine": [],
}
# Range repairs for Book II rows, keyed by printed label.
RANGE_FIX_2 = {"Quirin Stone": (834, 835), "Ragnar Lodbrok's Armor": (836, 838), "Topaz": (950, 950)}
ALL_2 = {"Roland's Horn & Sword"}
FIXES += [
    "Quirin Stone (834-837) and Ragnar Lodbrok's Armor (836-836) overlap and 838 is missing; read as Quirin 834-835, Ragnar 836-838.",
    "881 is not printed; it rolls again.",
    "Solomon's Mine (911) has no entry in either book; it rolls again.",
    "Topaz (950-951) overlaps the Trumpet of Demon Resistance (951-952); read Topaz as 950.",
    "Vishnu's Mace is printed as 979-971; read as 970-971.",
    "The two rows printed \"of Warning\" (955-956) and \"of Wishes\" (957) are the Trumpet of Warning and the Trumpet of Wishes.",
    "These Book II items are not on the printed table, so they never come up on a roll: Magic Canoe, Rope of Trickery, Siegfried's Sword (Balmung), Silver Bell of Lohengrin, Singing Harp, Surtr's Flaming Sword, Wood of Mimir's Forest and Yima's Goad (999 is printed as Yima's Ring only).",
    "Roland's Horn & Sword (859-860) gives both. Water from Underworld Rivers gives the Lethe or the Styx at random.",
]

def rows_2():
    out = []
    for line in PRINTED_2.splitlines():
        lo, hi, lab = line.split("|")
        lo, hi = RANGE_FIX_2.get(lab, (int(lo), int(hi)))
        out.append((lo, hi, lab, MAP_2.get(lab, [lab])))
    return out
