# Single source for KIT.md and kit.html. Edit here, then run build_kit.py.
LOCK = ("The box and sachets in my reference images are our exact product. Copy them exactly: "
        "same shape and proportions, same colours, same circles, same lowercase words. "
        "Do not add, change, translate or invent any words, and do not add any other brand, logo "
        "or readable text anywhere in the picture.")
LOOK = ("Photorealistic, like a real photograph on a full-frame camera. Light exactly as described above, "
        "real contact shadows, slightly warm white balance, muted colours apart from the pack. "
        "No text overlay, no graphics, no filter look.")
KEEP = "Keep the pack exactly as in the reference image: same proportions, colours, circles and words. Change only this: "

SHOTS = [
 dict(id='S01', name='Hero: hand and carton at a desk', tool='Gemini app', ratio='4:5 portrait, then 16:9 (follow-up 1)', variants=3,
  use='Page hero (mobile 4:5, desktop 16:9)',
  prompt="Using my reference images, make a photograph. An Indian woman around 30, in a plain cotton shirt, sits at a wooden work desk by a window in a Bengaluru apartment. Only her hand and forearm are in frame. She holds the box from the reference upright, front facing the camera, just about to open it. On the desk: a steel tumbler of water and a closed notebook, nothing else. Camera at a three-quarter angle, a little above the desk, 90 mm lens look, shallow depth of field with the box front sharp. The box front fills about a third of the frame. Portrait 4:5.",
  edits=["Same scene as a wide 16:9 landscape picture: box on the right third, more desk and window light on the left. " + KEEP.split(' Change')[0],
         KEEP + "make the hand look relaxed and real, short unpainted nails, no rings, no watch."],
  reject="Box shape wrong (not a tall upright carton) or colour blocks out of order (yellow, orange, green from left to right); extra or melted fingers; any other logo; glossy or foil box; a face that looks like a known person."),
 dict(id='S02', name='Tearing a stick over a steel tumbler', tool='Gemini app', ratio='4:5 portrait', variants=3,
  use='"How it works" section',
  prompt="Using my reference images, make a close photograph of two hands tearing open the yellow nimbu sachet from the reference at its top end, held over a plain steel tumbler of water on a black granite kitchen counter. Morning window light from the left. A few grains of powder fall into the water. 100 mm macro lens look, focus on the tear, background soft. Keep the sachet flat to the camera so its circle and the word 'nimbu' read clearly. Portrait 4:5.",
  edits=[KEEP + "the tear is a short straight rip across the top end only, not in the middle.",
         KEEP + "make the tumbler a matte brushed steel tumbler like in an Indian home, with soft reflections."],
  reject="Powder bursts, clouds or splashes; sachet bent so much that the circle and word are hidden; shiny chrome cup; jewellery with logos."),
 dict(id='S03', name='Prepared glass with condensation', tool='Gemini app', ratio='4:5 portrait', variants=3,
  use='Drink section. AI drink colour: internal concept only (gate in the decision)',
  prompt="Using my reference images, make a photograph of a prepared drink: a plain clear glass tumbler of water mixed with the nimbu sachet powder, a very pale, slightly cloudy lemon-straw colour. Fine condensation droplets of different sizes on the glass, with two or three thin streaks. Beside it on a pale oak desk lies the empty torn yellow sachet from the reference, flat, front up. Soft window daylight from the left, real shadow under the glass. 85 mm lens look, camera just above desk height. Portrait 4:5.",
  edits=["Make the drink paler, close to water with only a faint lemon tint. No ice, no lemon slice, no straw, no mint. Keep everything else the same.",
         KEEP + "move the sachet to the lower left so it is fully in frame and flat."],
  reject="Bright yellow, green or neon liquid; ice cubes or splashes; fruit garnish; droplets on the sachet or the desk; a branded glass."),
 dict(id='S04', name='Range flat-lay (the flavour system)', tool='Flow (Nano Banana Pro)', ratio='1:1 square', variants=2,
  use='Range section (the one memorable thing: the flavour system as real objects)',
  prompt="Using my reference images, make a top-down photograph, camera exactly overhead, of the three single-flavour boxes and nine sachets from the reference arranged in a precise grid on a pale grey Kota stone slab. One prop only: a small steel bowl at the edge. Soft daylight with a gentle window shadow across one corner. Square 1:1. " ,
  edits=[KEEP + "warm the light slightly and add a soft leaf shadow from a window plant across the top left corner.",
         KEEP + "tighten the grid so the gaps between all sachets are equal."],
  reject="Missing or duplicated flavours; sachets out of order (nimbu, orange, aam panna); wrong big words on the boxes; extra props."),
 dict(id='S05', name='Kitchen counter trio', tool='Flow (Nano Banana Pro)', ratio='16:9 landscape', variants=2,
  use='Flavours section, desktop',
  prompt="Using my reference images, make a photograph of the three single-flavour boxes from the reference (yellow nimbu, orange, green aam panna, in that order from left to right) standing in a row on a black granite counter in an Indian home kitchen. Morning window light from the left. Behind them, soft and out of focus: a steel tumbler and a small brass bowl of limes. Camera at counter height, 50 mm lens look. Landscape 16:9.",
  edits=[KEEP + "space the boxes a little apart and turn the outer two slightly toward the centre.",
         KEEP + "make the kitchen behind simpler and softer, fewer objects."],
  reject="Branded appliances or jars; clutter; boxes that look glossy or plastic; wrong order."),
 dict(id='S06', name='Commute: stick from a tote bag', tool='Gemini app', ratio='4:5 portrait', variants=3,
  use='"Fits your day" section, mobile',
  prompt="Using my reference images, make a candid photograph on a city metro platform in India in the morning. An Indian woman around 28 in a cotton kurta and a denim jacket, shown from the shoulders down, pulls the orange sachet from the reference out of the side pocket of a canvas tote bag. Platform softly blurred, overcast daylight. No signs, no logos and no readable text in the background. 50 mm lens look at eye level. Portrait 4:5.",
  edits=[KEEP + "make the sachet a little larger in the frame with its front facing the camera.",
         "Remove every sign, logo and piece of readable text from the background. Keep the person and the sachet exactly the same."],
  reject="Real metro branding or signage; readable text; sportswear; a face that looks like a known person."),
 dict(id='S07', name='Working at a desk', tool='Gemini app', ratio='16:9 landscape', variants=3,
  use='Desktop split section',
  prompt="Using my reference images, make a photograph in a small home office in the afternoon. An Indian man around 35 types on a plain laptop with no logo, seen from the side and slightly behind, his face turned away and soft. In the foreground on the desk, sharp: the box from the reference and a clear glass of water. Window daylight from the left. 50 mm lens look at seated eye level. Landscape 16:9.",
  edits=["Remove any logo from the laptop and make its lid plain. Keep the box exactly as in the reference.",
         KEEP + "make the box a little larger and turn its front more toward the camera."],
  reject="Laptop logos or readable screen; a tired or stressed-looking person; mugs or bottles with brands."),
 dict(id='S08', name='Travel: packed in a cabin bag', tool='Gemini app', ratio='4:5 portrait', variants=2,
  use='Travel row',
  prompt="Using my reference images, make a top-down photograph of an open soft cabin bag on a hotel bed with white sheets: a folded linen shirt, a plain toiletry pouch, and tucked in one corner the box from the reference, with one green aam panna sachet lying on the shirt, front up. Soft window light. Portrait 4:5.",
  edits=[KEEP + "make the sachet and box a little larger and both fully visible.",
         "Remove any tag, label or logo on the bag and pouch. Keep the box and sachet exactly as in the reference."],
  reject="Airline or brand tags; passports or tickets; clutter beyond three items plus the pack."),
 dict(id='S09', name='Macro: tear notch and powder', tool='Gemini app', ratio='4:5 portrait', variants=2,
  use='Detail strip',
  prompt="Using my reference images, make an extreme close-up photograph of the torn top end of the yellow nimbu sachet from the reference, lying on dark slate in low warm late-afternoon sun from the left. A small heap of fine off-white powder spills from the tear, the front grains sharp, falling off quickly into soft focus. 100 mm macro lens look. Portrait 4:5.",
  edits=[KEEP + "make the powder heap smaller and quieter, a few loose grains only."],
  reject="Powder explosions or clouds; coloured or glittery powder; sparkles."),
 dict(id='S10', name='Monsoon window sill', tool='Gemini app', ratio='4:5 portrait', variants=2,
  use='Mood break between sections',
  prompt="Using my reference images, make a photograph of the box from the reference standing on a wide painted window sill in a Mumbai apartment during the monsoon. Rain streaks on the glass behind, soft grey-green daylight, a steel tumbler beside the box. Box front sharp, at a slight three-quarter turn. 85 mm lens look, a little above sill height. Portrait 4:5.",
  edits=[KEEP + "a little brighter and warmer inside the room, the rain still visible outside."],
  reject="Water drops on the box; a dark, underexposed picture; plants or objects with logos."),
 dict(id='S11', name='Evening table for two', tool='Flow (Nano Banana Pro)', ratio='16:9 landscape', variants=2,
  use='Closing section, desktop',
  prompt="Using my reference images, make a photograph of an evening at home: two Indian adults in their early 30s at a small wooden dining table, seen from the chest down, each with a glass of water. Between them the three sachets from the reference lie fanned out, fronts up. Warm lamp light from one side, the rest of the room dark and soft. 35 mm lens look at eye level. Landscape 16:9.",
  edits=[KEEP + "move the three sachets closer to the camera so their words read clearly."],
  reject="Wine glasses or party cues; distorted hands; faces in frame."),
 dict(id='S12', name='Hard-sun hand hold (legibility)', tool='Gemini app', ratio='4:5 portrait', variants=2,
  use='Offer block, mobile (the one hard-sun picture)',
  prompt="Using my reference images, make a simple photograph: a hand holds the box from the reference up in front of a cream wall, box front square to the camera and filling half the frame. Crisp warm afternoon sun from a window throws a hard shadow of the window frame across the wall. Portrait 4:5.",
  edits=[KEEP + "move the fingers to the sides of the box so no word is covered."],
  reject="Box tilted more than a little; fingers over the words; extra fingers."),
]

VIDEOS = [
 dict(id='V1', name='Hero settle', src='S01', prompt="Camera almost still, a very slow push-in. The hand sets the box down gently on the desk and lets go. Window light shifts softly as a curtain moves. The box does not turn, bend or change; its front keeps facing the camera. No text appears. Quiet room sound only."),
 dict(id='V2', name='Glass, droplet', src='S03', prompt="Locked-off camera. One condensation droplet slides slowly down the glass and the faint cloud in the drink settles. The sachet on the desk does not move or change. Quiet room sound only."),
 dict(id='V3', name='Monsoon window', src='S10', prompt="Locked-off camera. Rain streams down the window behind; the light dims and brightens slightly as clouds pass. The box and the tumbler stay perfectly still and unchanged. Soft rain sound."),
 dict(id='V4', name='Tear and pour (optional)', src='S02', prompt="Slow motion, camera still. The hands finish tearing the sachet and a thin stream of powder falls into the steel tumbler and dissolves. The sachet keeps its colour, circle and word. Quiet kitchen sound."),
]

DAYS = [
 ("Day 1 (about 45 min)", "Gemini: S01, S02, S03 (3 tries each plus 1 to 2 follow-ups, about 15 to 18 of the ~20). Flow: S04 and S05 images (2 tries each plus 1 follow-up). Upload everything to the Drive folder. We review the same day and tell you which to redo."),
 ("Day 2 (about 45 min)", "Gemini: S06, S07, S08, S09 (2 to 3 tries each plus 1 follow-up, about 18 to 20). Flow: S11 image, then V1 and V2 from the stills we approved from day 1."),
 ("Day 3 (about 30 min)", "Gemini: S10, S12 and any redos we ask for. Flow: V3, plus V4 only if credits remain."),
]
