import json
STYLE = ("Character turnaround sheet for a live-action fantasy film: front view, side view and one action pose of the same character, "
         "on a plain mid-grey studio background, photoreal textures, natural film lighting, no text, no logos, no captions. ")
C = [
 ("M01","monster",("잉걸","Ingeol"),"fire","A fox-sized salamander-fox creature whose scales look like cooling lava, cracks glowing orange, ember-tipped bushy tail, big curious amber eyes; 60 percent cute, 40 percent fierce."),
 ("M02","monster",("너울","Neoul"),"water","A river spirit shaped like a small whale crossed with an axolotl, translucent blue fins, water rippling over its skin, gentle round face with wide dark eyes; 60 percent cute, 40 percent fierce."),
 ("M03","monster",("우레","Ure"),"lightning","A huge wolf made of dark storm clouds, lightning crackling inside its body, glowing pale eyes, mane like rolling thunderheads; 60 percent cute, 40 percent fierce."),
 ("M04","monster",("바위등","Bawideung"),"rock","A giant tortoise whose shell is a mossy boulder with small ferns and stones on it, ancient wrinkled face, slow heavy legs like tree trunks; 60 percent cute, 40 percent fierce."),
 ("M05","monster",("어스름","Eoseureum"),"shadow","A panther made of drifting black smoke, solid only at the paws and face, two warm lantern-like eyes, smoke trailing off its tail; 60 percent cute, 40 percent fierce."),
 ("M06","monster",("서리발","Seoribal"),"ice","A shaggy white mountain ram with clear ice horns curling like glass, frost forming on its fur, breath freezing in the air; 60 percent cute, 40 percent fierce."),
 ("D01","princess",("서리꽃 드레스","Frostbloom gown"),"ice","A Korean girl about 6 wearing a pale silver-blue gown embroidered with frost patterns, a short cape of white wool, small ice-crystal hair pins; original design, not based on any film."),
 ("D02","princess",("노을 꽃잎 드레스","Sunset petal gown"),"flower","A Korean girl about 6 wearing a layered coral and peach gown made of soft petal-shaped tulle, a wreath of real small flowers in her hair; original design, not based on any film."),
 ("D03","princess",("별빛 벨벳 드레스","Starlight velvet gown"),"star","A Korean girl about 6 wearing a deep violet velvet gown sewn with tiny star-like beads, a small silver star wand; original design, not based on any film."),
 ("F01","friend",("눈송이","Snowflake"),"ice","A small white arctic fox with very fluffy fur and frost on its whiskers, companion of the frost princess."),
 ("F02","friend",("꽃잎","Petal"),"flower","A small brown wild rabbit with a few real flower petals caught in its fur, companion of the petal princess."),
 ("F03","friend",("별지기","Starkeeper"),"star","A small grey long-eared owl with silver-tipped feathers that catch the light, companion of the starlight princess."),
 ("O01","outfit",("갑옷형","Armor"),"hero","A Korean boy about 7 in light hero armor of worn brown leather plates and brass buckles over a dark tunic, practical and handmade-looking; original design."),
 ("O02","outfit",("망토형","Cape"),"hero","A Korean boy about 7 in a heavy weathered charcoal cape with a hood, simple dark clothes and boots underneath, wind-worn hem; original design."),
 ("O03","outfit",("슈트형","Flight suit"),"hero","A Korean boy about 7 in a dark navy padded flight suit with worn patches, a scarf and small goggles on his forehead; original design."),
]
out = [{"id": i, "kind": k, "name": {"ko": ko, "en": en}, "element": el, "prompt": STYLE + d, "imageUrl": "", "approved": False}
       for i, k, (ko, en), el, d in C]
json.dump(out, open('characters/sheets.json', 'w'), ensure_ascii=False, indent=2)
print(len(out))
