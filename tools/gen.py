import json, os, html
APP={'refrigerator-repair': 'Refrigerator', 'washer-repair': 'Washer', 'dryer-repair': 'Dryer', 'dishwasher-repair': 'Dishwasher', 'oven-range-repair': 'Oven / Range', 'microwave-repair': 'Microwave'}
ROOT = '.'
SITE = 'https://cleveland-appliancerepair.com'
import hashlib
JSV = hashlib.md5(open('assets/booking.js','rb').read()).hexdigest()[:8]
CSSV = hashlib.md5(open('assets/site.css','rb').read()).hexdigest()[:8]
PHONE = '(216) 539-5060'
TEL = '+12165395060'
HOURS = 'Open 8 AM – 5 PM daily · Book online 24/7'

SERVICES = [
 dict(slug='refrigerator-repair', name='Refrigerator Repair', short='Refrigerator',
  intro='A refrigerator that stops cooling can spoil a week of groceries overnight. Our technicians repair top-freezer, bottom-freezer, side-by-side, French-door and built-in refrigerators across Greater Cleveland, usually on the first visit.',
  problems=[('Refrigerator not cooling','Often a failed evaporator or condenser fan, a dirty condenser coil, a defrost problem or a start relay. We test each part before replacing anything.'),
            ('Freezer working, fridge warm','Usually a defrost system failure (heater, thermostat or control board) that lets ice block airflow from the freezer.'),
            ('Ice maker not making ice','Frozen fill tube, failed water inlet valve, clogged filter or a bad ice maker module.'),
            ('Water leaking on the floor','Clogged defrost drain, cracked drain pan or a loose water line behind the unit.'),
            ('Loud buzzing or clicking','Worn fan motor, ice on the fan blade, or a compressor relay struggling to start.'),
            ('Frost build-up','Torn door gasket or a defrost component that has stopped working.')],
  tips=['Vacuum the condenser coils once or twice a year.','Keep at least an inch of space behind the unit for airflow.','Replace the water filter every 6 months.','Check door gaskets with a dollar bill: if it slides out easily, the seal is weak.'],
  faq=[('Is it worth repairing a 10-year-old refrigerator?','Usually yes when the problem is a fan, relay, thermostat, defrost part or ice maker. Sealed-system repairs (compressor or refrigerant leaks) cost more, and our technician will tell you honestly if replacement makes more sense.'),
       ('How long does food last if my fridge stops cooling?','About 4 hours with the doors closed, according to USDA food safety guidance. A full freezer holds about 48 hours. Call early so we can schedule you the same day.'),
       ('Do you repair built-in refrigerators?','Yes. We service built-in and counter-depth models including Sub-Zero, KitchenAid, GE Monogram, Viking and Bosch.')]),
 dict(slug='washer-repair', name='Washer Repair', short='Washer',
  intro='We repair top-load, front-load and high-efficiency washing machines in homes across Greater Cleveland. Most washer repairs are finished in one visit with parts our technicians carry on the van.',
  problems=[('Washer won\'t drain','Clogged drain pump filter, a sock in the pump, a kinked drain hose or a failed pump motor.'),
            ('Won\'t spin or agitate','Broken lid switch or door lock, worn drive belt, failed coupling or motor control problem.'),
            ('Leaking water','Torn door boot on front-loaders, loose hoses, cracked tub seal or a failed pump.'),
            ('Shaking and walking across the floor','Worn shock absorbers or suspension rods, or an unbalanced load.'),
            ('Door locked or won\'t lock','Failed door lock assembly or a control board that does not release it.'),
            ('Error code on the display','Codes point to drain, water supply, door or balance problems. Tell us the code when you book.')],
  tips=['Clean the pump filter on front-loaders every few months.','Leave the front-load door open after washing to stop mildew.','Use HE detergent only, and less of it than the cap suggests.','Replace rubber fill hoses with braided steel every 5 years.'],
  faq=[('Why does my front-load washer smell?','Detergent residue and moisture in the door boot and drain filter. Run a hot cleaning cycle monthly and leave the door open between washes. If the smell stays, the boot or drain may need service.'),
       ('Can you fix a washer that shows an error code?','Yes. Error codes narrow the problem down, but we still test the part before replacing it.'),
       ('Do you repair stacked washer-dryer units?','Yes, including laundry centers and stacked front-load pairs.')]),
 dict(slug='dryer-repair', name='Dryer Repair', short='Dryer',
  intro='We repair gas and electric dryers across Greater Cleveland. A dryer that runs but won\'t heat, or takes two cycles to dry, is usually a single failed part we can replace the same day.',
  problems=[('Dryer not heating','Blown thermal fuse, failed heating element (electric) or igniter and gas valve coils (gas).'),
            ('Takes too long to dry','Clogged vent line is the most common cause and a real fire risk. We check airflow on every call.'),
            ('Won\'t start','Door switch, start switch, thermal fuse or drive motor.'),
            ('Thumping or squealing','Worn drum rollers, idler pulley or drum belt.'),
            ('Drum not turning','Broken drive belt or failed motor.'),
            ('Gets too hot','Cycling thermostat failure or a blocked vent.')],
  tips=['Clean the lint screen after every load.','Have the full vent line cleaned once a year.','Use rigid or semi-rigid metal vent duct, not plastic foil.','Don\'t overload the drum: clothes need room to tumble.'],
  faq=[('Do you repair gas dryers?','Yes. Our technicians repair both gas and electric dryers, including igniters, flame sensors and gas valve coils.'),
       ('Is a dryer that is too hot dangerous?','It can be. Stop using it and call us. Overheating usually means a blocked vent or a failed thermostat, and both are fire risks.'),
       ('Do you clean dryer vents?','Yes, we check and clear vent blockages as part of dryer repair.')]),
 dict(slug='dishwasher-repair', name='Dishwasher Repair', short='Dishwasher',
  intro='We fix dishwashers that won\'t drain, won\'t clean, leak or won\'t start. Our technicians service built-in and drawer dishwashers in homes and condos across Greater Cleveland.',
  problems=[('Not draining','Clogged filter, blocked drain hose or garbage disposal knockout, or a failed drain pump.'),
            ('Dishes not clean','Clogged spray arms, weak wash pump, failed inlet valve or low water temperature.'),
            ('Leaking','Worn door gasket, cracked spray arm, loose hose or a failed pump seal.'),
            ('Won\'t start','Door latch switch, control board, thermal fuse or child lock engaged.'),
            ('Not drying','Failed heating element, rinse aid dispenser empty or vent problem.'),
            ('Error codes','Drain, fill and leak codes. Tell us the code when you book so we can bring the right part.')],
  tips=['Clean the filter at the bottom of the tub every month.','Run the kitchen tap hot before starting a cycle.','Scrape plates, but don\'t pre-rinse: detergent needs something to work on.','Use rinse aid for better drying.'],
  faq=[('Why is there standing water in my dishwasher?','Most often a clogged filter or drain hose. If cleaning the filter doesn\'t help, the drain pump may need replacement.'),
       ('How long does a dishwasher repair take?','Most repairs take under an hour once the part is on hand.'),
       ('Do you install new dishwashers?','Call us about installation. We focus on repair but can advise on the right replacement.')]),
 dict(slug='oven-range-repair', name='Oven & Range Repair', short='Oven & Range',
  intro='We repair gas, electric and induction ranges, wall ovens and cooktops across Greater Cleveland. Whether the oven won\'t heat or a burner won\'t light, we diagnose and fix it safely.',
  problems=[('Oven won\'t heat','Failed bake or broil element (electric), weak igniter (gas), or a temperature sensor problem.'),
            ('Burner won\'t light or keeps clicking','Wet or dirty igniter, failed spark module or a cracked spark electrode.'),
            ('Temperature is off','Faulty temperature sensor or a control board that needs calibration.'),
            ('Self-clean lock stuck','Door lock motor or control failure after a self-clean cycle.'),
            ('Electric burner not working','Burned-out surface element, infinite switch or loose terminal block.'),
            ('Control panel dead or showing errors','Failed control board or power supply problem.')],
  tips=['Use self-clean sparingly: the high heat is hard on parts.','Wipe spills from gas burners before they block the ports.','Keep burner caps seated correctly so flames stay even.','If you smell gas, leave the home and call your gas utility first.'],
  faq=[('Do you repair gas ranges?','Yes. We repair igniters, spark modules, burners and gas valves on gas ranges and cooktops.'),
       ('My oven bakes unevenly. Can you fix it?','Usually. It is often a weak element, a bad sensor or a convection fan problem.'),
       ('Do you repair wall ovens and double ovens?','Yes, including built-in and double wall ovens.')]),
 dict(slug='microwave-repair', name='Microwave Repair', short='Microwave',
  intro='We repair over-the-range and built-in microwaves across Greater Cleveland. Built-in units are expensive to replace and often simple to repair.',
  problems=[('Runs but won\'t heat','Failed magnetron, high-voltage diode, capacitor or door switch.'),
            ('Sparking inside','Damaged waveguide cover or metal in the cavity. Stop using it until it is checked.'),
            ('Turntable not turning','Failed turntable motor or coupler.'),
            ('Keypad not responding','Worn membrane keypad or control board.'),
            ('Light or exhaust fan out','Burned-out bulb, fan motor or switch on over-the-range units.'),
            ('Door won\'t close or latch','Broken door latch or switch assembly.')],
  tips=['Never run a microwave empty.','Replace the waveguide cover if it is burned or greasy.','Clean the range-hood grease filters monthly.','Don\'t try to repair the inside yourself: capacitors hold a dangerous charge.'],
  faq=[('Is it worth repairing a microwave?','For over-the-range and built-in models, often yes. Countertop units are usually cheaper to replace.'),
       ('Why does my microwave run but not heat?','Usually a failed magnetron, diode or door switch. Our technician will test them safely.'),
       ('Do you repair microwave drawers?','Yes, including Sharp-style and built-in microwave drawers.')]),
]

BRANDS = [
 dict(slug='whirlpool', name='Whirlpool', body='Whirlpool is one of the most common brands in Cleveland homes, and its parts are widely available, so most repairs are done on the first visit.',
  issues=['Top-load washers that won\'t drain or spin (drain pump, lid lock, shifter)','Dryers not heating (thermal fuse, heating element)','Refrigerator ice makers and water valves','Dishwashers showing F9 E1 (long drain) or not cleaning']),
 dict(slug='samsung', name='Samsung', body='Samsung refrigerators, washers, dryers and ranges are popular across Greater Cleveland. We repair both older and current Samsung models.',
  issues=['Refrigerator ice makers freezing up or ice building in the fresh-food section','Washer codes such as 4C/4E (water supply), 5C/5E (drain), UE/UB (unbalanced) and dC (door)','Dryers not heating','Range igniters and control boards']),
 dict(slug='lg', name='LG', body='We repair LG refrigerators, front-load washers, dryers, dishwashers and ranges throughout Greater Cleveland.',
  issues=['Refrigerators not cooling, including linear compressor problems','Washer codes OE (drain), IE (water inlet) and UE (unbalanced)','Dryer d80/d90/d95 codes caused by restricted venting','Dishwasher drain and leak problems']),
 dict(slug='ge', name='GE', body='We service GE, GE Profile and GE Café appliances, plus GE Monogram built-ins.',
  issues=['Refrigerators not cooling (evaporator fan, defrost system)','Dishwashers not draining or not cleaning','Gas range igniters and oven bake elements','Washers and dryers that won\'t start']),
 dict(slug='maytag', name='Maytag', body='Maytag washers and dryers are built to work hard, and most problems come down to wear parts we can replace on site.',
  issues=['Top-load washers with lid lock or drain problems','Dryers not heating or squealing (rollers, belt, idler)','Refrigerators not cooling','Dishwashers not draining']),
 dict(slug='kitchenaid', name='KitchenAid', body='We repair KitchenAid dishwashers, built-in refrigerators, ranges and wall ovens across Greater Cleveland.',
  issues=['Dishwashers not cleaning or not drying','Built-in refrigerators not cooling','Wall oven and range temperature problems','Ice maker and dispenser issues']),
 dict(slug='bosch', name='Bosch', body='Bosch dishwashers are one of the most common premium appliances in Cleveland kitchens. We also repair Bosch ranges, cooktops and refrigerators.',
  issues=['Dishwasher E24/E25 codes (drain blocked or drain pump blocked)','Dishwasher E15 code (water in the base, leak protection)','Dishwashers not drying','Cooktop and range igniter problems']),
 dict(slug='frigidaire', name='Frigidaire', body='We repair Frigidaire, Frigidaire Gallery and Frigidaire Professional appliances.',
  issues=['Refrigerator ice makers and warm fresh-food sections','Range bake elements and igniters','Dishwashers not draining','Washers and dryers not starting']),
 dict(slug='kenmore', name='Kenmore', body='Kenmore appliances were built by several manufacturers, including Whirlpool, LG and Electrolux. The model number tells us who made yours, so we can order the right part.',
  issues=['Washers not draining or spinning','Dryers not heating','Refrigerators not cooling or leaking','Ranges and ovens not heating']),
 dict(slug='electrolux', name='Electrolux', body='We repair Electrolux refrigerators, front-load washers, dryers, ranges and wall ovens.',
  issues=['Front-load washers with drain or door lock problems','Refrigerators with ice maker or cooling issues','Wall oven temperature and control problems','Dryers not heating']),
 dict(slug='sub-zero', name='Sub-Zero', body='Sub-Zero built-in refrigeration needs a technician who knows built-in systems. We repair Sub-Zero refrigerators, freezers and wine storage.',
  issues=['Units not cooling or running constantly','Dirty condensers causing high temperatures','Ice maker and water valve problems','Door seal and hinge problems']),
 dict(slug='viking', name='Viking', body='Viking professional-style ranges and cooktops are built for serious cooking. We repair Viking gas burners, ovens and refrigeration.',
  issues=['Burners that won\'t light or keep clicking','Oven not reaching temperature','Igniters and spark modules','Built-in refrigerators not cooling']),
]

CITIES = [
 dict(slug='cleveland-oh', name='Cleveland', county='Cuyahoga County', zips='', near=['Lakewood', 'Cleveland Heights', 'Shaker Heights', 'Parma'], body='Cleveland is the center of our service area. Our technicians work in every part of the city, from downtown apartments to single-family homes on the east and west sides.'),
 dict(slug='downtown-cleveland', name='Downtown Cleveland', county='Cleveland, Cuyahoga County', zips='44113, 44114, 44115', near=['Ohio City', 'Tremont', 'Detroit-Shoreway'], body='Downtown Cleveland apartments and condos often have stacked laundry and compact built-in kitchens. We know how to work in tight spaces.'),
 dict(slug='ohio-city-cleveland', name='Ohio City', county='Cleveland, Cuyahoga County', zips='44113', near=['Tremont', 'Detroit-Shoreway', 'Downtown Cleveland'], body='Ohio City has many historic homes with updated kitchens inside old walls. We repair older appliances and the newest models alike.'),
 dict(slug='tremont-cleveland', name='Tremont', county='Cleveland, Cuyahoga County', zips='44113', near=['Ohio City', 'Downtown Cleveland', 'Brooklyn'], body='We repair appliances in Tremont row houses, renovated homes and new townhomes.'),
 dict(slug='detroit-shoreway-cleveland', name='Detroit-Shoreway', county='Cleveland, Cuyahoga County', zips='44102', near=['Ohio City', 'Lakewood', 'Tremont'], body='Detroit-Shoreway homeowners call us for washers, dryers, refrigerators and ranges that need a fast, honest repair.'),
 dict(slug='university-circle-cleveland', name='University Circle', county='Cleveland, Cuyahoga County', zips='44106', near=['Cleveland Heights', 'Shaker Heights', 'Downtown Cleveland'], body='We serve homes, condos and apartments around University Circle with appliance repair for every major brand.'),
 dict(slug='lakewood-oh', name='Lakewood', county='Cuyahoga County', zips='44107', near=['Rocky River', 'Detroit-Shoreway', 'Fairview Park'], body='Lakewood has many older homes with basement laundry rooms and tight kitchens. Our technicians are used to working in them.'),
 dict(slug='rocky-river-oh', name='Rocky River', county='Cuyahoga County', zips='44116', near=['Lakewood', 'Bay Village', 'Fairview Park', 'Westlake'], body='Rocky River homeowners count on us for refrigerators, laundry, dishwashers and ranges, including premium built-in brands.'),
 dict(slug='bay-village-oh', name='Bay Village', county='Cuyahoga County', zips='44140', near=['Rocky River', 'Westlake', 'Avon Lake'], body='We repair appliances in Bay Village homes along the lakeshore and throughout the city.'),
 dict(slug='westlake-oh', name='Westlake', county='Cuyahoga County', zips='44145', near=['Bay Village', 'North Olmsted', 'Rocky River', 'Avon'], body='Westlake has many newer homes with high-efficiency laundry and French-door refrigerators. We repair them all.'),
 dict(slug='fairview-park-oh', name='Fairview Park', county='Cuyahoga County', zips='44126', near=['Rocky River', 'North Olmsted', 'Lakewood'], body='Fairview Park families call us for washers that won\'t drain, dryers that won\'t heat and refrigerators that stopped cooling.'),
 dict(slug='north-olmsted-oh', name='North Olmsted', county='Cuyahoga County', zips='44070', near=['Westlake', 'Fairview Park', 'Olmsted Falls'], body='We cover North Olmsted for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='olmsted-falls-oh', name='Olmsted Falls', county='Cuyahoga County', zips='44138', near=['North Olmsted', 'Berea', 'Strongsville'], body='We repair appliances in Olmsted Falls and Olmsted Township.'),
 dict(slug='berea-oh', name='Berea', county='Cuyahoga County', zips='44017', near=['Middleburg Heights', 'Olmsted Falls', 'Strongsville'], body='Berea homeowners and renters get the same fast service as the rest of Greater Cleveland.'),
 dict(slug='middleburg-heights-oh', name='Middleburg Heights', county='Cuyahoga County', zips='44130', near=['Berea', 'Parma Heights', 'Strongsville'], body='We repair every major household appliance and brand in Middleburg Heights.'),
 dict(slug='strongsville-oh', name='Strongsville', county='Cuyahoga County', zips='44136, 44149', near=['North Royalton', 'Berea', 'Middleburg Heights'], body='Strongsville is one of the larger suburbs we serve. Many homes here have busy laundry rooms and kitchens, and we keep them running.'),
 dict(slug='north-royalton-oh', name='North Royalton', county='Cuyahoga County', zips='44133', near=['Strongsville', 'Broadview Heights', 'Parma'], body='We cover North Royalton for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='parma-oh', name='Parma', county='Cuyahoga County', zips='44129, 44134', near=['Parma Heights', 'Seven Hills', 'Brooklyn', 'North Royalton'], body='Parma has many established homes with basement laundry and older dryer vent runs. We repair older appliances and new ones.'),
 dict(slug='parma-heights-oh', name='Parma Heights', county='Cuyahoga County', zips='44130', near=['Parma', 'Middleburg Heights', 'Brooklyn'], body='We repair washers, dryers, refrigerators, dishwashers and ranges in Parma Heights homes.'),
 dict(slug='seven-hills-oh', name='Seven Hills', county='Cuyahoga County', zips='44131', near=['Parma', 'Independence', 'Broadview Heights'], body='Seven Hills homeowners call us for appliance repair on every major brand.'),
 dict(slug='brooklyn-oh', name='Brooklyn', county='Cuyahoga County', zips='44144', near=['Parma', 'Tremont', 'Parma Heights'], body='We serve Brooklyn homes and apartments with same-day appliance repair.'),
 dict(slug='independence-oh', name='Independence', county='Cuyahoga County', zips='44131', near=['Seven Hills', 'Brecksville', 'Garfield Heights'], body='We repair appliances in Independence, from older homes to newer neighborhoods.'),
 dict(slug='broadview-heights-oh', name='Broadview Heights', county='Cuyahoga County', zips='44147', near=['Brecksville', 'North Royalton', 'Seven Hills'], body='Broadview Heights has many newer homes with built-in kitchens and laundry pairs, and we repair every major brand.'),
 dict(slug='brecksville-oh', name='Brecksville', county='Cuyahoga County', zips='44141', near=['Broadview Heights', 'Independence', 'Hudson'], body='Brecksville homeowners count on us for repairs on built-in refrigerators, wall ovens and dishwashers.'),
 dict(slug='garfield-heights-oh', name='Garfield Heights', county='Cuyahoga County', zips='44125', near=['Maple Heights', 'Independence', 'Cleveland'], body='We cover Garfield Heights for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='maple-heights-oh', name='Maple Heights', county='Cuyahoga County', zips='44137', near=['Garfield Heights', 'Bedford', 'Solon'], body='We repair appliances in Maple Heights homes and apartments.'),
 dict(slug='bedford-oh', name='Bedford', county='Cuyahoga County', zips='44146', near=['Maple Heights', 'Solon', 'Twinsburg'], body='Bedford homeowners get fast, honest appliance repair for every major brand.'),
 dict(slug='solon-oh', name='Solon', county='Cuyahoga County', zips='44139', near=['Bedford', 'Twinsburg', 'Chagrin Falls', 'Pepper Pike'], body='Solon homes often have premium built-in appliances. We repair Sub-Zero, Viking, Bosch, KitchenAid and more.'),
 dict(slug='twinsburg-oh', name='Twinsburg', county='Summit County', zips='44087', near=['Solon', 'Hudson', 'Bedford'], body='We cover Twinsburg in Summit County for every major household appliance.'),
 dict(slug='hudson-oh', name='Hudson', county='Summit County', zips='44236', near=['Twinsburg', 'Brecksville', 'Solon'], body='Hudson homeowners call us for repairs on built-in refrigerators, wall ovens, dishwashers and laundry.'),
 dict(slug='beachwood-oh', name='Beachwood', county='Cuyahoga County', zips='44122', near=['Shaker Heights', 'Pepper Pike', 'University Heights'], body='Beachwood homes and condos often have premium kitchen appliances, and our technicians repair every major brand.'),
 dict(slug='pepper-pike-oh', name='Pepper Pike', county='Cuyahoga County', zips='44124', near=['Beachwood', 'Lyndhurst', 'Solon'], body='We repair built-in refrigerators, ranges, wall ovens and laundry in Pepper Pike homes.'),
 dict(slug='shaker-heights-oh', name='Shaker Heights', county='Cuyahoga County', zips='44120, 44122', near=['Cleveland Heights', 'Beachwood', 'University Heights'], body='Shaker Heights is known for its historic homes. Many have updated kitchens and basement laundry rooms, and we work carefully in both.'),
 dict(slug='cleveland-heights-oh', name='Cleveland Heights', county='Cuyahoga County', zips='44106, 44118', near=['University Heights', 'Shaker Heights', 'University Circle', 'South Euclid'], body='Cleveland Heights has many older homes with tight kitchens and basement laundry. Our technicians are used to working in them.'),
 dict(slug='university-heights-oh', name='University Heights', county='Cuyahoga County', zips='44118', near=['Cleveland Heights', 'South Euclid', 'Beachwood'], body='We repair appliances across University Heights for homeowners and renters.'),
 dict(slug='south-euclid-oh', name='South Euclid', county='Cuyahoga County', zips='44121', near=['Lyndhurst', 'University Heights', 'Euclid'], body='South Euclid families call us for refrigerators, washers, dryers, dishwashers and ovens.'),
 dict(slug='lyndhurst-oh', name='Lyndhurst', county='Cuyahoga County', zips='44124', near=['Mayfield Heights', 'South Euclid', 'Pepper Pike'], body='We cover Lyndhurst for every major appliance and brand.'),
 dict(slug='mayfield-heights-oh', name='Mayfield Heights', county='Cuyahoga County', zips='44124', near=['Lyndhurst', 'Highland Heights', 'Pepper Pike'], body='We repair appliances in Mayfield Heights homes, condos and apartments.'),
 dict(slug='highland-heights-oh', name='Highland Heights', county='Cuyahoga County', zips='44143', near=['Mayfield Heights', 'Willoughby', 'Lyndhurst'], body='Highland Heights homeowners get same-day appliance repair from our technicians.'),
 dict(slug='euclid-oh', name='Euclid', county='Cuyahoga County', zips='44117, 44123, 44132', near=['South Euclid', 'Eastlake', 'Willoughby'], body='We serve Euclid along the lakeshore with refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='willoughby-oh', name='Willoughby', county='Lake County', zips='44094', near=['Mentor', 'Eastlake', 'Highland Heights'], body='We cover Willoughby in Lake County for every major household appliance.'),
 dict(slug='mentor-oh', name='Mentor', county='Lake County', zips='44060', near=['Willoughby', 'Eastlake'], body='Mentor is one of the larger cities we serve in Lake County. We repair every major brand here.'),
 dict(slug='eastlake-oh', name='Eastlake', county='Lake County', zips='44095', near=['Willoughby', 'Euclid', 'Mentor'], body='We repair appliances in Eastlake homes near the lake and throughout the city.'),
 dict(slug='chagrin-falls-oh', name='Chagrin Falls', county='Cuyahoga County', zips='44022', near=['Solon', 'Pepper Pike', 'Beachwood'], body='Chagrin Falls homes often have premium built-in appliances. We repair Sub-Zero, Viking, Bosch and every other major brand.'),
 dict(slug='avon-oh', name='Avon', county='Lorain County', zips='44011', near=['Avon Lake', 'Westlake', 'North Ridgeville'], body='Avon has many newer homes with high-efficiency laundry and French-door refrigerators, and we repair them all.'),
 dict(slug='avon-lake-oh', name='Avon Lake', county='Lorain County', zips='44012', near=['Avon', 'Bay Village', 'North Ridgeville'], body='We cover Avon Lake in Lorain County for refrigerator, washer, dryer, dishwasher and oven repair.'),
 dict(slug='north-ridgeville-oh', name='North Ridgeville', county='Lorain County', zips='44039', near=['Avon', 'Elyria', 'North Olmsted'], body='North Ridgeville homeowners call us for every major appliance and brand.'),
 dict(slug='elyria-oh', name='Elyria', county='Lorain County', zips='44035', near=['North Ridgeville', 'Avon'], body='We repair appliances in Elyria, the Lorain County seat, and nearby communities.'),
 dict(slug='medina-oh', name='Medina', county='Medina County', zips='44256', near=['Strongsville', 'Brunswick'], body='We serve Medina and the surrounding part of Medina County with appliance repair for every major brand.'),
]

GTAG = '''<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18185127951"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','AW-18185127951');</script>'''


FORM_TPL = open('tools/form_tpl.html').read()
def booking_section(path, appliance):
    f = FORM_TPL.replace('method="POST">','method="POST">\n        <input type="hidden" name="landing_page" value="'+path+'">',1)
    if appliance:
        f = f.replace('<option>'+appliance+'</option>','<option selected>'+appliance+'</option>',1)
    return f'''<section class="book-section" id="book"><div class="container book-grid">
<div><h2>Book your repair online</h2><p>Takes about 60 seconds. We call you back to confirm a 2-hour arrival window.</p>
<ul class="list"><li>Diagnostic fee waived with repair</li><li>Flat-rate price before any work begins</li><li>90-day warranty on every repair</li><li>Prefer to talk? Call <a href="tel:{TEL}">{PHONE}</a></li></ul></div>
<div class="booking-card"><h3>Book a Repair</h3><p class="sub">⚡ During business hours we call you back within minutes. Book online 24/7.</p>
{f}
</div></div></section>'''

def e(s): return html.escape(s, quote=True)

def ld(obj): return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + '</script>'

BUSINESS_ID = SITE + '/#business'

def crumbs_ld(items):
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":SITE+u} for i,(n,u) in enumerate(items)]}

def faq_ld(faq):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faq]}

def nav_links():
    s = ''.join(f'<a href="/{x["slug"]}/">{e(x["name"])}</a>' for x in SERVICES)
    return s

def page(path, title, desc, h1, lead, body, crumbs, extra_ld=(), appliance=None):
    url = SITE + path
    crumb_html = ' › '.join(f'<a href="{u}">{e(n)}</a>' for n,u in crumbs[:-1]) + ' › ' + e(crumbs[-1][0])
    lds = [crumbs_ld(crumbs)] + list(extra_ld)
    svc = ''.join(f'<li><a href="/{x["slug"]}/">{e(x["short"])}</a></li>' for x in SERVICES)
    areas = ''.join(f'<li><a href="/areas/{x["slug"]}/">{e(x["name"])}</a></li>' for x in CITIES[:6])
    brands = ''.join(f'<li><a href="/brands/{x["slug"]}-appliance-repair/">{e(x["name"])}</a></li>' for x in BRANDS[:6])
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="geo.region" content="US-OH"><meta name="geo.placename" content="Cleveland">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/assets/logo.png">
<link rel="icon" type="image/png" href="/assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css?v={CSSV}">
{GTAG}
{''.join(ld(x) for x in lds)}
</head>
<body>
<header><div class="container header-inner">
<a href="/" class="logo"><img src="/assets/logo.webp" alt="Cleveland Appliance Repair" width="173" height="45" style="border-radius:6px"></a>
<nav class="top-nav"><a href="/#services">Services</a><a href="/areas/">Areas</a><a href="/guides/">Guides</a><a href="/blog/">Blog</a></nav>
<div class="header-ctas"><a href="tel:{TEL}" class="btn-outline hide-sm">📞 {PHONE}</a><a href="#book" class="btn-primary">Book Online</a></div>
</div></header>
<div class="hero"><div class="container">
<div class="crumbs">{crumb_html}</div>
<h1>{h1}</h1>
<p class="lead">{e(lead)}</p>
<div class="hero-ctas"><a href="tel:{TEL}" class="btn-primary">📞 Call {PHONE}</a><a href="#book" class="btn-outline">Book Online 24/7 →</a></div>
<ul class="chips"><li>Diagnostic fee waived with repair</li><li>90-day repair warranty</li><li>Licensed &amp; insured</li><li>Same-day service available</li></ul>
</div></div>
<main>
{body}
{booking_section(path, appliance)}
</main>
<div class="cta"><div class="container">
<h2>Need an appliance fixed?</h2>
<p>Call 8 AM – 5 PM for same-day service. {HOURS}.</p>
<div class="hero-ctas" style="justify-content:center"><a href="tel:{TEL}" class="btn-primary btn-light">📞 {PHONE}</a><a href="#book" class="btn-outline">Book Online →</a></div>
</div></div>
<footer><div class="container">
<div class="footer-grid">
<div><a href="/"><img src="/assets/logo-footer.png" alt="Cleveland Appliance Repair" width="173" height="45" style="border-radius:6px"></a>
<p style="margin-top:12px">Appliance repair across Greater Cleveland. Cleveland Appliance Repair is a service brand of <strong>Proliance Appliance Repair LLC</strong>.</p>
<p>📞 <a href="tel:{TEL}">{PHONE}</a><br>📍 Greater Cleveland, OH<br>🕐 {HOURS}</p></div>
<div><h5>Services</h5><ul>{svc}</ul></div>
<div><h5>Areas</h5><ul>{areas}<li><a href="/areas/">All areas</a></li></ul></div>
<div><h5>Brands</h5><ul>{brands}<li><a href="/brands/">All brands</a></li></ul></div>
</div>
<div class="footer-bottom"><a href="/pricing/">Pricing</a> · <a href="/guides/">Repair Guides</a> · <a href="/blog/">Tips &amp; Guides</a> · <a href="/about/">About</a> · <a href="/areas/">Service Areas</a> · <a href="/brands/">Brands</a><br>© 2026 Proliance Appliance Repair LLC. All rights reserved. · Licensed · Insured · Bonded</div>
</div></footer>
<div class="mobile-bar"><a href="tel:{TEL}" class="mb-call">📞 Call Now</a><a href="#book" class="mb-book">📅 Book Online</a></div>
<script src="/assets/booking.js?v={JSV}" defer></script>
<script>
/* Mobile Call/Book bar: hidden on first screen, slides in after scrolling */
(function(){{var b=document.querySelector('.mobile-bar');if(!b)return;function t(){{b.classList.toggle('show',window.scrollY>window.innerHeight*0.6)}}window.addEventListener('scroll',t,{{passive:true}});t();}})();
</script>
</body>
</html>
'''
    out = os.path.join(ROOT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w').write(doc)
    return path

def links_block(title, items):
    return f'<h3 style="margin-top:22px">{e(title)}</h3><div class="links">' + ''.join(f'<a href="{u}">{e(n)}</a>' for n,u in items) + '</div>'

svc_links = [(x['name'], f'/{x["slug"]}/') for x in SERVICES]
city_links = [(x['name'], f'/areas/{x["slug"]}/') for x in CITIES]
brand_links = [(x['name']+' Repair', f'/brands/{x["slug"]}-appliance-repair/') for x in BRANDS]

paths = []
H = ('Home','/')

for s in SERVICES:
    probs = ''.join(f'<div class="card"><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t,d in s['problems'])
    tips = ''.join(f'<li>{e(t)}</li>' for t in s['tips'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in s['faq'])
    body = f'''<section><div class="container">
<h2>{e(s["name"])} in Cleveland, OH</h2>
<p>{e(s["intro"])}</p>
<p>Every visit starts with a full diagnosis. The diagnostic fee is waived when you go ahead with the repair. You get a flat-rate price before any work begins, and every repair carries our 90-day workmanship warranty.</p>
</div></section>
<section class="alt"><div class="container">
<h2>Common {e(s["short"].lower())} problems we fix</h2>
<div class="grid">{probs}</div>
</div></section>
<section><div class="container">
<h2>How to keep your {e(s["short"].lower())} running longer</h2>
<ul class="list">{tips}</ul>
</div></section>
<section class="alt faq"><div class="container">
<h2>{e(s["short"])} repair questions</h2>
{faq}
</div></section>
<section><div class="container">
<h2>Where we provide {e(s["name"].lower())}</h2>
<p>We cover Cleveland and the surrounding suburbs across Cuyahoga, Lake, Lorain, Summit and Medina counties.</p>
{links_block("Service areas", city_links)}
{links_block("Brands we repair", brand_links)}
{links_block("Other services", [l for l in svc_links if l[1]!=f"/{s['slug']}/"])}
</div></section>'''
    service_ld = {"@context":"https://schema.org","@type":"Service","serviceType":s['name'],"name":s['name']+' in Cleveland, OH',"provider":{"@id":BUSINESS_ID},"areaServed":{"@type":"City","name":"Cleveland","containedInPlace":{"@type":"State","name":"Ohio"}},"url":SITE+f'/{s["slug"]}/'}
    paths.append(page(f'/{s["slug"]}/', f'{s["name"]} Cleveland, OH | Same-Day Service', f'{s["name"]} in Cleveland and nearby suburbs. Same-day service, Diagnostic fee waived with repair, 90-day warranty. Call {PHONE}.',
        f'{e(s["name"])} in <span class="accent">Cleveland, OH</span>', f'Same-day {s["name"].lower()} across Greater Cleveland. All major brands, flat-rate pricing, done right the first time.', body, [H,(s['name'],f'/{s["slug"]}/')], [service_ld, faq_ld(s['faq'])], appliance=APP[s['slug']]))

for b in BRANDS:
    iss = ''.join(f'<li>{e(i)}</li>' for i in b['issues'])
    svc = ''.join(f'<div class="card"><h3>{e(b["name"])} {e(x["short"].lower())} repair</h3><p>{e(x["problems"][0][0])}, {e(x["problems"][1][0].lower())} and more.</p></div>' for x in SERVICES)
    body = f'''<section><div class="container">
<h2>{e(b["name"])} appliance repair in Greater Cleveland</h2>
<p>{e(b["body"])}</p>
<p>Cleveland Appliance Repair is an independent repair company and is not affiliated with {e(b["name"])}. Our technicians work on {e(b["name"])} appliances every week, use quality replacement parts, and back every repair with a 90-day workmanship warranty.</p>
<h3 style="margin-top:20px">Common {e(b["name"])} problems we fix</h3>
<ul class="list">{iss}</ul>
<p>When you book, tell us the model number (usually on a sticker inside the door or on the back) and any error code. It helps us bring the right part on the first visit.</p>
</div></section>
<section class="alt"><div class="container">
<h2>{e(b["name"])} appliances we repair</h2>
<div class="grid">{svc}</div>
</div></section>
<section><div class="container">
{links_block("Services", svc_links)}
{links_block("Service areas", city_links)}
{links_block("Other brands", [l for l in brand_links if not l[1].startswith(f"/brands/{b['slug']}-")])}
</div></section>'''
    p = f'/brands/{b["slug"]}-appliance-repair/'
    paths.append(page(p, f'{b["name"]} Appliance Repair Cleveland, OH | Same-Day', f'{b["name"]} refrigerator, washer, dryer, dishwasher and oven repair in Cleveland. Diagnostic fee waived with repair, 90-day warranty. Call {PHONE}.',
        f'{e(b["name"])} Appliance Repair in <span class="accent">Cleveland</span>', f'Fast, honest repair for {b["name"]} appliances across Greater Cleveland.', body, [H,('Brands','/brands/'),(b['name'],p)]))

for c in CITIES:
    svc = ''.join(f'<div class="card"><h3><a href="/{x["slug"]}/" style="color:inherit">{e(x["name"])}</a></h3><p>{e(x["problems"][0][0])}, {e(x["problems"][1][0].lower())}, {e(x["problems"][2][0].lower())}.</p></div>' for x in SERVICES)
    near = [(n, None) for n in c['near']]
    near_links = [(x['name'], f'/areas/{x["slug"]}/') for x in CITIES if x['name'] in c['near']]
    body = f'''<section><div class="container">
<h2>Appliance repair in {e(c["name"])}, OH</h2>
<p>{e(c["body"])}</p>
<p>We serve all of {e(c["name"])} ({e(c["county"])}){(', ZIP code'+('s' if ',' in c['zips'] else '')+' '+e(c['zips'])) if c['zips'] else ''}, plus nearby {e(", ".join(c["near"]))}. Call 8 AM – 5 PM for same-day service, or book online any time and we\'ll call you to confirm.</p>
<p>The diagnostic fee is waived when you go ahead with the repair. You get a flat-rate price before work begins, and every repair has a 90-day workmanship warranty.</p>
</div></section>
<section class="alt"><div class="container">
<h2>Appliances we repair in {e(c["name"])}</h2>
<div class="grid">{svc}</div>
</div></section>
<section><div class="container">
<h2>Brands we service in {e(c["name"])}</h2>
<p>Whirlpool, Samsung, LG, GE, Maytag, KitchenAid, Bosch, Frigidaire, Kenmore, Electrolux, Sub-Zero, Viking and more.</p>
{links_block("Brand repair", brand_links)}
{links_block("Nearby areas", near_links + [("All service areas","/areas/")])}
</div></section>'''
    p = f'/areas/{c["slug"]}/'
    svc_ld = {"@context":"https://schema.org","@type":"Service","serviceType":"Appliance Repair","name":f'Appliance Repair in {c["name"]}, OH',"provider":{"@id":BUSINESS_ID},"areaServed":{"@type":"Place","name":f'{c["name"]}, OH'},"url":SITE+p}
    paths.append(page(p, (f'Appliance Repair {c["name"]}, Cleveland OH' if c['slug'].endswith('-cleveland') else f'Appliance Repair {c["name"]}, OH')+' | Same-Day Service', f'Appliance repair in {c["name"]}, OH{(' ('+c["zips"]+')') if c['zips'] and len(c['zips'])<30 else ''}. Refrigerator, washer, dryer, dishwasher and oven repair. Diagnostic fee waived with repair. Call {PHONE}.',
        f'Appliance Repair in <span class="accent">{e(c["name"])}, OH</span>', f'Same-day refrigerator, washer, dryer, dishwasher and oven repair in {c["name"]} and nearby.', body, [H,('Service Areas','/areas/'),(c['name'],p)], [svc_ld]))

# hub pages
ALL_AREAS = ['Cleveland', 'Downtown Cleveland', 'Ohio City', 'Tremont', 'Detroit-Shoreway', 'University Circle', 'Lakewood', 'Rocky River', 'Bay Village', 'Westlake', 'Fairview Park', 'North Olmsted', 'Olmsted Falls', 'Berea', 'Middleburg Heights', 'Strongsville', 'North Royalton', 'Parma', 'Parma Heights', 'Seven Hills', 'Brooklyn', 'Independence', 'Broadview Heights', 'Brecksville', 'Garfield Heights', 'Maple Heights', 'Bedford', 'Solon', 'Twinsburg', 'Hudson', 'Beachwood', 'Pepper Pike', 'Shaker Heights', 'Cleveland Heights', 'University Heights', 'South Euclid', 'Lyndhurst', 'Mayfield Heights', 'Highland Heights', 'Euclid', 'Willoughby', 'Mentor', 'Eastlake', 'Chagrin Falls', 'Avon', 'Avon Lake', 'North Ridgeville', 'Elyria', 'Medina']
body = f'''<section><div class="container">
<h2>Areas we serve</h2>
<p>Our technicians cover Cleveland and the surrounding suburbs in Cuyahoga, Lake, Lorain, Summit and Medina counties.</p>
{links_block("Area pages", city_links)}
{('<h3 style="margin-top:22px">Also serving</h3><p>'+e(", ".join(_rest))+'.</p>') if (_rest:=[a for a in ALL_AREAS if a not in [c["name"] for c in CITIES]]) else ''}
{links_block("Services", svc_links)}
</div></section>'''
paths.append(page('/areas/', 'Service Areas | Cleveland Appliance Repair', f'Appliance repair across Greater Cleveland: Downtown Cleveland, Ohio City, Tremont, Detroit-Shoreway, University Circle and 40+ more communities. Call {PHONE}.',
    'Appliance Repair <span class="accent">Service Areas</span>', 'Same-day appliance repair across Greater Cleveland and Northeast Ohio.', body, [H,('Service Areas','/areas/')]))
body = f'''<section><div class="container">
<h2>Brands we repair</h2>
<p>We repair every major appliance brand. Cleveland Appliance Repair is an independent repair company and is not affiliated with these manufacturers.</p>
{links_block("Brand pages", brand_links)}
{links_block("Services", svc_links)}
</div></section>'''
paths.append(page('/brands/', 'Appliance Brands We Repair | Cleveland Appliance Repair', f'Whirlpool, Samsung, LG, GE, Bosch, KitchenAid, Sub-Zero and more. Appliance repair across Greater Cleveland. Call {PHONE}.',
    'Appliance Brands <span class="accent">We Repair</span>', 'Every major brand, repaired by experienced local technicians.', body, [H,('Brands','/brands/')]))

open('tools/paths.json','w').write(json.dumps(paths))
print(len(paths))
