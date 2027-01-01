#!/usr/bin/env python3
"""Builds chulavistasmoke.com.  Run: python3 build.py
Writes dist/ (upload this to the host) and preview/ (same site, links that work offline).
Change store details in STORE, page text in PAGES, then run it again."""
from zoneinfo import ZoneInfo
import datetime, html, json, pathlib, shutil

ROOT = pathlib.Path(__file__).parent
SITE = "https://chulavistasmoke.com"
LIVE = True    # False hides every page from Google
INDEXNOW = "4cc8ba38aac2f19870018ce476c77b9b"  # lets Bing (which feeds ChatGPT search) hear about changes
STORE = dict(
    name="Chula Vista Smoke & Market", street="573 H St", city="Chula Vista", state="CA", zip="91910",
    phone="(619) 626-6548", tel="+16196266548", lat=32.6315173, lng=-117.0885072,
    maps="https://maps.google.com/maps?cid=1851282774109377065",
    directions="https://www.google.com/maps/dir/?api=1&destination=573+H+St%2C+Chula+Vista%2C+CA+91910",
    instagram="https://www.instagram.com/chulavistasmokemarket/",
)
S = STORE
E = html.escape

ICON = {
    "phone": '<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/>',
    "nav": '<circle cx="12" cy="12" r="10"/><path d="m16 8-2.5 5.5L8 16l2.500-5.500z"/>',
    "arrow": '<path d="M5 12h14M13 6l6 6-6 6"/>',
    "vape": '<rect x="8" y="9" width="8" height="13" rx="2"/><path d="M10 9V5a2 2 0 0 1 4 0v4M12 14v3"/>',
    "cigar": '<path d="M2 14h16v4H2zM21 14v4M6 14v4M18 10c0-2-2-2-2-4s1-2 1-3M21.500 10c0-2-1.500-2.500-1.500-4"/>',
    "glass": '<path d="M9 2h6M10 2v7l-5 9a3 3 0 0 0 2.600 4h8.800a3 3 0 0 0 2.600-4l-5-9V2M7 16h10"/>',
    "hookah": '<path d="M12 2v10M9 4h6M8 22h8M9 12h6l2 6a3 3 0 0 1-3 4h-4a3 3 0 0 1-3-4zM14 8c5 0 7 2 7 6v4"/>',
    "leaf": '<path d="M11 20A7 7 0 0 1 9.800 6.100C15.500 5 17 4.500 19 2c1 2 2 4.200 2 8 0 5.500-4.800 10-10 10zM2 21c0-3 1.900-5.400 5.100-6"/>',
    "paper": '<path d="M4 7l12-4 4 12-12 4zM8 19l-3 1-4-12 3-1"/>',
    "drink": '<path d="M6 8h12l-1.500 13h-9zM5 5h14v3H5zM13 5l2-4"/>',
    "shroom": '<path d="M3 12a9 9 0 0 1 18 0c0 1.500-4 2-9 2s-9-.5-9-2zM10 14l-1 7h6l-1-7M8 8h.01M13 7h.01M16 10h.01"/>',
    "honey": '<path d="M12 2l8 5v10l-8 5-8-5V7zM12 8l4 2.500v4L12 17l-4-2.500v-4z"/>',
    "ticket": '<path d="M3 7h18v4a2 2 0 0 0 0 4v3H3v-3a2 2 0 0 0 0-4zM14 7v11"/>',
    "id": '<rect x="2" y="5" width="20" height="14" rx="2"/><circle cx="8" cy="11" r="2"/><path d="M5 16c.5-1.500 5.500-1.500 6 0M14 10h5M14 14h4"/>',
}
def icon(n, s=18):
    return f'<svg width="{s}" height="{s}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.700" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[n]}</svg>'

# slug, nav name, icon, tile text, title, description, h1, intro, sections[(heading, paragraphs|list)], faqs
PAGES = [
 dict(slug="vape-shop", name="Vape shop", icon="vape", img=("vapes","SMOK, Vaporesso and Geekvape boxes in the vape case at Chula Vista Smoke & Market"), brands=["Geekvape","Vaporesso","SMOK","Uwell (Caliburn)","Voopoo","Lost Vape","Aspire"], tile="Geekvape, Vaporesso, SMOK and more, with pods and coils.",
  title="Vape Shop in Chula Vista, Open 24 Hours | 573 H St",
  desc="Geekvape, Vaporesso, SMOK, Uwell and Voopoo devices, pods and coils at 573 H St, Chula Vista. Open 24 hours. Call (619) 626-6548. 21+ with ID.",
  h1="Vape shop in Chula Vista, open all night.",
  intro="Dead battery at 2 am, or a coil that finally gave up. We keep devices and the small parts that keep them working, and the counter never closes.",
  sections=[
   ("What we carry", ["Vape kits and pod systems", "Disposable devices", "E-liquid", "Replacement pods and coils", "Batteries and chargers"]),
   ("Not sure which part fits?", "Bring the device, or the old pod or coil, with you. Most trouble comes down to the wrong coil for the device or a battery that no longer holds a charge, and both are easier to sort out with the thing in hand."),
   ("New device, pod or coil?", "If the battery still charges and the light still comes on, you may only need a new pod or coil, and that costs less than a new device. If it won't charge or won't turn on, bring it in with its cable and we'll help you work out whether it's worth keeping."),
   ("Before you drive over", "Brands and models change often. Call the counter and we'll look at the shelf while you're on the phone."),
   ("Getting to our Chula Vista vape shop", "We're at 573 H St, across from Chula Vista Center. From I-5 or I-805, take the H Street exit. On the trolley, ride the Blue Line to H Street station and walk a few blocks along H Street. We're also the 24-hour stop for National City, Bonita, Eastlake, Otay Ranch and San Ysidro."),
  ],
  faqs=[("Is there a vape shop open 24 hours in Chula Vista?", "Yes. Chula Vista Smoke & Market at 573 H St is open 24 hours a day, every day, including for vape devices, pods and coils."),
        ("Which vape brands do you carry?", "Geekvape, Vaporesso, SMOK, Uwell (Caliburn), Voopoo, Lost Vape and Aspire, including pods and coils. Call to check an exact model."),
        ("Do you carry disposable vapes?", "Yes. The selection changes, so call (619) 626-6548 to ask what's here today."),
        ("What ID do I need to buy a vape?", "A valid ID showing you're 21 or older. We check every time."),
        ("Can I order vapes online?", "No. Every sale is in person at 573 H St, with ID."),
        ("Can you tell me if a device is in stock?", "Yes. Call (619) 626-6548 at any hour and tell us the brand and model.")]),
 dict(slug="market", name="24-hour convenience store", icon="drink", tile="Cold drinks, iced coffee, chips, candy and groceries, day or night.",
  title="24-Hour Convenience Store in Chula Vista | Snacks & Drinks",
  desc="Cold drinks, iced coffee, energy drinks, chips, candy and groceries, 24/7 at 573 H St, Chula Vista. A corner market that never closes, by the mall.",
  h1="A 24-hour convenience store on H Street.",
  intro="Think of your usual corner store, with full coolers, a snack aisle and a smoke shop under the same roof, and no closing time.",
  sections=[
   ("What's in the coolers", ["Sodas and bottled water", "Energy drinks and sports drinks", "Iced coffee, bottled and canned", "Juice and tea"]),
   ("What's in the aisles", ["Chips and salty snacks", "Candy, gum and chocolate", "International candy", "Grocery basics and everyday essentials"]),
   ("One stop instead of two", "Need a lighter and a cold drink? Papers and something sweet? You don't have to hit the gas station and then the smoke shop. It's all on one receipt, and you can add a Scratcher at the counter."),
   ("Middle of the night, early morning", "Night shift, early shift, long drive home or just hungry at 3 am. We're across from Chula Vista Center, and the lights are on every hour of every day."),
   ("Don't want to get up?", "Snacks, drinks and essentials are on DoorDash and Uber Eats. Check either app to see if we reach you."),
  ],
  faqs=[("Is there a convenience store open 24 hours in Chula Vista?", "Yes. Chula Vista Smoke & Market at 573 H St is open 24 hours a day, every day, with cold drinks, snacks, candy and groceries."),
        ("Where can I get snacks late at night in Chula Vista?", "Walk in any time at 573 H St, across from Chula Vista Center, or look for us on DoorDash and Uber Eats."),
        ("Do I have to be 21 to buy snacks?", "The 21+ ID rule is for tobacco, vapes and other age-restricted products. Snacks and drinks aren't age-restricted."),
        ("Do you have international candy?", "Yes. The selection changes, so call (619) 626-6548 if you're after something specific.")]),
 dict(slug="tobacco-cigars", name="Tobacco & cigars", icon="cigar", brands=["Cohiba","Montecristo","Romeo y Julieta","Partagás","Macanudo","Oliva","My Father","Nub","Rocky Patel","Gurkha"], brands2=["Marlboro","Parliament","American Spirit","Capri"], tile="Premium cigars from the humidor, plus cigarettes.",
  title="Cigars & Tobacco in Chula Vista, Open 24/7 | 573 H St",
  desc="Cohiba, Montecristo, Oliva and more from our humidor, plus cigarettes and rolling tobacco. 573 H St, Chula Vista, open 24 hours. 21+ with ID.",
  h1="Cigars and tobacco on H Street.",
  intro="One cigar for tonight, or the pouch of rolling tobacco you ran out of. Come in, point at it, and get on with your evening.",
  sections=[
   ("What we carry", ["Premium cigars from our humidor, sold as singles", "Cigarettes from the major brands", "Cigarillos", "Pipe tobacco", "Rolling tobacco", "Lighters and torches"]),
   ("Picking a cigar", "Size is the simplest place to start: a shorter, thinner cigar is a shorter smoke. Then tell us whether you like it mild or full. If you already have a favorite, give us the name and we'll check for it or something close."),
   ("Keeping it fresh", "Cigars dry out in open air. If you aren't smoking it the same day, keep it sealed and out of the sun, and don't leave it in a hot car."),
  ],
  faqs=[("Do you have a humidor?", "Yes. Our premium cigars are kept in a humidor so they don’t dry out."),
        ("Do you sell single cigars?", "Yes. You don't need to buy a box."),
        ("How old do I have to be?", "21 or older, with a valid ID. We check at the counter.")]),
 dict(slug="glass", name="Glass & rigs", icon="glass", img=("glass","Beakers and zong water pipes above a case of grinders and trays at the Chula Vista shop"), tile="Hand pipes, water pipes, dab rigs and spare parts.",
  title="Glass Pipes, Bongs & Dab Rigs in Chula Vista | Open 24 Hours",
  desc="Hand pipes, water pipes, bongs, dab rigs and replacement glass in Chula Vista. See it in person at 573 H St, open 24 hours. 21+.",
  h1="Glass pipes, bongs and dab rigs you can see in person.",
  intro="Photos hide thin glass and wobbly bases. Pick a piece up here, check the weight, and decide with it in your hand.",
  sections=[
   ("What we carry", ["Hand pipes", "Water pipes and bongs", "Dab rigs", "Replacement pieces", "Grinders and trays"]),
   ("Replacing a bowl or downstem", "Joints come in a few sizes, most often 10, 14 and 18 mm, and they're either male or female. The easy way to get it right is to bring the broken part or the whole piece. A photo with a coin next to the joint helps too."),
   ("What to look for", "Check that the base sits flat, the joint feels snug without forcing it, and the glass is even around the neck. A beaker base is harder to tip over than a straight tube."),
  ],
  faqs=[("Do you sell replacement pieces?", "Yes. Bring the old part so we can check the joint size against what’s here."),
        ("Can I look before I buy?", "Yes. Ask and we'll take a piece out of the case.")]),
 dict(slug="hookah", name="Hookah", icon="hookah", tile="Hookahs, coals, hoses, bowls and shisha.",
  title="Hookah Supplies in Chula Vista, Open Late | 573 H St",
  desc="Hookahs, coals, hoses, bowls and shisha in Chula Vista. Open 24 hours at 573 H St for the coals you forgot. 21+ with valid ID.",
  h1="Hookah supplies, even after midnight.",
  intro="The coals always run out when everyone has just sat down. We're open.",
  sections=[
   ("What we carry", ["Complete hookahs", "Coals", "Hoses", "Bowls and accessories", "Shisha"]),
   ("Quick-light or natural coals?", "Quick-light coals start with a lighter and are ready in a couple of minutes. Natural coconut coals need a burner and about ten minutes, but burn longer with less taste of their own."),
   ("Use it safely", "Burning coals give off carbon monoxide. Use a hookah outdoors or somewhere with real airflow, never in a closed room or a car, and let used coals go fully cold in something that won't burn."),
  ],
  faqs=[("Do you sell just the coals?", "Yes, and hoses and bowls on their own too."),
        ("Are you a hookah lounge?", "No. We sell the supplies to take with you.")]),
 dict(slug="rolling-papers", name="Papers, cones & wraps", icon="paper", img=("papers","Grinders, RAW rolling trays, lighters and ashtrays in the display case"), brands=["RAW","OCB","Elements","Zig-Zag"], tile="RAW, OCB, Elements and Zig-Zag, plus trays and grinders.",
  title="Rolling Papers, Cones & Grinders in Chula Vista | Open 24 Hours",
  desc="RAW, OCB, Elements and Zig-Zag papers and cones, plus trays, grinders and storage at 573 H St, Chula Vista. Open 24 hours. 21+ with ID.",
  h1="Rolling papers, cones and everything on the tray.",
  intro="The small stuff you only notice when it's gone. In and out in a couple of minutes.",
  sections=[
   ("What we carry", ["Rolling papers", "Empty cones", "Wraps", "Trays, grinders and storage", "Lighters"]),
   ("Which size do I need?", "1¼ is the everyday size. King size is longer and holds more. If you'd rather not roll, empty cones come already shaped, so you just fill and twist."),
   ("Hemp, rice or wood pulp?", "Hemp has a little texture and grips well, so it's the easy one to learn on. Rice is thinner and burns slowly. Wood pulp is the classic and the simplest to handle."),
  ],
  faqs=[("Are the cones empty?", "Yes. They're empty paper cones, ready to fill."),
        ("Do you sell grinders?", "Yes, along with trays and storage.")]),
 dict(slug="cbd", name="CBD", icon="leaf", tile="Read the label in person, then decide.",
  title="CBD in Chula Vista, Open 24 Hours | Chula Vista Smoke & Market",
  desc="CBD at 573 H St, Chula Vista. Read the label in person and ask questions at the counter, 24 hours a day. 21+ with valid ID.",
  h1="CBD in Chula Vista, with time to read the label.",
  intro="Pick up the package, turn it over, and ask us anything that isn't clear.",
  sections=[
   ("What to check on any CBD label", ["How much CBD is in the whole package, and in one serving", "The full ingredient list", "A batch or lot number", "A link or QR code to an outside lab result"]),
   ("What we won't tell you", "We won't promise that CBD treats or cures anything. If you take medication, are pregnant or have a health condition, ask your doctor or pharmacist first."),
   ("Check before you come", "This shelf changes. Call and we'll read you what's on it."),
  ],
  faqs=[("Can you recommend CBD for a medical problem?", "No. That's a question for a doctor or pharmacist. We can show you what's on the label."),]),
 dict(slug="mushroom-chocolates", name="Mushroom chocolates", icon="shroom", tile="Rize and Kali Kaps, on the shelf at every hour.",
  brands=["Rize","Kali Kaps"],
  title="Mushroom Chocolates in Chula Vista | Open 24/7 on H Street",
  desc="Rize and Kali Kaps mushroom chocolates at 573 H St, Chula Vista. Open 24 hours. Call (619) 626-6548 to check today's flavors. 21+ with ID.",
  h1="Mushroom chocolates in Chula Vista.",
  intro="We carry Rize bars and Kali Kaps on H Street, and you can walk in for them at noon or at 4 am. Call first if you're after one flavor.",
  sections=[
   ("What we carry", ["Rize mushroom chocolate bars", "Kali Kaps mushroom chocolate", "Mushroom gummies from Rize and Road Trip"]),
   ("Flavors and sizes", "These sell through and come back in different flavors, so a list here would be wrong by next week. Call (619) 626-6548 and we'll read you what's on the shelf right now."),
   ("Read the package first", "Mushroom products vary a lot from brand to brand. Check the ingredient list and the serving size before you buy, don't drive after eating one, and don't mix it with alcohol. Skip it if you're pregnant, and ask a doctor or pharmacist if you take medication. Keep it well away from kids and pets, because it looks like ordinary candy."),
  ],
  faqs=[("Where can I buy mushroom chocolates in Chula Vista?", "At Chula Vista Smoke & Market, 573 H St, across from Chula Vista Center. We're open 24 hours a day."),
        ("Do you carry Rize bars?", "Yes. Flavors rotate, so call to check today's."),
        ("Do I need ID?", "Yes. You must be 21 or older with a valid ID.")]),
 dict(slug="mushroom-gummies", name="Mushroom gummies", icon="shroom", tile="Road Trip and Rize, in sealed, labeled pouches.",
  brands=["Road Trip","Rize"],
  title="Road Trip & Rize Mushroom Gummies in Chula Vista | Open 24/7",
  desc="Road Trip and Rize mushroom gummies at 573 H St, Chula Vista, open 24 hours. Call (619) 626-6548 for today's flavors. 21+ with valid ID.",
  h1="Road Trip and Rize mushroom gummies.",
  intro="Both brands, one counter, open all night. Ask what came in this week.",
  sections=[
   ("What we carry", ["Road Trip mushroom gummies", "Rize mushroom gummies", "Mushroom chocolates from Rize and Kali Kaps"]),
   ("Gummies or chocolate?", "Mostly a matter of taste. Gummies are already in separate pieces and hold up better in a warm car. A chocolate bar has to be broken along its squares."),
   ("Read the package first", "Check the ingredients and the serving size on the pouch before you buy. Don't drive after eating one or mix it with alcohol. Skip it if you're pregnant, and ask a doctor or pharmacist if you take medication. Store it where kids and pets can't reach it."),
  ],
  faqs=[("Do you have Road Trip gummies in stock?", "We carry them, and flavors rotate. Call (619) 626-6548 and we'll check before you drive over."),
        ("Can I get mushroom gummies late at night?", "Yes. We're open 24 hours, every day."),
        ("Do I need ID?", "Yes. You must be 21 or older with a valid ID.")]),
 dict(slug="honey-packs", name="Honey packs", icon="honey", tile="Singles and multipacks at the counter.",
  title="Honey Packs in Chula Vista, Open 24 Hours | 573 H St",
  desc="Honey packs in singles and multipacks at 573 H St, Chula Vista. Open 24 hours. Important safety information before you buy. 21+ with valid ID.",
  h1="Honey packs in Chula Vista.",
  intro="Singles and multipacks at the counter, 24 hours a day. Please read the safety note below before you buy any brand, from us or anyone else.",
  sections=[
   ("What we carry", ["Single packs", "Multipacks"]),
   ("Important safety information", "The FDA has found prescription erectile dysfunction drugs, sildenafil and tadalafil, in some honey products that didn't list them on the label. With nitrates, such as nitroglycerin for chest pain, those drugs can drop your blood pressure to a dangerous level. If you take nitrates, blood pressure medicine or have a heart condition, don't use honey packs without asking your doctor or pharmacist."),
   ("If something feels wrong", "For chest pain, fainting or an erection lasting more than four hours, call 911 or go to an emergency room. Tell them you took a honey pack, and bring the wrapper."),
  ],
  faqs=[("Which brands do you have?", "It changes. Call (619) 626-6548 and we'll tell you what's at the counter."),
        ("Do I need ID?", "Yes. You must be 21 or older with a valid ID.")]),
 dict(slug="lottery", name="California Lottery", icon="ticket", tile="Scratchers, draw games and ticket checks.",
  title="California Lottery in Chula Vista: Scratchers & Powerball",
  desc="Scratchers, Powerball, Mega Millions and ticket checks at 573 H St, Chula Vista. Store open 24 hours. Must be 18+ to play. Play responsibly.",
  h1="California Lottery on H Street.",
  intro="Scratchers with your snacks, or tonight's draw on the way home.",
  sections=[
   ("What we carry", ["Scratchers", "Powerball and Mega Millions", "Other California draw games", "Ticket checks at the counter"]),
   ("When you can play", "Scratchers are here whenever we are, which is always. Draw game tickets follow the California Lottery's own sales hours, so don't leave it to the last minute before a draw."),
   ("Play responsibly", "You must be 18 or older to play. If it has stopped being fun, call 1-800-GAMBLER for free, confidential help."),
  ],
  faqs=[("Can you check my ticket?", "Yes. Bring it to the counter."),
        ("Can I buy Scratchers late at night?", "Yes. The store is open 24 hours.")]),
 dict(slug="near-gaylord-pacific", name="Near Gaylord Pacific", icon="nav", hide=True, tile="",
  title="24-Hour Smoke Shop Near Gaylord Pacific, Chula Vista",
  desc="Staying at the Chula Vista bayfront? We're a 24-hour smoke shop and market at 573 H St with vapes, cigars, snacks and drinks. (619) 626-6548.",
  h1="Staying at the bayfront? We're open.",
  intro="Hotel shops close and minibars add up. Our smoke shop and market on H Street is open whenever your conference, concert or pool day ends.",
  sections=[
   ("What guests usually need", ["Vape pods, batteries and chargers", "Cigars, cigarettes and lighters", "Iced coffee, water and energy drinks", "Snacks and the groceries you didn't pack"]),
   ("Getting here", "From the marina, head inland to H Street and keep going until you reach number 573, across from Chula Vista Center. Set your map or rideshare to 573 H St, Chula Vista, CA 91910."),
   ("Visiting from out of town", "A passport or an out-of-state driver's license works as ID for anyone 21 or older. Check your hotel's smoking and vaping rules before you light up."),
  ],
  faqs=[("Is there a smoke shop near Gaylord Pacific open 24 hours?", "Yes. Chula Vista Smoke & Market at 573 H St never closes."),
        ("Do you deliver?", "Snacks, drinks and essentials are on DoorDash and Uber Eats.")]),
 dict(slug="near-san-ysidro-border", name="Near the San Ysidro border", icon="nav", hide=True, tile="",
  title="24-Hour Smoke Shop Near the San Ysidro Border | Chula Vista",
  desc="Just crossed at San Ysidro or Otay Mesa? We're a 24-hour smoke shop and market off I-5 at 573 H St, Chula Vista. Call (619) 626-6548. 21+.",
  h1="Just crossed the border? We're open.",
  intro="Hours in line, phone dying, nothing to drink. We're a straight shot up I-5 from San Ysidro, and it doesn't matter what time you got through.",
  sections=[
   ("From the San Ysidro crossing", "By car, take I-5 north to the H Street exit in Chula Vista and head east on H Street to number 573. With light traffic it's usually 10 to 15 minutes. If you walked across, the Blue Line trolley starts right at the border. Ride it north to H Street station, then go east on H Street."),
   ("From the Otay Mesa crossing", "Take SR-905 west, then I-805 north to the H Street exit, and head west on H Street to number 573. We're across from Chula Vista Center."),
   ("Good first stop for", ["Iced coffee, water and energy drinks", "Snacks and groceries for the rest of the drive", "Vapes, pods and coils", "Cigars, cigarettes and papers", "California Lottery"]),
   ("Heading south? Leave the vape here", "Mexico bans bringing in vapes and e-cigarettes, and travelers can lose the device and be fined. Don't pack one for Tijuana, Rosarito or Ensenada. Pick yours up on the way back instead. Tobacco has its own customs limits in both directions, so check the rules before you cross."),
  ],
  faqs=[("What's a smoke shop near the San Ysidro border that's open 24 hours?", "Chula Vista Smoke & Market at 573 H St, Chula Vista. Take I-5 north to H Street. We never close."),
        ("Can I get there by trolley from the border?", "Yes. Take the Blue Line from San Ysidro to H Street station, at 745 H St. We're on the same street at number 573."),
        ("Can I take a vape into Mexico?", "No. Mexico prohibits bringing vapes in, and travelers have been fined."),
        ("¿Hablan español? / Is there a Spanish page?", "Tenemos una página en español con dirección, horario y productos: chulavistasmoke.com/es/")]),
 dict(slug="national-city", name="For National City", icon="nav", hide=True, tile="",
  title="24-Hour Smoke Shop & Vape Shop Near National City, CA",
  desc="A 24-hour smoke shop, vape shop and market minutes from National City at 573 H St, Chula Vista. Take I-5 or I-805 to H Street. (619) 626-6548.",
  h1="National City's late-night smoke shop is one town over.",
  intro="Getting off a late shift, or everything near you already locked up? We're the next city south, and we don't have a closing time.",
  sections=[
   ("The quick way here", "From the west side, hop on I-5 south to H Street and head east. From Plaza Bonita or the east side, take I-805 south to H Street and head west. Staying off the freeway? National City Boulevard turns into Broadway when you enter Chula Vista. Follow it to H Street, and we're close to that corner."),
   ("By trolley", "The Blue Line runs from the 8th Street and 24th Street stations straight to H Street. Check the last train home before a late trip."),
   ("Worth the drive for", ["Pods and coils for Geekvape, Vaporesso and SMOK devices", "Cigars kept in a humidor", "Water pipes, dab rigs and replacement pieces", "Road Trip and Rize mushroom gummies", "A market with iced coffee, snacks and Lottery"]),
   ("Save yourself a trip", "Tell us what you need at (619) 626-6548 and we'll look before you leave the house."),
  ],
  faqs=[("Is there a 24-hour smoke shop near National City?", "Yes. Chula Vista Smoke & Market is just south of National City at 573 H St, Chula Vista, and it's open 24 hours."),
        ("How do I get there without the freeway?", "Take National City Boulevard south. It becomes Broadway in Chula Vista. Then turn at H Street."),
        ("Do you deliver to National City?", "Snacks, drinks and essentials are on DoorDash and Uber Eats. Enter your address in either app to see if it's covered.")]),
 dict(slug="eastlake-otay-ranch", name="For Eastlake & Otay Ranch", icon="nav", hide=True, tile="",
  title="24-Hour Smoke Shop for Eastlake & Otay Ranch, Chula Vista",
  desc="Live in Eastlake, Otay Ranch or Rolling Hills? H Street runs straight to our 24-hour smoke shop and market at 573 H St. Call (619) 626-6548.",
  h1="East side, one street, open all night.",
  intro="From Eastlake and Otay Ranch there's no trick to it: get to H Street and keep going west. We're across from Chula Vista Center, and always open.",
  sections=[
   ("Straight down H Street", "East H Street crosses under I-805 and becomes H Street. Stay on it to number 573. From Otay Ranch, Olympic Parkway to I-805 north and the H Street exit works too."),
   ("Make it one stop", ["Vape devices, pods and coils", "Glass, papers and grinders", "Humidor cigars for the weekend", "Mushroom chocolates and gummies", "Snacks, iced coffee and groceries"]),
   ("Call before the longer drive", "It's a drive across town, so make it count. Call (619) 626-6548 with the brand or part you need, and we'll check for you."),
  ],
  faqs=[("Is there a smoke shop open late near Eastlake?", "Our shop at 573 H St, Chula Vista is open 24 hours. Take H Street west from Eastlake."),
        ("Do you carry coils for my device?", "We carry pods and coils for Geekvape, Vaporesso, SMOK, Uwell, Voopoo, Lost Vape and Aspire. Call with the model and we'll check.")]),
 dict(slug="international-candy", name="International candy", icon="honey", hide=True, grp="shelf", tile="Imported sweets and snacks that rotate.",
  title="International Candy & Snacks in Chula Vista | Open 24 Hours",
  desc="International candy and imported snacks at 573 H St, Chula Vista. The shelf changes often and we're open 24 hours. Call (619) 626-6548 to check.",
  h1="International candy, any hour.",
  intro="The fun shelf. We mix imported candy and snacks in with the usual bars and bags, and it changes as new boxes come in.",
  sections=[("How it works", "There's no fixed list. We put out what we can get, and when it's gone something else takes its place. If you're hunting one certain candy, call (619) 626-6548 and we'll go look."),
   ("Good for", ["Trying something you haven't seen before", "Care packages and party bags", "A sweet fix after the mall or a movie", "Settling an argument about which country does gummies best"]),
   ("Check the label", "Imported candy may list ingredients in another language or by another name. If you have a food allergy, ask us to help you find the ingredient panel, and skip it if you can't be sure."),],
  faqs=[("Where can I buy international candy in Chula Vista?", "At Chula Vista Smoke & Market, 573 H St, across from Chula Vista Center. We're open 24 hours."), ("Do I need to be 21 to buy candy?", "Candy and snacks aren't age-restricted.")]),
 dict(slug="energy-drinks-iced-coffee", name="Energy drinks & iced coffee", icon="drink", hide=True, grp="shelf", tile="Cold caffeine at every hour.",
  title="Energy Drinks & Iced Coffee in Chula Vista, Open 24 Hours",
  desc="Cold energy drinks, bottled iced coffee, sodas and water at 573 H St, Chula Vista. Open 24 hours for night shifts, early shifts and long drives.",
  h1="Cold caffeine, 24 hours a day.",
  intro="For the 4 am clock-in, the drive back from Tijuana, or the paper due at 8.",
  sections=[("In the coolers", ["Energy drinks", "Iced coffee, bottled and canned", "Sodas and teas", "Sports drinks and water"]),
   ("How much is too much?", "For most healthy adults, the FDA points to about 400 mg of caffeine a day as an amount that isn't generally linked to problems. Some large energy drinks hold half of that or more in one can, so check the number on the back. If you're pregnant, have a heart condition or take medication, ask your doctor what's right for you."),
   ("Tired at the wheel?", "Caffeine helps for a while, but it doesn't replace sleep. If you're nodding off, pull over somewhere safe and rest."),],
  faqs=[("Where can I get an energy drink at night in Chula Vista?", "Our coolers at 573 H St are open 24 hours a day."), ("Do you have hot coffee?", "Our coffee is bottled and canned, cold from the cooler.")]),
 dict(slug="snack-delivery", name="Snack delivery", icon="nav", hide=True, grp="shelf", tile="DoorDash and Uber Eats.",
  title="Late-Night Snack & Drink Delivery in Chula Vista",
  desc="Snacks, cold drinks and essentials delivered in Chula Vista through DoorDash and Uber Eats from Chula Vista Smoke & Market, 573 H St.",
  h1="Snacks and drinks, delivered.",
  intro="Movie's on, couch is comfortable, chips are gone. Find us on DoorDash or Uber Eats.",
  sections=[("How to order", ["Open DoorDash or Uber Eats", "Enter your address", "Search for Chula Vista Smoke & Market", "Add your snacks and drinks and check out"]),
   ("Where it reaches", "The apps decide the delivery area, and it can change with the time of day and how many drivers are out. Your address in the app gives you the real answer, along with the fee."),
   ("Not finding it in the app?", "The online menu is smaller than the store. Call (619) 626-6548 to ask about an item, or come by. We're open 24 hours."),],
  faqs=[("Who delivers snacks late at night in Chula Vista?", "We're on DoorDash and Uber Eats. Late-night availability depends on drivers, so check the app."), ("Do you take delivery orders by phone?", "No. Delivery orders go through the apps. You can call us to check stock.")]),
 dict(slug="vape-coils-pods", name="Vape coils & pods", icon="vape", hide=True, grp="shelf", tile="Replacement parts by brand.",
  brands=["Geekvape","Vaporesso","SMOK","Uwell (Caliburn)","Voopoo","Lost Vape","Aspire"],
  title="Vape Coils & Replacement Pods in Chula Vista | Open 24/7",
  desc="Replacement coils and pods for SMOK, Geekvape, Vaporesso, Uwell, Voopoo and more at 573 H St, Chula Vista, open 24 hours. (619) 626-6548. 21+.",
  h1="Vape coils and pods, day or night.",
  intro="Your device is fine. It's the two-inch part inside it that quit. Bring it in and we'll match it.",
  sections=[("How to find your coil", ["Look for the brand and model on the device or its box", "Take out the old coil and read the print on its side", "Note the resistance, a number followed by the ohm sign", "Bring the old one, or send yourself a photo of it"]),
   ("Pod or coil?", "On some devices you swap the whole pod, with the coil built in. On others the pod stays and only the coil pulls out of the bottom. If you're not sure, don't force it. Bring the device and we'll show you."),
   ("Match the resistance to the wattage", "The usual range is printed on the coil. Going over it burns the cotton fast. Start low and work up."),],
  faqs=[("Will any coil fit my vape?", "No. Coils are made for certain devices and tanks, even within one brand."), ("Which brands do you carry coils for?", "Geekvape, Vaporesso, SMOK, Uwell, Voopoo, Lost Vape and Aspire. Call (619) 626-6548 with your model.")]),
 dict(slug="why-does-my-vape-taste-burnt", name="Why your vape tastes burnt", icon="vape", hide=True, grp="guide", tile="",
  title="Why Does My Vape Taste Burnt? 5 Causes and Easy Fixes",
  desc="A burnt taste usually means a dry or worn-out coil. How to tell which, what to try first, and how to prime a new coil so it lasts longer.",
  h1="Why does my vape taste burnt?",
  intro="Almost always, the cotton inside the coil got hot while it was dry. Stop using it first, then work down this list.",
  sections=[("The usual causes", ["The coil is old. Once the cotton is scorched, the taste stays", "The pod or tank is low, so the cotton can't soak up liquid", "A new coil was used before it had time to soak", "The wattage is set above the range printed on the coil", "Back-to-back puffs didn't give the cotton time to refill"]),
   ("Try this first", "Check the liquid level and fill it if it's low. Drop the wattage to the bottom of the coil's range. Let it sit for five to ten minutes, then test it. Still burnt? The coil is done, and it needs replacing."),
   ("How to prime a new coil", "Put a few drops of liquid on the exposed cotton. Install the coil, fill the tank or pod, and let it stand for ten minutes. Start at low wattage for the first few puffs."),
   ("When it isn't the coil", "Stop using a device that gets hot in your hand, has a damaged battery wrap, or is swollen or hissing. Don't charge it. That's a battery problem, and batteries can catch fire."),],
  faqs=[("Can you fix a burnt coil?", "No. You can't clean scorched cotton. Replace the coil or pod."), ("How long should a coil last?", "It varies a lot with use, wattage and liquid. A muted or burnt taste is a better signal than the calendar.")]),
 dict(slug="glass-joint-size-guide", name="Glass joint size guide", icon="glass", hide=True, grp="guide", tile="",
  title="Glass Joint Sizes: How to Tell 10mm, 14mm and 18mm Apart",
  desc="Find your bong or rig's joint size at home with a battery and a dime. Covers 10, 14 and 18 mm, male and female joints, and what to bring in.",
  h1="Which glass joint size do you have?",
  intro="You broke a bowl, and now you need the right one. You can work it out in a minute with things from a kitchen drawer.",
  sections=[("Measure with what you have", ["10 mm: the opening is about as wide as a AAA battery", "14 mm: about as wide as a AA battery", "18 mm: about as wide as a dime"]),
   ("Male or female?", "If the joint on your piece slides into the bowl, it's male, and you need a female bowl. If the bowl drops down into the piece, your piece is female, and you need a male bowl. Most water pipes have a female joint."),
   ("Don't forget the angle", "Rigs often use 90 degree joints, which point straight up. Beakers often use 45 degree joints, which lean. A nail or banger made for the wrong angle will sit crooked."),
   ("Between sizes?", "An adapter can connect two sizes or flip male to female. Bring in the piece or the broken part and we'll check it against what we have."),],
  faqs=[("What's the most common bowl size?", "14 mm is very common, and larger pieces often use 18 mm. Measure before you buy."), ("Can I use a 14 mm bowl in an 18 mm joint?", "Not on its own. You'd need an adapter.")]),
 dict(slug="rolling-paper-size-guide", name="Rolling paper size guide", icon="paper", hide=True, grp="guide", tile="",
  title="Rolling Paper Sizes Explained: Single Wide, 1¼ and King Size",
  desc="What single wide, 1¼, 1½ and king size rolling papers mean, how hemp, rice and wood pulp differ, and which to pick if you're still learning.",
  h1="Rolling paper sizes, explained.",
  intro="The numbers on the pack don't mean much until someone tells you. Here's the short version.",
  sections=[("The sizes", ["Single wide: small and narrow, about 70 mm long", "1¼: close to the same length but wider, and the everyday pick", "1½: wider again, for a thicker roll", "King size: about 100 to 110 mm long, in slim or full width"]),
   ("The materials", "Hemp paper has some grip, which helps beginners. Rice paper is thin and slow burning but harder to handle, especially with damp fingers. Wood pulp is the classic white paper, sturdy and easy to roll."),
   ("If you're learning", "Start with 1¼ hemp papers, a tray to catch what falls and a small filter tip to give you something to roll around. Or skip the lesson and buy empty cones."),
   ("Store them right", "Humid air makes papers curl and stick. Keep the pack closed, flat and dry, and out of the car in summer."),],
  faqs=[("Is 1¼ paper longer than single wide?", "Only a little. The main difference is width."), ("Which paper brands do you carry?", "RAW, OCB, Elements and Zig-Zag, at 573 H St in Chula Vista.")]),
 dict(slug="first-cigar-guide", name="First cigar guide", icon="cigar", hide=True, grp="guide", tile="",
  title="Buying Your First Cigar: Size, Strength, Cutting & Lighting",
  desc="How to choose a first cigar without guessing: what ring gauge means, mild vs full, and how to cut, light and store it. From a 24-hour Chula Vista shop.",
  h1="How to buy your first cigar.",
  intro="You don't need the vocabulary. You need to know how long you've got and how strong you want it.",
  sections=[("Pick a size", "Cigars are sold by length in inches and ring gauge, which is thickness in 64ths of an inch. So a 5 x 50 is five inches long and a bit over three quarters of an inch thick. Shorter means less time. A robusto, around that size, often takes 45 minutes or so."),
   ("Pick a strength", "Ask for mild or medium. Wrapper color isn't a reliable guide, since a dark wrapper can still be gentle. Eat something beforehand, because nicotine on an empty stomach can make you feel sick."),
   ("Cut and light", ["Cut just the cap, not deep into the body", "Hold the end above the flame, not in it", "Turn it slowly until the edge glows evenly", "Take a puff about once a minute, and don't inhale"]),
   ("Not smoking it today?", "Cigars like humidity around 65 to 70 percent. For a few days, a sealed bag with a small humidity pack works. We keep ours in a humidor."),
   ("Worth knowing", "Cigars aren't a safe alternative to cigarettes. The smoke carries nicotine and causes cancer, even if you don't inhale."),],
  faqs=[("What's a good mild brand to start with?", "Macanudo is widely known as a mild one. Tell us your budget and we'll show you what's in the humidor."), ("Do I need a special lighter?", "A butane torch or wooden matches are best. Fuel lighters can leave a taste.")]),
]

RELATED = {'market': ['international-candy', 'energy-drinks-iced-coffee', 'snack-delivery'], 'vape-shop': ['vape-coils-pods', 'why-does-my-vape-taste-burnt'], 'vape-coils-pods': ['why-does-my-vape-taste-burnt', 'vape-shop'], 'why-does-my-vape-taste-burnt': ['vape-coils-pods', 'vape-shop'], 'glass': ['glass-joint-size-guide'], 'glass-joint-size-guide': ['glass'], 'rolling-papers': ['rolling-paper-size-guide'], 'rolling-paper-size-guide': ['rolling-papers'], 'tobacco-cigars': ['first-cigar-guide'], 'first-cigar-guide': ['tobacco-cigars'], 'international-candy': ['market', 'snack-delivery'], 'energy-drinks-iced-coffee': ['market', 'snack-delivery'], 'snack-delivery': ['market', 'international-candy'], 'near-san-ysidro-border': ['market', 'vape-shop'], 'near-gaylord-pacific': ['market', 'vape-shop', 'tobacco-cigars'], 'national-city': ['market', 'vape-shop', 'vape-coils-pods'], 'eastlake-otay-ranch': ['market', 'vape-shop', 'glass']}

HOME_FAQ = [
 ("Is there a smoke shop open 24 hours in Chula Vista?", "Yes. Chula Vista Smoke & Market is open 24 hours a day, every day, at 573 H St, Chula Vista, CA 91910."),
 ("Is there a smoke shop near the border or National City?", "Yes. We’re a short drive north of the San Ysidro crossing on I-5 and just south of National City. Take the H Street exit. The Blue Line trolley also stops at H Street."),
 ("Is there a 24-hour convenience store in Chula Vista?", "That’s us too. We carry cold drinks, iced coffee, energy drinks, chips, candy and groceries around the clock."),
 ("Where exactly are you?", "On H Street, across from the Chula Vista Center mall. The H Street trolley station on the Blue Line is on the same street, at 745 H St."),
 ("Can I call to check if you have something?", "Please do. Call (619) 626-6548 at any hour. Shelves change often, and we'd rather check than have you drive over for nothing."),
 ("Do I need ID?", "Yes. You must be 21 or older with a valid ID for tobacco, vapes and other age-restricted products."),
 ("Do you deliver?", "Snacks, drinks and everyday essentials are on DoorDash and Uber Eats. Check either app for your address."),
 ("Do you sell lottery tickets?", "Yes. We have California Lottery Scratchers and draw games, and we can check your tickets."),
]

CSS = (ROOT / "style.css")

def rel(preview, depth, slug=""):
    """link to a page"""
    if preview:
        up = "../" * depth
        return f"{up}{slug + '/' if slug else ''}index.html"
    return ("../" * depth + (slug + "/" if slug else "")) or "./"

def asset(preview, depth, f):
    return "../" * depth + "assets/" + f

def store_ld():
    return {"@context": "https://schema.org", "@type": ["Store", "ConvenienceStore"], "@id": SITE + "/#store", "name": S["name"], "url": SITE + "/",
      "image": SITE + "/assets/share.jpg", "logo": SITE + "/assets/logo-512.png", "telephone": S["tel"],
      "description": "24-hour smoke shop and convenience store on H Street in Chula Vista, California, with vapes, glass, cigars, snacks, cold drinks and groceries.",
      "address": {"@type": "PostalAddress", "streetAddress": S["street"], "addressLocality": S["city"], "addressRegion": S["state"], "postalCode": S["zip"], "addressCountry": "US"},
      "geo": {"@type": "GeoCoordinates", "latitude": S["lat"], "longitude": S["lng"]},
      "openingHoursSpecification": {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"], "opens": "00:00", "closes": "23:59"},
      "hasMap": S["maps"], "sameAs": [S["instagram"], S["maps"]], "currenciesAccepted": "USD",
      "alternateName": ["Chula Vista Smoke and Market", "Chula Vista Smoke & Market LLC"],
      "contactPoint": {"@type": "ContactPoint", "telephone": S["tel"], "contactType": "customer service", "areaServed": "Chula Vista, CA", "availableLanguage": "English"},
      "areaServed": [{"@type": "City", "name": n} for n in ("Chula Vista", "National City", "Bonita", "San Ysidro", "Imperial Beach", "San Diego")],
      "hasOfferCatalog": {"@type": "OfferCatalog", "name": "What we carry", "itemListElement": [{"@type": "OfferCatalog", "name": p["name"], "url": f"{SITE}/{p['slug']}/", "description": p["tile"]} for p in PAGES if not p.get("hide")]}}

def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}

def page_ld(slug, title, desc):
    return {"@context": "https://schema.org", "@type": "WebPage", "@id": f"{SITE}/{slug}/#page", "url": f"{SITE}/{slug}/", "name": title, "description": desc, "inLanguage": "en-US", "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#store"}}

def faq_html(items):
    return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in items)

def call(cls="btn line", text=None):
    return f'<a class="{cls}" href="tel:{S["tel"]}">{icon("phone")}<span>{text or "Call " + S["phone"]}</span></a>'

def go(cls="btn gold", text="Directions"):
    return f'<a class="{cls}" href="{E(S["directions"])}" rel="noopener">{icon("nav")}<span>{text}</span></a>'

def shell(P, depth, slug, title, desc, body, ld):
    url = SITE + ("/" + slug + "/" if slug else "/")
    a = lambda f: asset(P, depth, f)
    L = lambda s="": rel(P, depth, s)
    navs = [("", "Home"), ("market", "24/7 Market"), ("vape-shop", "Vapes"), ("glass", "Glass"), ("tobacco-cigars", "Cigars"), ("mushroom-chocolates", "Mushrooms"), ("lottery", "Lottery"), ("events", "Events"), ("visit", "Visit")]
    nav = "".join(f'<a href="{L(s)}"{" aria-current=page" if s == slug else ""}>{n}</a>' for s, n in navs[1:])
    foot = "".join(f'<a href="{L(p["slug"])}">{E(p["name"])}</a>' for p in PAGES if not p.get("hide"))
    area = "".join(f'<a href="{L(p["slug"])}">{E(p["name"])}</a>' for p in PAGES if p.get("hide") and not p.get("grp")) + f'<a href="{L("es")}" lang="es" hreflang="es">Español</a>'
    shelf = "".join(f'<a href="{L(p["slug"])}">{E(p["name"])}</a>' for p in PAGES if p.get("grp") == "shelf")
    guides = "".join(f'<a href="{L(p["slug"])}">{E(p["name"])}</a>' for p in PAGES if p.get("grp") == "guide")
    foot += shelf + f'<a href="{L("events")}">Local events</a><a href="{L("about")}">About us</a><a href="{L("privacy")}">Privacy and terms</a>'
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    robots = '<meta name="robots" content="noindex">' if (P or not LIVE) else '<meta name="robots" content="index,follow,max-image-preview:large">'
    alt = f'<link rel="alternate" hreflang="en" href="{SITE}/"><link rel="alternate" hreflang="es" href="{SITE}/es/"><link rel="alternate" hreflang="x-default" href="{SITE}/">\n' if slug in ("", "es") else ""
    for q in ES:
        if slug in (q["en"], "es/" + q["slug"]):
            alt = f'<link rel="alternate" hreflang="en" href="{SITE}/{q["en"]}/"><link rel="alternate" hreflang="es" href="{SITE}/es/{q["slug"]}/"><link rel="alternate" hreflang="x-default" href="{SITE}/{q["en"]}/">\n'
    canon = "" if slug == "404" else f'<link rel="canonical" href="{url}">'
    search = '<meta name="claude:search" content="Preview of a new website for a 24-hour smoke shop and corner market in Chula Vista. Dark purple design with pages for each product category, a visit page, and call and directions buttons.">' if P and not slug else ""
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)}</title>{search}
<meta name="description" content="{E(desc)}">
{robots}
{canon}
<meta property="og:type" content="website"><meta property="og:site_name" content="{E(S["name"])}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/share.jpg">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#09050d">
<link rel="icon" href="{a("icon-192.png")}"><link rel="apple-touch-icon" href="{a("icon-192.png")}">
<link rel="preload" href="{a("bricolage.woff2")}" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{a("style.css")}">
{alt}<link rel="alternate" type="text/plain" title="llms.txt" href="{"../" * depth}llms.txt">
{lds}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<p class="bar">Open 24 hours <i></i> 573 H St, Chula Vista <i></i> 21+ only</p>
<header class="top"><div class="wrap">
<a class="brand" href="{L()}"><img src="{a("logo-192.webp")}" width="72" height="72" alt=""><span><b>Chula Vista</b><small>Smoke + Market</small></span></a>
<nav aria-label="Main">{nav}</nav>
<div class="acts">{call("btn line sm")}{go("btn gold sm")}</div>
</div></header>
<main id="main">
{body}
</main>
<footer><div class="wrap cols">
<div><p class="fbrand">Chula Vista<br>Smoke + Market</p><p>A 24-hour smoke shop and corner market on H Street, across from Chula Vista Center.</p></div>
<div><h2>Shop</h2>{foot}</div>
<div><h2>South Bay</h2>{area}<h2 class="gap">Guides</h2>{guides}</div>
<div><h2>Contact</h2><p>573 H St<br>Chula Vista, CA 91910</p><p>Open 24 hours, every day</p><a href="tel:{S["tel"]}">{S["phone"]}</a><a href="{L("visit")}">Contact and directions</a><a href="{S["instagram"]}" rel="noopener">Instagram</a></div>
</div><div class="wrap legal"><span>© 2026 {E(S["name"])}</span><span>21+ with valid ID for age-restricted products</span></div></footer>
<div class="dock">{call("btn line", "Call")}{go("btn gold")}</div>
<div class="gate" id="gate" role="dialog" aria-modal="true" aria-labelledby="gq" hidden><div>
<img src="{a("logo-192.webp")}" width="132" height="132" alt="">
<p class="gq" id="gq">Are you 21 or older?</p>
<p id="gt">We sell tobacco and related products. You must be of legal age to enter this site.</p>
<p class="gb" id="gb"><button class="btn solid" id="gy" type="button">Yes, I am 21+</button><button class="btn line" id="gn" type="button">No</button></p>
</div></div>
<script src="{a("site.js")}" defer></script>
</body></html>'''

def tiles(P, depth, skip=None):
    return "".join(f'<a class="tile" href="{rel(P, depth, p["slug"])}"><span class="ic">{icon(p["icon"], 22)}</span><h3>{E(p["name"])}</h3><p>{E(p["tile"])}</p><span class="more">Explore {icon("arrow", 14)}</span></a>'
                   for p in PAGES if p["slug"] != skip and not p.get("hide"))

def visit_cards():
    return f'''<div class="visit"><div class="spot"><h3>573 H St</h3><p class="big">Chula Vista, CA 91910</p><p>Across from Chula Vista Center</p>
<dl><div><dt>Every day</dt><dd>Open 24 hours</dd></div><div><dt>Phone</dt><dd><a href="tel:{S["tel"]}">{S["phone"]}</a></dd></div></dl>
<p class="row">{go("btn solid", "Get directions")}{call("btn line", "Call the shop")}</p></div>
<div class="side"><div class="card">{icon("id", 26)}<h3>Bring a valid ID.</h3><p>Age-restricted products are for guests 21 and older. We check ID at the counter.</p></div>
<div class="card">{icon("phone", 26)}<h3>Call ahead.</h3><p>After a certain cigar or device? Someone is at the counter at every hour, so call and we'll check the shelf.</p></div></div></div>'''

def home(P):
    a = lambda f: asset(P, 0, f)
    words = ["Cigars", "Vapes", "Glass", "Hookah", "Papers", "Mushrooms", "Iced coffee", "Snacks", "International candy", "Lotto", "Groceries"]
    strip = "".join(f"<span>{w}</span>" for w in words)
    feat = "".join(f'<a href="{rel(P, 0, s)}"><b>{t}</b><span>{d}</span>{icon("arrow")}</a>' for s, t, d in [
        ("glass", "Glass & rigs", "See it, hold it, then decide"), ("mushroom-chocolates", "Mushroom chocolates", "Rize and Kali Kaps"), ("mushroom-gummies", "Mushroom gummies", "Road Trip and Rize"), ("vape-shop", "Vapes", "Geekvape, Vaporesso, SMOK"), ("tobacco-cigars", "Humidor cigars", "Cohiba to Rocky Patel")])
    body = f'''<section class="hero"><div class="wrap">
<div><p class="kick">Chula Vista, CA</p><h1>Chula Vista’s 24-hour smoke shop <em>and market.</em></h1>
<p class="lead">Vapes, glass and humidor cigars on one side. Cold drinks, iced coffee, snacks, candy and groceries on the other. We’re at 573 H St, across from the mall, and we never close.</p>
<p class="row"><a class="btn solid" href="{rel(P, 0, "visit")}">Plan your stop {icon("arrow", 16)}</a>{call("btn line")}</p>
<p class="proof"><a href="{S["maps"]}" rel="noopener"><b>5.0</b> on Google from 109 reviews</a></p></div>
<div class="plate"><img src="{a("store.webp")}" width="1000" height="1200" alt="Inside Chula Vista Smoke and Market: glass on top of the display cases, vape shelves and a snack aisle under hexagon lights" fetchpriority="high"><p>573 H St. Open 24/7.</p></div>
</div></section>
<div class="strip" aria-hidden="true"><div>{strip}{strip}</div></div>
<section class="wrap feat"><div><p class="kick">Counter highlights</p><h2>What people come in for.</h2><p>The shelves that get asked about most.</p></div><div class="list">{feat}</div></section>
<section class="mkt"><div class="wrap"><div><p class="kick">The market side</p><h2>Hungry at 3 am? So is everybody.</h2><p class="lead">We’re a full convenience store too. Grab a cold drink, chips, something sweet or the groceries you forgot, at any hour.</p><p class="row"><a class="btn solid" href="{rel(P, 0, "market")}">See the market {icon("arrow", 16)}</a></p></div>
<ul>{"".join(f"<li>{x}</li>" for x in ["Cold sodas and water", "Energy drinks", "Iced coffee", "Chips and snacks", "International candy", "Groceries", "Lotto and Scratchers", "DoorDash and Uber Eats"])}</ul></div></section>
<section class="band" id="shop"><div class="wrap"><div class="head"><div><p class="kick">All categories</p><h2>Everything you actually came for.</h2></div><p>Shelves change, so call if you need something specific.</p></div><div class="tiles">{tiles(P, 0)}</div></div></section>
<section class="wrap story"><div class="seal"><img src="{a("logo-800.webp")}" width="800" height="800" alt="" loading="lazy"></div><div><p class="kick">The neighborhood promise</p><h2>Straight answers. Useful shelves. A quick stop.</h2>
<p>We built Chula Vista Smoke &amp; Market to be the kind of place we wanted in our own neighborhood. No scavenger hunts and no vague answers about what’s in stock.</p>
<p>Looking for one good cigar, a replacement bowl or a midnight snack? We’ll help you find it and get you back on your way.</p>
<ul class="stats"><li><b>24/7</b>Open all day, all night</li><li><b>21+</b>ID required</li><li><b>Local</b>Independent shop</li></ul></div></section>
<section class="wrap south"><div class="mid"><p class="kick">All over the South Bay</p><h2>However you’re getting here.</h2></div><div class="tiles">{"".join(f'<a class="tile" href="{rel(P, 0, u)}"><h3>{t}</h3><p>{d}</p><span class="more">{"Ver página" if u == "es" else "Directions"} {icon("arrow", 14)}</span></a>' for u, t, d in [
 ("near-san-ysidro-border", "Crossing the border", "I-5 north or the Blue Line trolley, at any hour."), ("national-city", "National City", "One town south, by freeway, trolley or Broadway."), ("eastlake-otay-ranch", "Eastlake and Otay Ranch", "Straight down H Street."), ("near-gaylord-pacific", "Bayfront and Gaylord Pacific", "For after the event lets out."), ("es", "En español", "Dirección, horario y productos.")])}</div></section>
<section class="band rev"><div class="wrap"><div class="head"><div><p class="kick">5.0 on Google</p><h2>What customers say.</h2></div><p><a href="{S["maps"]}" rel="noopener">Read all our Google reviews</a></p></div><div class="quotes"><blockquote>“Clean and welcoming shop with great selection right across the street from the mall.”<cite>J Cuts, Google review</cite></blockquote><blockquote>“Great place, great prices open late what more could u want?”<cite>Jesse L., Google review</cite></blockquote><blockquote>“Good prices. Good inventory too.”<cite>Savannah R., Google review</cite></blockquote></div></div></section>
<section class="wrap" id="visit"><div class="mid"><p class="kick">Plan your stop</p><h2>Close by is the point.</h2></div>{visit_cards()}</section>
<section class="wrap faq"><div><p class="kick">Good to know</p><h2>Quick answers.</h2></div><div>{faq_html(HOME_FAQ)}</div></section>'''
    return shell(P, 0, "", "24-Hour Smoke Shop & Convenience Store | Chula Vista, CA",
        "Open 24/7 at 573 H St, Chula Vista: smoke shop and convenience store with vapes, glass, cigars, snacks, cold drinks and groceries. (619) 626-6548.", body, [store_ld(), {"@context": "https://schema.org", "@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": S["name"], "publisher": {"@id": SITE + "/#store"}, "inLanguage": "en-US"}, faq_ld(HOME_FAQ)])

def crumbs_ld(slug, name):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": name, "item": f"{SITE}/{slug}/"}]}

def product(P, p):
    secs = ""
    for h, c in p["sections"]:
        inner = "<ul>" + "".join(f"<li>{E(x)}</li>" for x in c) + "</ul>" if isinstance(c, list) else f"<p>{E(c)}</p>"
        secs += f"<section><h2>{E(h)}</h2>{inner}</section>"
    rel_links = "".join(f'<li><a href="{rel(P, 1, q["slug"])}">{E(q["name"])}</a></li>' for r in RELATED.get(p["slug"], []) for q in PAGES if q["slug"] == r)
    if rel_links:
        secs += f"<section><h2>Keep reading</h2><ul>{rel_links}</ul></section>"
    if p.get("brands"):
        bl = lambda t, x: f"<section><h2>{t}</h2><p class='brands'>" + "".join(f"<span>{E(b)}</span>" for b in x) + "</p></section>"
        secs = bl("Cigar brands" if p.get("brands2") else "Brands we carry", p["brands"]) + (bl("Cigarettes", p["brands2"]) if p.get("brands2") else "") + secs
    if p.get("img"):
        secs = f'<img class="shot" src="{asset(P, 1, p["img"][0] + ".webp")}" alt="{E(p["img"][1])}" width="1100" height="960">' + secs
    body = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="{rel(P, 1)}">Home</a> / {E(p["name"])}</p><h1>{E(p["h1"])}</h1><p class="lead">{E(p["intro"])}</p><p class="row">{call("btn solid")}{go("btn line")}</p></div></section>
<div class="wrap prod"><div class="copy">{secs}<section class="faq1"><h2>Questions</h2>{faq_html(p["faqs"])}</section></div>
<aside class="card"><h2>Stop by</h2><p><b>573 H St</b><br>Chula Vista, CA 91910<br>Across from Chula Vista Center</p><p><b>Open 24 hours</b><br>Every day</p><p><a href="tel:{S["tel"]}">{S["phone"]}</a></p><p>21+ with valid ID for age-restricted products.</p></aside></div>
<section class="band"><div class="wrap"><h2 class="sm">More on the shelves</h2><div class="tiles">{tiles(P, 1, p["slug"])}</div></div></section>'''
    return shell(P, 1, p["slug"], p["title"], p["desc"], body, [store_ld(), crumbs_ld(p["slug"], p["name"]), page_ld(p["slug"], p["title"], p["desc"]), faq_ld(p["faqs"])])

def visit(P):
    body = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="{rel(P, 1)}">Home</a> / Visit</p><h1>Find us on H Street.</h1><p class="lead">573 H St, Chula Vista, CA 91910. Across from Chula Vista Center, open 24 hours every day.</p></div></section>
<section class="wrap flush">{visit_cards()}</section>
<div class="wrap prod wide"><div class="copy">
<section><h2>Coming from the mall</h2><p>We’re across H Street from Chula Vista Center. If you’re at the movies or finishing dinner, you’re already here.</p></section>
<section><h2>Coming by trolley</h2><p>Take the Blue Line to H Street station, at 745 H St. We’re on the same street, a few blocks away at number 573.</p></section>
<section><h2>Staying at the bayfront</h2><p>From Gaylord Pacific and the marina, head inland to H Street and look for number 573. We’re open whenever your event lets out. <a href="{rel(P, 1, "near-gaylord-pacific")}">More for bayfront guests</a>.</p></section>
<section><h2>From around the South Bay</h2><p>We’re the 24-hour stop for Eastlake, Otay Ranch, Bonita and National City too. If you’re making the drive for one thing, call {S["phone"]} first and we’ll make sure it’s here.</p></section>
</div></div>
<section class="wrap faq"><div><h2>Quick answers.</h2></div><div>{faq_html(HOME_FAQ[2:])}</div></section>'''
    return shell(P, 1, "visit", "Hours & Directions: 573 H St, Chula Vista | Open 24 Hours",
        "Find Chula Vista Smoke & Market at 573 H St, Chula Vista, CA 91910, across from Chula Vista Center. Open 24 hours every day. Call (619) 626-6548.", body, [store_ld(), crumbs_ld("visit", "Visit")])

def about(P):
    body = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="{rel(P, 1)}">Home</a> / About us</p><h1>Your corner of H Street, all night.</h1><p class="lead">Chula Vista Smoke &amp; Market is an independent smoke shop and corner market at 573 H St, open 24 hours a day.</p></div></section>
<div class="wrap prod"><div class="copy"><img class="shot" src="{asset(P, 1, "store.webp")}" width="1000" height="1200" alt="Inside the Chula Vista shop, with glass, vape cases and the snack aisle">
<section><h2>Half smoke shop, half market</h2><p>One side is glass, vapes, papers, hookah and cigars from the humidor. The other is iced coffee, cold drinks, snacks, international candy, grocery basics and California Lottery. Plenty of stops need a bit of both.</p></section>
<section><h2>How we work</h2><p>We’ll tell you straight if we don’t have something or don’t know. We check ID for tobacco, vapes and other 21+ products every time.</p></section></div>
<aside class="card"><h2>Stop by</h2><p><b>573 H St</b><br>Chula Vista, CA 91910</p><p><b>Open 24 hours</b><br>Every day</p><p><a href="tel:{S["tel"]}">{S["phone"]}</a></p></aside></div>'''
    return shell(P, 1, "about", "About Us | Chula Vista Smoke & Market, 573 H St", "An independent 24-hour smoke shop and corner market at 573 H St, Chula Vista. Smoke shop on one side, cold drinks, snacks and groceries on the other.", body, [crumbs_ld("about", "About us")])

def privacy(P):
    body = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="{rel(P, 1)}">Home</a> / Privacy and terms</p><h1>Privacy and terms.</h1><p class="lead">Short version: this website doesn’t ask for your personal information.</p></div></section>
<div class="wrap prod"><div class="copy"><section><h2>What this site stores</h2><p>There are no accounts, forms or ads on this site. When you confirm you’re 21 or older, your own browser remembers that answer so it doesn’t ask again. You can erase it by clearing this site’s data in your browser.</p></section>
<section><h2>Visitor statistics</h2><p>We use Google Analytics to see how many people visit, which pages they read, roughly where they’re visiting from, and whether they tap the call or directions buttons. It uses cookies. We’ve turned its advertising features off, and we don’t use it to identify anyone. You can block it with your browser’s cookie settings or <a href="https://tools.google.com/dlpage/gaoptout" rel="noopener">Google’s opt-out add-on</a>. <a href="https://policies.google.com/technologies/partner-sites" rel="noopener">See how Google uses this data</a>.</p></section>
<section><h2>Our host</h2><p>The site runs on GitHub Pages. Like most web hosts, GitHub may record technical details such as your IP address for security. <a href="https://docs.github.com/site-policy/privacy-policies/github-privacy-statement" rel="noopener">Read GitHub’s privacy statement</a>.</p></section>
<section><h2>Links to other services</h2><p>Google Maps, Instagram and delivery apps have their own privacy policies.</p></section>
<section><h2>Using this site</h2><p>This site is for adults 21 and older. It’s for information only, and nothing is sold here. Stock, brands and store details can change, so call before you make a special trip. Nothing on this site is medical advice. Brand names belong to their owners, and we name them only to say what we carry.</p></section>
<section><h2>Questions</h2><p>Call us at <a href="tel:{S["tel"]}">{S["phone"]}</a> or stop by 573 H St, Chula Vista, CA 91910.</p></section></div></div>'''
    return shell(P, 1, "privacy", "Privacy and Terms | Chula Vista Smoke & Market", "How the Chula Vista Smoke & Market website handles your information: no accounts, no forms, no ads, and basic visitor statistics.", body, [crumbs_ld("privacy", "Privacy")])

def llms():
    pick = lambda skip: "".join(f"- [{p['name']}]({SITE}/{p['slug']}/): {p['desc']}\n" for p in PAGES if bool(p.get("hide")) == skip)
    br = "".join(f"- {p['name']}: {', '.join(p['brands'] + p.get('brands2', []))}\n" for p in PAGES if p.get("brands"))
    qa = "".join(f"### {q}\n\n{a}\n\n" for q, a in HOME_FAQ)
    return f"""# {S['name']}

> 24-hour smoke shop, vape shop and convenience store at 573 H St, Chula Vista, CA 91910, across from Chula Vista Center. Open 24 hours a day, 7 days a week. Phone: {S['phone']}.

## Key facts

- Address: 573 H St, Chula Vista, CA 91910, USA
- Hours: open 24 hours, every day
- Phone: {S['phone']}
- Age: 21+ with valid ID for tobacco, vapes, mushroom products, honey packs and CBD; 18+ for California Lottery
- Delivery: snacks, drinks and essentials on DoorDash and Uber Eats
- Stock changes often. Call to confirm a specific product.

## What we carry

{pick(False)}
## Brands

{br}
## Visiting

- [Local events]({SITE}/events/): concerts, markets and festivals in Chula Vista and downtown San Diego
- [Hours and directions]({SITE}/visit/): location, trolley and getting here
{pick(True)}- [Página en español]({SITE}/es/): dirección, horario y productos\n- [About us]({SITE}/about/): who we are
- [Privacy and terms]({SITE}/privacy/): what this site stores and how to use it

## Common questions

{qa}"""

def es_wrap(h):
    for a, b in [('<html lang="en">', '<html lang="es">'), ("Stop by</h2>", "Visítanos</h2>"), ("Skip to content", "Ir al contenido"), ("Open 24 hours <i>", "Abierto 24 horas <i>"), ("21+ only</p>", "Solo 21+</p>"), ("Are you 21 or older?", "¿Tienes 21 años o más?"), ("We sell tobacco and related products. You must be of legal age to enter this site.", "Vendemos tabaco y productos relacionados. Debes ser mayor de edad para entrar."), ("Yes, I am 21+", "Sí, tengo 21+"), ("<span>Directions</span>", "<span>Cómo llegar</span>"), ("<span>Call</span>", "<span>Llamar</span>"), ("<span>Call (", "<span>Llamar (")]:
        h = h.replace(a, b)
    return h

ES = [
 dict(slug="mini-super", en="market", title="Mini Súper Abierto 24 Horas en Chula Vista | 573 H St", desc="Refrescos, bebidas energéticas, café frío, papitas, dulces y abarrotes las 24 horas en 573 H St, Chula Vista, frente al centro comercial.",
  h1="Mini súper abierto las 24 horas.", lead="¿Se te antojó algo a las 3 de la mañana? Aquí hay bebidas frías, botanas, dulces y abarrotes a cualquier hora.",
  secs=[("Qué encuentras", ["Refrescos, agua y jugos", "Bebidas energéticas y deportivas", "Café frío en botella y lata", "Papitas y botanas", "Dulces, chicles y chocolates, también importados", "Abarrotes y artículos básicos"]), ("Lotería y algo más", "Tenemos Scratchers, Powerball y Mega Millions, y revisamos tu boleto en el mostrador. Debes tener 18 años o más para jugar."), ("A domicilio", "Estamos en DoorDash y Uber Eats con botanas, bebidas y artículos básicos. Pon tu dirección en la aplicación para ver si llegamos a tu zona.")],
  faq=[("¿Qué tienda está abierta toda la noche en Chula Vista?", "Chula Vista Smoke & Market, en 573 H St. Abrimos las 24 horas, todos los días."), ("¿Necesito tener 21 años para comprar botanas?", "No. La regla de 21+ es para tabaco, vapes y otros productos con restricción de edad.")]),
 dict(slug="vapes", en="vape-shop", title="Tienda de Vapes en Chula Vista Abierta 24 Horas | 21+", desc="Vapes, pods, resistencias y baterías de Geekvape, Vaporesso, SMOK y Uwell en 573 H St, Chula Vista. Abierto 24 horas. (619) 626-6548. 21+.",
  h1="Vapes, pods y resistencias a toda hora.", lead="Trae tu equipo o la pieza vieja y te ayudamos a encontrar la que le queda.",
  secs=[("Marcas", ["Geekvape", "Vaporesso", "SMOK", "Uwell (Caliburn)", "Voopoo", "Lost Vape", "Aspire"]), ("¿Sabe a quemado?", "Casi siempre es la resistencia. Revisa que haya líquido y baja la potencia. Si sigue igual, hay que cambiarla. A una resistencia nueva ponle unas gotas de líquido en el algodón y espera diez minutos antes de usarla."), ("No lo lleves a México", "México prohíbe ingresar vapeadores. Te lo pueden quitar y multarte. Déjalo en casa si vas a cruzar.")],
  faq=[("¿Tienen mi resistencia?", "Llama al (619) 626-6548 con la marca y el modelo y lo revisamos."), ("¿Qué identificación necesito?", "Una identificación oficial vigente que muestre que tienes 21 años o más, como pasaporte o licencia.")]),
 dict(slug="desde-tijuana", en="near-san-ysidro-border", title="Smoke Shop Cerca de la Garita de San Ysidro, 24 Horas", desc="¿Acabas de cruzar por San Ysidro u Otay? Smoke shop y mini súper abiertos las 24 horas en 573 H St, Chula Vista, por la I-5. Cómo llegar.",
  h1="¿Acabas de cruzar? Estamos abiertos.", lead="Después de la fila, lo primero es algo frío de tomar. Estamos en Chula Vista, a unos minutos de la garita por la I-5.",
  secs=[("Desde San Ysidro en auto", "Toma la I-5 norte, sal en H Street y sigue al este hasta el 573. Con poco tráfico son de 10 a 15 minutos."), ("Desde San Ysidro a pie", "Toma la Blue Line del trolley junto a la frontera. Bájate en la estación H Street, en 745 H St, y camina al este por la misma calle."), ("Desde la garita de Otay", "Toma la 905 oeste, luego la I-805 norte y sal en H Street. Sigue al oeste hasta el 573."), ("Para el camino", ["Bebidas frías y café", "Botanas y dulces", "Cigarros y puros", "Encendedores y papel para enrolar"]), ("De regreso a México", "No lleves vapes: está prohibido ingresarlos. El tabaco tiene un límite por persona en la aduana, así que revísalo antes de cruzar.")],
  faq=[("¿A qué hora cierran?", "Nunca. Abrimos las 24 horas, todos los días."), ("¿Sirve mi pasaporte mexicano como identificación?", "Una identificación oficial vigente con foto y fecha de nacimiento, como un pasaporte, sirve para comprobar que tienes 21 años o más.")]),
]

def es_page(P, p):
    up = lambda q: rel(P, 2, q)
    secs = "".join(f"<section><h2>{E(h)}</h2>" + ("<ul>" + "".join(f"<li>{E(x)}</li>" for x in c) + "</ul>" if isinstance(c, list) else f"<p>{E(c)}</p>") + "</section>" for h, c in p["secs"])
    more = "".join(f'<li><a href="{up("es/" + q["slug"])}">{E(q["h1"])}</a></li>' for q in ES if q is not p)
    body = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="{up("es")}">Inicio en español</a> / <a href="{up(p["en"])}" lang="en" hreflang="en">English</a></p><h1>{E(p["h1"])}</h1><p class="lead">{E(p["lead"])}</p><p class="row">{call("btn solid")}{go("btn line")}</p></div></section>
<div class="wrap prod"><div class="copy">{secs}<section class="faq1"><h2>Preguntas</h2>{faq_html(p["faq"])}</section><section><h2>También en español</h2><ul>{more}</ul></section></div>
<aside class="card"><h2>Visítanos</h2><p><b>573 H St</b><br>Chula Vista, CA 91910<br>Frente a Chula Vista Center</p><p><b>Abierto 24 horas</b><br>Todos los días</p><p><a href="tel:{S["tel"]}">{S["phone"]}</a></p><p>21+ con identificación oficial para productos con restricción de edad.</p></aside></div>'''
    return es_wrap(shell(P, 2, "es/" + p["slug"], p["title"], p["desc"], body, [store_ld(), faq_ld(p["faq"])]))

def espanol(P):
    faq = [("¿Hay una tienda para fumadores abierta las 24 horas en Chula Vista?", "Sí. Chula Vista Smoke & Market está en 573 H St, Chula Vista, y abre las 24 horas, todos los días."),
      ("¿Hay un mini súper abierto las 24 horas en Chula Vista?", "Sí. Tenemos bebidas frías, botanas, dulces, café frío y abarrotes las 24 horas en 573 H St."),
      ("¿Cómo llego desde la frontera de San Ysidro?", "En auto, toma la I-5 norte hasta la salida de H Street y sigue al este hasta el 573. En trolley, toma la Blue Line hasta la estación H Street."),
      ("¿Puedo llevar un vape a México?", "No. México prohíbe ingresar vapeadores y cigarros electrónicos, y te pueden multar. Déjalo en casa."),
      ("¿Necesito identificación?", "Sí. Debes tener 21 años o más y una identificación oficial vigente, como un pasaporte o una licencia, para comprar tabaco, vapes y otros productos con restricción de edad.")]
    items = [("es/desde-tijuana", "Cerca de la frontera", "Cómo llegar desde San Ysidro y Otay."), ("es/vapes", "Vapes", "Geekvape, Vaporesso, SMOK, Uwell y Voopoo, con pods y resistencias."), ("tobacco-cigars", "Puros y cigarros", "Puros de humidor: Cohiba, Montecristo, Romeo y Julieta y más."), ("glass", "Pipas y bongs", "Pipas de vidrio, bongs, dab rigs y repuestos."), ("rolling-papers", "Papel para enrolar", "RAW, OCB, Elements y Zig-Zag, charolas y grinders."), ("hookah", "Hookah", "Hookahs, carbón, mangueras y tabaco."), ("mushroom-chocolates", "Chocolates de hongos", "Rize y Kali Kaps."), ("mushroom-gummies", "Gomitas de hongos", "Road Trip y Rize."), ("es/mini-super", "Mini súper 24 horas", "Refrescos, bebidas energéticas, café frío, botanas, dulces y abarrotes."), ("lottery", "Lotería de California", "Scratchers, Powerball y Mega Millions. 18+.")]
    t = "".join(f'<a class="tile" href="{rel(P, 1, u)}"><h3>{n}</h3><p>{d}</p><span class="more">{"Ver más" if u.startswith("es/") else "Ver en inglés"} {icon("arrow", 14)}</span></a>' for u, n, d in items)
    body = f'''<section class="phead"><div class="wrap"><h1>Smoke shop abierta 24 horas en Chula Vista.</h1><p class="lead">Vapes, puros, pipas, hookah y un mini súper en 573 H St, frente al centro comercial Chula Vista Center. Nunca cerramos.</p><p class="row">{call("btn solid", "Llamar " + S["phone"])}{go("btn line", "Cómo llegar")}</p></div></section>
<section class="wrap flush"><h2 class="sm">Qué vendemos</h2><div class="tiles">{t}</div></section>
<div class="wrap prod wide"><div class="copy"><section><h2>Mini súper abierto toda la noche</h2><p>También somos tu tienda de conveniencia: refrescos fríos, bebidas energéticas, café frío, papitas, dulces y abarrotes a cualquier hora.  También estamos en DoorDash y Uber Eats.</p></section>
<section><h2>Si vienes de Tijuana</h2><p>Desde la garita de San Ysidro, toma la I-5 norte y sal en H Street. Con poco tráfico son de 10 a 15 minutos. Si cruzas a pie, la Blue Line del trolley sale junto a la frontera y llega a la estación H Street. Desde Otay, toma la 905 oeste, luego la I-805 norte y sal en H Street.</p></section>
<section><h2>Si vas para México</h2><p>No lleves tu vape. México prohíbe ingresar vapeadores, y te lo pueden quitar y multarte. El tabaco también tiene límites en la aduana, así que revisa las reglas antes de cruzar.</p></section>
<section><h2>Horario y dirección</h2><p>Abierto las 24 horas, todos los días. 573 H St, Chula Vista, CA 91910. Teléfono: <a href="tel:{S["tel"]}">{S["phone"]}</a>.</p></section>
<section><h2>Solo mayores de 21</h2><p>Pedimos identificación oficial vigente para tabaco, vapes y otros productos con restricción de edad.</p></section></div></div>
<section class="wrap faq"><div><h2>Preguntas frecuentes</h2></div><div>{faq_html(faq)}</div></section>'''
    title = "Smoke Shop 24 Horas en Chula Vista, Cerca de la Frontera"
    desc = "Vapes, puros, pipas, hookah y mini súper abiertos las 24 horas en 573 H St, Chula Vista, cerca de la garita de San Ysidro. (619) 626-6548. 21+."
    return es_wrap(shell(P, 1, "es", title, desc, body, [store_ld(), faq_ld(faq)]))

def notfound(P):
    return shell(P, 0, "404", "Page not found | Chula Vista Smoke & Market", "That page isn't here.",
        f'<section class="phead"><div class="wrap"><h1>That page isn’t here.</h1><p class="lead">The shop still is: 573 H St, open 24 hours.</p><p class="row"><a class="btn solid" href="{rel(P,0)}">Go to the home page</a>{call()}</p></div></section>', [])

EVENTS = json.loads((ROOT / "events.json").read_text())
EVENTS_TITLE = "Chula Vista Events 2027: Concerts, Amphitheatre & Markets"
EVENTS_DESC = "Upcoming Chula Vista events: North Island Credit Union Amphitheatre concerts, the Sunday farmers' market and big downtown San Diego weekends."
EVENTS_FAQ = [
 ("What concerts are coming to Chula Vista in 2027?", "The North Island Credit Union Amphitheatre calendar includes Iron Maiden on April 22, Megadeth on May 18, A Perfect Circle on June 8, Creed on June 18 and Stick Figure on July 10. Check the venue for changes."),
 ("What's open late after a show at the Chula Vista amphitheatre?", "Chula Vista Smoke & Market at 573 H St is open 24 hours, every day, with cold drinks, iced coffee, snacks and groceries."),
 ("Is there a weekly market in Chula Vista?", "Yes. The Chula Vista Farmers' Market runs every Sunday from 10 AM to 2 PM on Park Way, between Third and Fourth Avenues."),
]

def events(P):
    """Past events drop off at the next build, and site.js hides them the day after they end."""
    today = datetime.datetime.now(ZoneInfo("America/Los_Angeles")).date().isoformat()
    live = sorted((e for e in EVENTS if e["end"] >= today), key=lambda e: (not e.get("weekly"), e["start"]))
    row = lambda e: f'<li data-end="{e["end"]}"><b>{E(e["label"])}</b><h3>{E(e["name"])}</h3><p class="where">{E(e["where"])}</p><p>{E(e["text"])} <a href="{E(e["url"])}" rel="nofollow noopener">Event details</a></p></li>'
    sec = lambda h, area: f'<section data-events><h2>{h}</h2><ul class="events">{"".join(row(e) for e in live if e["area"] == area)}</ul></section>'
    body = f'''<section class="phead"><div class="wrap"><p class="crumb"><a href="{rel(P, 1)}">Home</a> / Events</p><h1>What’s on in Chula Vista.</h1><p class="lead">Amphitheatre concerts, the Sunday market and the big downtown San Diego weekends. We’re open 24 hours, so stop on the way there or on the way home.</p><p class="row">{go("btn solid")}{call("btn line")}</p></div></section>
<div class="wrap prod"><div class="copy">{sec("Chula Vista events", "cv")}{sec("Downtown San Diego", "sd")}
<section><h2>Getting around</h2><p>The amphitheatre is in the southeast of the city, off I-805. For downtown San Diego, the Blue Line trolley runs from H Street station, a few blocks along H Street from us. See <a href="{rel(P, 1, "visit")}">directions to the shop</a>.</p></section>
<section class="faq1"><h2>Questions</h2>{faq_html(EVENTS_FAQ)}</section>
<section><p>Dates and times can change, so check the event’s own page before you go. Event names belong to their owners, and we aren’t affiliated with them.</p></section></div>
<aside class="card"><h2>Stop by</h2><p><b>573 H St</b><br>Chula Vista, CA 91910<br>Across from Chula Vista Center</p><p><b>Open 24 hours</b><br>Every day</p><p><a href="tel:{S["tel"]}">{S["phone"]}</a></p></aside></div>'''
    return shell(P, 1, "events", EVENTS_TITLE, EVENTS_DESC, body, [store_ld(), crumbs_ld("events", "Events"), page_ld("events", EVENTS_TITLE, EVENTS_DESC), faq_ld(EVENTS_FAQ)])

def main():
    for name, P in (("dist", False), ("preview", True)):
        out = ROOT / name
        shutil.rmtree(out, ignore_errors=True)
        shutil.copytree(ROOT / "assets", out / "assets")
        for f in ("style.css", "site.js"):
            shutil.copy(ROOT / f, out / "assets" / f)
        (out / "index.html").write_text(home(P))
        for p in PAGES:
            (out / p["slug"]).mkdir(); (out / p["slug"] / "index.html").write_text(product(P, p))
        (out / "es").mkdir(); (out / "es" / "index.html").write_text(espanol(P))
        for q in ES:
            (out / "es" / q["slug"]).mkdir(); (out / "es" / q["slug"] / "index.html").write_text(es_page(P, q))
        (out / "privacy").mkdir(); (out / "privacy" / "index.html").write_text(privacy(P))
        (out / "about").mkdir(); (out / "about" / "index.html").write_text(about(P))
        (out / "events").mkdir(); (out / "events" / "index.html").write_text(events(P))
        (out / "visit").mkdir(); (out / "visit" / "index.html").write_text(visit(P))
        if not P:
            (out / "404.html").write_text('<!DOCTYPE html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><meta name="robots" content="noindex"><title>Page not found | Chula Vista Smoke & Market</title><body style="margin:0;min-height:100vh;display:grid;place-content:center;padding:24px;background:#09050d;color:#f8fafc;font:18px/1.6 system-ui;text-align:center"><h1>That page isn’t here.</h1><p>The shop still is: 573 H St, Chula Vista, open 24 hours.</p><p><a style="color:#c084fc" href="tel:+16196266548">(619) 626-6548</a></p>')
            (out / ".nojekyll").write_text("")
            urls = [""] + [p["slug"] + "/" for p in PAGES] + ["events/", "visit/", "es/"] + ["es/" + q["slug"] + "/" for q in ES] + ["about/", "privacy/"]
            (out / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}/{u}</loc><lastmod>{datetime.date.today()}</lastmod></url>\n" for u in urls) + "</urlset>\n")
            bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot-Extended", "Bingbot", "Googlebot"]
            (out / "robots.txt").write_text("# Search engines and AI assistants are welcome.\nUser-agent: *\nContent-Signal: search=yes, ai-input=yes, ai-train=yes\nAllow: /\n\n" + "\n".join("User-agent: " + b for b in bots) + f"\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
            (out / "llms.txt").write_text(llms())
            (out / f"{INDEXNOW}.txt").write_text(INDEXNOW)
    for p in PAGES + [dict(slug="visit", title="Hours & Directions: 573 H St, Chula Vista | Open 24 Hours", desc="")]:
        print(f'{p["slug"]:16} title {len(p["title"])} desc {len(p["desc"])}')

if __name__ == "__main__":
    main()
