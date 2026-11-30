# -*- coding: utf-8 -*-
"""Content data for WagWise Pet. Edit text here, then run render.py.

All prose is plain English, written to rank for long-tail search and to read
cleanly. Health articles carry a stronger veterinary disclaimer.
"""

SITE_NAME = "WagWise Pet"

# ---------------------------------------------------------------------------
# Pillars (hub pages). `links` lists the cluster article slugs under each.
# ---------------------------------------------------------------------------
PILLARS = {
    "dog-training": {
        "slug": "dog-training",
        "nav": "Dog Training",
        "title": "Dog Training Guides — Calm, Positive Methods",
        "url": "/dog-training/",
        "description": "Step-by-step dog and puppy training guides: crate training, leash manners, and stopping biting and pulling — all built on reward-based positive reinforcement.",
        "eyebrow": "DOG TRAINING",
        "intro": "Training is less about commands and more about teaching your dog what pays off. These guides use positive reinforcement, so your dog works with you instead of against you.",
        "links": ["how-to-crate-train-a-puppy", "how-to-stop-puppy-biting", "how-to-leash-train-a-dog"],
    },
    "dog-health": {
        "slug": "dog-health",
        "nav": "Dog Health",
        "title": "Dog Health & Symptoms — What to Watch For",
        "url": "/dog-health/",
        "description": "Common dog health symptoms explained: vomiting, ear infections, not eating, shaking, and odd behaviors like eating grass or poop — plus when to call the vet.",
        "eyebrow": "DOG HEALTH",
        "intro": "Most dog symptoms are minor and pass on their own. A few are emergencies. This section helps you tell the difference and act at the right time.",
        "links": [
            "dog-vomiting-causes", "dog-ear-infection-symptoms",
            "dog-not-eating-but-drinking-water", "why-is-my-dog-shaking",
            "why-do-dogs-eat-grass", "why-do-dogs-eat-poop",
        ],
    },
    "dog-nutrition": {
        "slug": "dog-nutrition",
        "nav": "Nutrition",
        "title": "Dog Nutrition — Feeding, Treats & Toxic Foods",
        "url": "/dog-nutrition/",
        "description": "What to feed your dog, how much, and which human foods are safe or dangerous. Covers toxic foods, safe treats, and daily feeding amounts by body weight.",
        "eyebrow": "DOG NUTRITION",
        "intro": "Good nutrition is the cheapest health insurance you can buy for a dog. Start with how much to feed, then learn which table scraps are safe and which can land you in the ER.",
        "body": """
<div class="callout">
<p><strong>Tools &amp; the food-safety chart:</strong> the <a href="/dog-nutrition/food-safety-chart/">48-food safety chart</a> puts every food on one page with the dose that decides the case; the <a href="/tools/chocolate-toxicity-calculator/">chocolate toxicity calculator</a>, <a href="/tools/toxic-food-dose-calculator/">7-food poisoning dose calculator</a>, <a href="/tools/dog-food-calculator/">daily food calculator</a> and <a href="/tools/dog-age-calculator/">dog-age calculator</a> turn the numbers above into something you can use in the moment.</p>
</div>
<h2>Start with the tier, not the food</h2>
<p>"Can my dog eat this" is really four different questions wearing one coat, and they need four different answers. Sorting a food into the right tier takes about two seconds and gets you most of the way to a decision:</p>
<ul>
  <li><strong>Everyday.</strong> Plain, cooked where relevant, and small enough to sit inside the treat budget. Nothing to calculate beyond a portion.</li>
  <li><strong>A ceiling.</strong> Safe, but carrying sugar, fat, lactose or a compound that stops being harmless at volume. The amount is the entire answer.</li>
  <li><strong>One part is the problem.</strong> The flesh is fine and something attached to it is not — a pit, a cob, a skin, a green stage, a mould. Misread more often than any other tier.</li>
  <li><strong>No safe dose.</strong> Nothing established as safe, or a harmful amount small enough to arrive by accident. These end in a phone call.</li>
</ul>
<div class="callout">
<p><strong>The whole section, on one page:</strong> <a href="/dog-nutrition/food-safety-chart/">toxic foods for dogs and the foods dogs can eat</a> — all 48 by tier, and each row gives the number that decides the case — milligrams of sodium, grams of onion per kilo, oxalate per 100 g. For the chocolate row specifically, <a href="/tools/chocolate-toxicity-calculator/">the chocolate toxicity calculator</a> turns weight and cocoa type into the mg/kg figure a vet will ask for. Standard charts stop at "safe" or "toxic"; the number is what you actually need at nine in the evening with a dog watching you eat.</p>
</div>

<h2>The three variables that decide almost every case</h2>
<p><strong>Which part.</strong> This is the one people skip, and it changes the answer outright. Corn kernels are a well-tolerated carbohydrate; the cob is 15–20 cm of indigestible fibre that is wider than most dogs' small intestine and a leading cause of obstructive surgery. A ripe red tomato is a low-calorie snack; the green fruit and the leaves carry solanine at 90–320 mg/kg. Peach flesh is fine; the kernel is not. Whenever a food has a core, a stone, a cob, a skin or a leaf attached to it, that attachment is the real question.</p>
<p><strong>Which form.</strong> Cooking, drying and concentrating all move a food between tiers. Raw potato carries solanine and cooked potato does not — but a green or sprouted potato keeps it after cooking. Fresh garlic is toxic at about 5 g per kilogram of body weight; garlic powder is three to five times more concentrated per gram, so the same "pinch" is a different dose. Grapes are dangerous and raisins are the same fruit with the water removed, which concentrates what matters.</p>
<p><strong>How much, against what weight.</strong> A dose means nothing without a denominator. The same handful of macadamia nuts is a mild upset for a 40 kg retriever and a neurological case for a 4 kg terrier. This is why every page in this section converts its threshold to grams per kilogram, and then to a real-world portion for a toy, small, medium and large dog.</p>

<h2>The 10% rule, done once</h2>
<p>Whatever the tier, treats belong inside about 10% of daily calories. A 10 kg dog eating roughly 600 kcal a day has a <strong>60 kcal</strong> treat budget — about two and a half carrots, or three-quarters of a cup of blueberries, or one egg. That budget is why a food can be genuinely safe and still be a bad habit: nothing on the everyday list is a substitute for the bowl.</p>
<p>Two places this bites hardest. Dogs on weight-loss plans usually have their treats cut first and their kibble left alone, which is backwards — the treat budget should shrink proportionally with the calorie target. And small dogs hit the ceiling fast: a 3 kg dog has roughly a 20 kcal budget, which is one medium carrot and nothing else that day.</p>
<p>If you want the budget for your own dog rather than for a 10 kg example, the <a href="/tools/dog-food-calculator/">dog food calculator</a> prints the daily calories, the grams that represents and the 10% treat allowance in one line — and it takes the target weight for a diet, which is the number most people get wrong.</p>

<h2>When it stops being a portion question</h2>
<p>Move from reading to calling if any of these is true: the food came from the tier with no safe dose (alcohol, caffeine, chocolate, grapes or raisins, macadamia nuts, xylitol, raw yeast dough); the dog is a puppy, pregnant, elderly, or already unwell; the amount was unknown or clearly larger than a taste; or symptoms have started — vomiting, tremors, wobbliness, a racing heart, or a dog that is suddenly quiet.</p>
<p>Have three things ready before you dial, because the vet will ask for all three: <strong>what it was</strong> (packet in hand beats a guess), <strong>how much</strong>, and <strong>your dog's weight</strong>. Those three numbers decide the treatment. "He ate some gum" cannot be turned into a dose by anyone.</p>
<p>If you want the vet-facing version of this section — the toxic foods that account for most emergency calls, with the mechanism for each — start with <a href="/dog-nutrition/foods-toxic-to-dogs/">foods toxic to dogs</a>. If the question is about quantities rather than safety, <a href="/dog-nutrition/how-much-to-feed-my-dog/">how much to feed my dog</a> works through daily calories by body weight.</p>
""",
        "links": [
            "foods-toxic-to-dogs", "can-dogs-eat-bananas", "how-much-to-feed-my-dog",
            "can-dogs-eat-apples", "can-dogs-eat-watermelon", "can-dogs-eat-cheese",
            "can-dogs-eat-peanut-butter", "can-dogs-eat-carrots", "can-dogs-eat-eggs",
            "can-dogs-eat-chicken", "can-dogs-eat-milk", "can-dogs-eat-strawberries",
            "can-dogs-eat-grapes", "can-dogs-eat-chocolate", "can-dogs-eat-avocado",
            "can-dogs-eat-blueberries", "can-dogs-eat-pumpkin",
            "can-dogs-eat-sweet-potato", "can-dogs-eat-rice",
            "can-dogs-eat-cucumber", "can-dogs-eat-broccoli",
            "can-dogs-eat-green-beans", "can-dogs-eat-pineapple",
            "can-dogs-eat-mango", "can-dogs-eat-oranges", "can-dogs-eat-potato",
            "can-dogs-eat-spinach", "can-dogs-eat-tomato",
            "can-dogs-eat-bread", "can-dogs-eat-popcorn",
            "can-dogs-eat-honey", "can-dogs-eat-yogurt",
            "can-dogs-eat-salmon", "can-dogs-eat-shrimp",
            "can-dogs-eat-peas", "can-dogs-eat-corn",
            "can-dogs-eat-onion", "can-dogs-eat-garlic",
            "can-dogs-eat-macadamia-nuts", "can-dogs-eat-cherries",
            "can-dogs-eat-peaches", "can-dogs-eat-plums",
            "can-dogs-eat-xylitol", "can-dogs-eat-alcohol",
            "can-dogs-eat-caffeine", "can-dogs-eat-raw-dough",
            "can-dogs-eat-almonds", "can-dogs-eat-walnuts",
            "can-dogs-eat-ham", "can-dogs-eat-ice-cream",
        ],
    },
    "dog-care": {
        "slug": "dog-care",
        "nav": "Care & Grooming",
        "title": "Dog Care & Grooming at Home",
        "url": "/dog-care/",
        "description": "Everyday dog care you can do at home: brushing teeth, trimming nails safely, bathing, and cleaning ears — all without turning it into a fight or a fuss.",
        "eyebrow": "DOG CARE",
        "intro": "A little regular handling prevents the big, expensive problems. These guides turn nail trims and tooth brushing into routines your dog tolerates.",
        "links": ["how-to-trim-dog-nails", "how-to-brush-dog-teeth"],
    },
    "cat": {
        "slug": "cat",
        "nav": "Cats",
        "title": "Cat Care Guides — Behaviour, Health & Everyday Problems",
        "url": "/cat/",
        "description": "Practical cat care guides: litter box training, furniture scratching, spraying, hairballs, and night-time meowing — with the medical causes to rule out first.",
        "eyebrow": "CAT CARE",
        "intro": "Cats are not small dogs. Their behavior usually has a reason — stress, territory, or a medical issue — and the fix starts with understanding it.",
        "links": ["cat-litter-training", "cat-not-using-litter-box", "cat-scratching-furniture", "cat-spraying-how-to-stop", "cat-hairballs", "why-does-my-cat-meow-at-night", "how-to-introduce-cats", "cats-fighting-in-same-house", "signs-of-stress-in-cats"],
    },
    "best": {
        "slug": "best",
        "nav": "Reviews",
        "title": "Best Dog Products — Honest, Practical Picks",
        "url": "/best/",
        "description": "Practical, honest picks for dog crates and no-pull harnesses — chosen for safety, fit, and ease of daily use, not marketing hype or affiliate payouts.",
        "eyebrow": "REVIEWS",
        "intro": "We do not test every product on the market. These are the crates and harnesses we would buy for our own dogs, with the trade-offs spelled out.",
        "links": ["best-dog-crate", "best-dog-harness-for-pulling"],
    },
}

HEALTH_DISCLAIMER = (
    "This article is general information, not veterinary advice. If your dog is "
    "in severe distress — labored breathing, a swollen belly, collapse, or "
    "suspected poisoning — contact a veterinarian or emergency clinic right away."
)

# ---------------------------------------------------------------------------
# Articles (cluster pages). 19 seed articles across the pillars above.
# ---------------------------------------------------------------------------
ARTICLES = [
    # ---------------- Dog training ----------------
    {
        "slug": "how-to-crate-train-a-puppy",
        "pillar": "dog-training",
        "title": "How to Crate Train a Puppy: 7-Day Plan and Night Guide",
        "url": "/dog-training/how-to-crate-train-a-puppy/",
        "description": "A crate training plan with the numbers: how long a puppy can hold it at each age, a day-by-day door schedule, and how to tell protest crying from panic.",
        "lede": "Crate training turns on three skills that fail separately: settling, bladder control and being alone. Here is the plan with numbers \\u2014 how long a puppy can hold it at each age, and a seven-day door schedule.",
        "eyebrow": "DOG TRAINING",
        "body": """
        <h2>What crate training actually trains</h2>
        <p>Crate training is not really about the crate. It trains three separate things at once, and a puppy can be fine at one and hopeless at the next:</p>
        <ul>
          <li><strong>Settling</strong> &mdash; the ability to switch off in a small space while nothing is happening, which is the skill a dog needs on a vet table, in a car, or in a hotel room.</li>
          <li><strong>Bladder control</strong> &mdash; a puppy that will not soil its bed will hold on slightly longer each week, which is why house training goes faster with a crate than without one.</li>
          <li><strong>Being alone</strong> &mdash; the crate is where most dogs first practice being out of sight of their people, in short doses that do not tip into panic.</li>
        </ul>
        <p>Three different skills means three different timelines. A puppy that sleeps quietly all night may still scream the moment you leave the room at 10am, and the fix for the second is not more time in the crate at night.</p>
        <div class="callout">The finish line is a dog that walks into the crate on its own and lies down before you close the door. If you are still luring it in at week six, the pace was too fast somewhere.</div>

        <h2>Size it by measurement, not by weight</h2>
        <p>Almost every crate chart is organised by the dog's weight, and almost every one is wrong for somebody: a 12 kg dachshund and a 12 kg whippet need completely different boxes. Measure the dog instead. Two numbers decide the crate:</p>
        <table>
          <tr><th>Dimension</th><th>How to measure</th><th>Crate should be</th></tr>
          <tr><td>Length</td><td>Nose to tail base, standing</td><td>That figure plus 5&ndash;10 cm</td></tr>
          <tr><td>Height</td><td>Floor to top of head, standing</td><td>That figure plus 5&ndash;10 cm</td></tr>
          <tr><td>Width</td><td>Twice the shoulder width</td><td>Enough to lie flat on one side</td></tr>
        </table>
        <p>The height figure is the one people get wrong: the dog has to be able to stand without crouching, sit without the top of its head touching the roof, and turn around in one movement. If any of those three is tight, the crate is too small, whatever the label says.</p>
        <p>Too small is obvious. Too large is the mistake nobody warns about: a puppy with room to spare will pick a corner as a bathroom and sleep at the other end, which removes the one natural advantage a crate gives you in house training. That is what the divider is for.</p>

        <h2>The divider is the whole trick</h2>
        <p>Buy the crate the adult dog will need, then use the divider panel to shrink the usable floor to puppy size and move it back as the dog grows. Done this way, one crate covers the whole life of a medium dog:</p>
        <table>
          <tr><th>Age</th><th>Floor space in use</th><th>Divider position</th></tr>
          <tr><td>8&ndash;10 weeks</td><td>Enough to stand, turn and lie flat &mdash; often a third of the crate</td><td>Front third</td></tr>
          <tr><td>4&ndash;5 months</td><td>Half</td><td>Middle</td></tr>
          <tr><td>7&ndash;9 months</td><td>Two-thirds, or the whole crate for a large breed</td><td>Back panel removed</td></tr>
        </table>
        <p>Skip the divider and you buy twice &mdash; a small crate the puppy outgrows in ten weeks, then the real one. If you are still choosing the box itself, sizing by weight and the latch designs that survive an escape artist are covered in our <a href="/best/dog-crate/">dog crate guide</a>; this page assumes the crate is already right.</p>

        <h2>How long a puppy can actually hold it</h2>
        <p>The famous rule is &ldquo;months of age plus one, in hours&rdquo; &mdash; a three-month puppy holds it for four hours. It is a decent rule and it is routinely misused, because it describes a <em>daytime maximum</em> for a puppy that is awake and active, not a night-time target and not a schedule to aim for.</p>
        <table>
          <tr><th>Age</th><th>Daytime, one stretch</th><th>Night-time, one stretch</th><th>What is normal at night</th></tr>
          <tr><td>8&ndash;10 weeks</td><td>1&ndash;2 hours</td><td>3&ndash;4 hours</td><td>1&ndash;2 wake-ups; a 3am trip is expected</td></tr>
          <tr><td>3 months</td><td>2&ndash;3 hours</td><td>4&ndash;5 hours</td><td>Usually one wake-up</td></tr>
          <tr><td>4 months</td><td>3&ndash;4 hours</td><td>5&ndash;6 hours</td><td>Often sleeps through, occasionally not</td></tr>
          <tr><td>5&ndash;6 months</td><td>4&ndash;5 hours</td><td>6&ndash;8 hours</td><td>Should sleep through</td></tr>
          <tr><td>Adult</td><td>4&ndash;6 hours by choice; 8 at a stretch if needed</td><td>8&ndash;10 hours</td><td>Sleeps through</td></tr>
        </table>
        <p>Two things push a puppy below its row on that table: drinking a lot in the hour before bed, and a growth spurt, which temporarily shortens the interval by roughly a week's worth of progress. Two things push it above: a puppy that is asleep rather than restless, and a crate small enough that it will not soil the floor.</p>
        <p>Small breeds and toy breeds mature their bladder control later than the table suggests &mdash; expect the 3-month row to apply at 4 months. Large and giant breeds are the reverse.</p>

        <h2>The first seven days</h2>
        <p>The mistake is to treat week one as &ldquo;getting the puppy used to the closed door&rdquo;. The door is the last variable. Duration and distance are the two you turn, one at a time, and never both in the same session:</p>
        <table>
          <tr><th>Day</th><th>Door</th><th>Where you are</th><th>Session length</th></tr>
          <tr><td>1</td><td>Open, propped</td><td>Sitting beside it</td><td>Meals and chews only; no closing</td></tr>
          <tr><td>2</td><td>Closed, not latched</td><td>Sitting beside it, hand on the door</td><td>5&ndash;10 seconds, 5&ndash;6 times</td></tr>
          <tr><td>3</td><td>Latched</td><td>Sitting beside it</td><td>30 seconds, then 1 minute</td></tr>
          <tr><td>4</td><td>Latched</td><td>Standing, then stepping to the doorway</td><td>2 minutes, three times</td></tr>
          <tr><td>5</td><td>Latched</td><td>In the same room, doing something else</td><td>5 minutes</td></tr>
          <tr><td>6</td><td>Latched</td><td>Out of the room for 30&ndash;60 seconds, back before any protest</td><td>10&ndash;15 minutes total</td></tr>
          <tr><td>7</td><td>Latched</td><td>Elsewhere in the house</td><td>20&ndash;30 minutes</td></tr>
        </table>
        <p>If a session ends in protest, the next one is shorter, not the same length repeated. Returning to the previous day is not a setback &mdash; it is the only way the puppy's experience stays &ldquo;the door closes and nothing bad happens&rdquo;.</p>

        <h2>The first night, hour by hour</h2>
        <p>The first night is its own event, and it fails for predictable reasons. The two that matter most are where the crate is and when the last meal was.</p>
        <ul>
          <li><strong>Last meal three hours before bed</strong>, water available until an hour before. A full bladder at 11pm is the single most common cause of a first night that goes badly.</li>
          <li><strong>Crate beside your bed for the first three to five nights.</strong> Not forever, and not in the room the dog will eventually sleep in. A puppy that can hear you breathing settles in minutes instead of an hour; the move to the hallway happens once nights are quiet, one room at a time.</li>
          <li><strong>Last toilet trip immediately before the door closes</strong>, on lead, boring, no play.</li>
          <li><strong>When it wakes at 3am</strong> &mdash; carry it out if it is small enough, keep the lights low, no talking, no play, toilet, straight back in. A puppy that gets a game at 3am will wake at 3am for months.</li>
          <li><strong>Do not open the door while it is crying.</strong> Wait for the half-second pause between cries, then open. Opening during a cry teaches that crying is the doorbell; opening in the pause teaches that quiet is.</li>
        </ul>

        <h2>Three cries, three different answers</h2>
        <p>&ldquo;Ignore the crying&rdquo; is standard advice and it is wrong roughly a third of the time. The sound tells you which of three things is happening:</p>
        <table>
          <tr><th>Sound</th><th>What it means</th><th>Response</th></tr>
          <tr><td>Rhythmic, steady, starts within two minutes of the door closing, pauses when you speak</td><td>Protest. The puppy is objecting to the door, not suffering.</td><td>Wait it out, then open in a pause. This is the only one to ignore.</td></tr>
          <tr><td>Sudden, urgent, often with circling, scratching at the floor, or a change in posture</td><td>Needs to toilet now</td><td>Out immediately. This is not the cry to train against.</td></tr>
          <tr><td>Escalating for more than ten minutes, panting, drooling, digging at the bars, trying to bite the latch</td><td>Panic, not protest</td><td>Stop. Go back two days in the plan. A dog in this state is not learning to be alone, it is learning that confinement is terrifying.</td></tr>
        </table>
        <p>The third row is the one that separates crate training from cry-it-out. A puppy that panics needs a slower plan, and if it happens every time, company while settling, a shorter duration, or a pen instead of a crate.</p>

        <h2>How much is too much</h2>
        <p>A crate is a management tool, and the limits are about welfare rather than training:</p>
        <ul>
          <li><strong>Puppies:</strong> no single stretch longer than the table above, and no more than three to four hours of crated time in a day outside sleep.</li>
          <li><strong>Adult dogs:</strong> a normal working day &mdash; up to eight hours &mdash; is the ceiling, and only if the dog gets a proper walk before and after. Nine or ten hours a day, five days a week, is not crate training, it is confinement with a routine.</li>
          <li><strong>Beyond that:</strong> a pen or a small room is the honest tool. It gives the dog room to move and still keeps the house safe.</li>
        </ul>

        <h2>Three things that go wrong quietly</h2>
        <p>None of these are training problems, which is why they get missed for weeks:</p>
        <ul>
          <li><strong>A collar left on in the crate.</strong> Tags and buckles catch in bar gaps, and a dog that panics while caught can injure its neck. Collar off before the door closes, every time.</li>
          <li><strong>A blanket over the whole crate.</strong> Covering three sides helps; covering the front as well, in a warm room, turns the crate into an oven. Leave the door end open, and check the temperature inside with your hand after twenty minutes.</li>
          <li><strong>The crate by a radiator, window or exterior wall.</strong> Puppies cannot regulate heat well. A spot that is comfortable to you in a t-shirt is usually right; a spot in direct sun through glass is not.</li>
        </ul>

        <h2>When the crate is the wrong tool</h2>
        <p>Two cases where a crate makes the problem worse rather than better:</p>
        <p><strong>Separation anxiety.</strong> The signature is damage concentrated at the exit &mdash; door frames, window sills, the crate latch itself &mdash; starting within thirty minutes of being left, with drooling and pacing. That is not a dog that needs more crate time. Confinement raises the panic, and the plan is a behavioural one, usually with a vet or a qualified behaviourist.</p>
        <p><strong>An older dog that has never been crated.</strong> A ten-year-old dog with no crate history and a sudden need for confinement is better served by a pen, a baby gate or a dog-proofed room. Crate training works on the first weeks of a habit, not on a decade of the opposite.</p>

        <h2>Bottom line</h2>
        <p>Buy the crate the adult dog needs, shrink it with the divider, and turn duration and distance one at a time. Meals go inside from day one, the door is the last thing you add, and the first three nights happen beside your bed. Most puppies are sleeping through within two to three weeks &mdash; and if the crying escalates rather than settles, the answer is a slower plan, not a longer one.</p>
        """,
        "faq": [
            ("How long does it take to crate train a puppy?", "Most puppies accept the crate within a week and sleep through the night within two to three weeks. An older rescue dog can take longer if it has negative associations to confine."),
            ("Should I cover the crate at night?", "Covering the top and sides helps many dogs feel secure, but leave the door area open for airflow. Stop covering if your dog gets anxious or overheats."),
            ("Is it cruel to crate a dog?", "No — when introduced positively and not overused. A crate should be a voluntary safe space, not a place a dog is locked for eight hours a day."),
            ("How long can a puppy stay in a crate at night?", "Three to four hours at 8-10 weeks, four to five at three months, five to six at four months, and a full night by five to six months. Toy breeds run roughly a month behind those figures. The daytime rule of months-plus-one is a ceiling for an awake puppy, not a night-time target."),
            ("Should the crate be in my bedroom?", "For the first three to five nights, yes \u2014 beside the bed, where the puppy can hear you. A puppy that can hear you settles in minutes rather than an hour. Move the crate one room at a time once the nights are quiet."),
            ("What if my puppy pees in the crate?", "First check the size: if there is room to sleep at one end and toilet at the other, the space is too large and the divider needs to move forward. Then check the interval \u2014 a puppy that soils after 90 minutes is telling you its limit is 90 minutes, not two hours. Never scold; clean with an enzymatic product so the spot stops smelling like a toilet."),
            ("Can I crate a dog while I am at work?", "An adult dog can manage a normal working day of up to eight hours if it gets a walk before and after, but not as a five-day habit stacked on top of no other exercise. For a puppy, no: a four-month-old cannot hold it for a working day, so the options are a mid-day visit, a pen, or a dog-proofed room."),
            ("Will I need a bigger crate as the puppy grows?", "Not if you buy the adult size and use the divider panel. Shrink the usable floor to puppy size at the front, move the divider back at four to five months, and remove it at seven to nine months for a medium dog."),
            ("My puppy screams in the crate \u2014 is that normal?", "Screaming that escalates for more than ten minutes, with panting, drooling or digging at the bars, is panic rather than protest, and the answer is to go back two days in the plan rather than to wait it out. Steady rhythmic crying that pauses when you speak is protest, and that is the one to sit through."),
        ],
        "related": ["how-to-stop-puppy-biting", "how-to-leash-train-a-dog", "why-do-dogs-eat-poop"],
"sources": [
            ("ASPCA — Common Dog Behavior Issues",
             "https://www.aspca.org/pet-care/dog-care/common-dog-behavior-issues"),
            ("American Veterinary Society of Animal Behavior — Position Statements",
             "https://avsab.org/resources/position-statements/"),
            ("Merck Veterinary Manual — Behavior of Dogs",
             "https://www.merckvetmanual.com/dog-owners/behavior-of-dogs"),
        ],
        "disclaimer": "Training advice only. If crate avoidance comes with fear, drooling, or panic, consult a positive-reinforcement trainer or veterinary behaviorist.",
    },
    {
        "slug": "how-to-stop-puppy-biting",
        "pillar": "dog-training",
        "title": "How to Stop Puppy Biting: 5 Levels, Teething, Sleep",
        "url": "/dog-training/how-to-stop-puppy-biting/",
        "description": "Puppy biting is not aggression: it is a brake that gets fitted between 8 and 18 weeks. The five-level mouth scale, the teething calendar and the sleep fix.",
        "lede": "Most puppy biting is a brake that has not been fitted yet \u2014 and it is fitted between 8 and 18 weeks. Here is how to grade the bite, when to end the game, and why the puppy biting hardest at 8pm usually needs a nap.",
        "eyebrow": "DOG TRAINING",
        "body": """
        <h2>Why puppies bite, in one paragraph</h2>
        <p>Puppy biting is not aggression. A puppy has 28 needle teeth arriving in its first eight weeks and a mouth that is its main way of exploring, so it bites harder than it means to because the brake has not been fitted yet. That brake is called bite inhibition, and it is learned almost entirely in a fixed window. Understanding what is being learned, and when, is what turns a frustrating fortnight into a plan.</p>
        <div class="callout warn">Do not hit, hold the muzzle, or shout. Those can make a bold puppy bite harder and a soft one hand-shy, and neither outcome is fixable with more of the same.</div>

        <h2>The window that closes at about 18 weeks</h2>
        <p>Bite inhibition is the ability to control the <em>force</em> of a bite, not the decision to bite. Puppies learn it from littermates: one bites too hard, the game stops, and the biter learns that a hard mouth ends the fun. A puppy that stays with its mother and siblings until eight weeks gets a head start; one separated at six weeks usually needs the lesson taught by hand.</p>
        <p>The window runs from roughly <strong>8 to 18 weeks</strong>. Before it, the mouth is too uncoordinated for the lesson to stick. After it, a dog can still be taught not to bite, but the finer control &mdash; the difference between a mouth that closes on skin and one that stops a centimetre short &mdash; is much harder to install. This is why an adult dog that was never taught as a puppy is a different, more serious problem than a ten-week-old doing the same thing.</p>
        <p>The practical consequence: <strong>teach the soft mouth first, and the no-mouth rule second</strong>. A puppy that has learned to bite gently and then learns not to bite at all is safe. A puppy that is simply forbidden from mouthing anything, before it has any control, is a dog with no brake and no practice.</p>

        <h2>Teething is a calendar, not a phase</h2>
        <p>Most of the biting that appears to get worse at four months is not behavioural regression &mdash; it is the teeth changing. Knowing where you are on this table tells you whether to train or to soothe:</p>
        <table>
          <thead><tr><th>Age</th><th>What is happening in the mouth</th><th>What it looks like</th></tr></thead>
          <tbody>
            <tr><td>3&ndash;4 weeks</td><td>First milk teeth break through</td><td>Nursing, not biting yet</td></tr>
            <tr><td>6&ndash;8 weeks</td><td>All 28 milk teeth in place</td><td>Constant mouthing; sharp, and it hurts</td></tr>
            <tr><td>4 months</td><td>Incisors start to be replaced</td><td>Chewing everything, blood spots on toys</td></tr>
            <tr><td>5&ndash;6 months</td><td>Canines and premolars change; gums sore</td><td>The worst fortnight for mouthing, often with a sudden dislike of hard chews</td></tr>
            <tr><td>6&ndash;7 months</td><td>All 42 adult teeth in place</td><td>Mouthing drops sharply without training</td></tr>
          </tbody>
        </table>
        <p>Two things follow. First, expect a spike at five to six months and do not read it as a training failure. Second, during that fortnight offer <em>softer</em> chews, not harder ones &mdash; a sore gum will refuse a hard nylon bone and then go looking for a chair leg, which is softer.</p>

        <h2>Grade the bite before you correct it</h2>
        <p>&ldquo;Stop biting&rdquo; is the wrong first target, because a puppy cannot go from full-force to nothing in one step. Trainers grade mouthing on a five-point scale, and the goal is to move down one level at a time:</p>
        <table>
          <thead><tr><th>Level</th><th>What you feel</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>1</td><td>Snapping at air, no contact</td><td>Nothing. This is a warning and it is polite.</td></tr>
            <tr><td>2</td><td>Teeth touch skin, no pressure</td><td>Nothing. Reward it later with a calmer game.</td></tr>
            <tr><td>3</td><td>Pressure, no mark</td><td>Yelp once, pause the game for five seconds, resume.</td></tr>
            <tr><td>4</td><td>Pressure that leaves a mark, skin intact</td><td>End the session. Reverse timeout, 20&ndash;30 seconds, then a chew instead.</td></tr>
            <tr><td>5</td><td>Skin broken, or a bite that holds and shakes</td><td>Session over, and this is the level that gets a trainer involved.</td></tr>
          </tbody>
        </table>
        <p>Working this way is faster than treating every mouth as an offence, because it gives the puppy something to aim at. A puppy praised for a level-2 mouth has a reason to offer level 2 again; a puppy corrected for everything learns only that hands are unpredictable.</p>

        <h2>What to do in the moment</h2>
        <ul>
          <li><strong>Say one word, quietly, and stop moving.</strong> A high-pitched yelp mimics a littermate; a shout just adds excitement. If the puppy pauses, the lesson landed.</li>
          <li><strong>Offer the toy before the second bite</strong>, not after. Redirection works as a swap, not as a consolation prize.</li>
          <li><strong>If it comes back for more, leave.</strong> Stand up, step away, stay still for 20&ndash;30 seconds. Attention is the reward, and withdrawing it is the whole mechanism.</li>
          <li><strong>Keep a toy in every room</strong> for the first month. A redirection that needs a walk to the toy box is a redirection that never happens.</li>
          <li><strong>Everyone does the same thing.</strong> One person who allows mouthing resets the lesson for everybody, and puppies learn which person has the rule.</li>
        </ul>

        <h2>Sleep is the variable nobody checks</h2>
        <p>A puppy needs <strong>16 to 20 hours of sleep a day</strong>, in naps of one to two hours. Overtired puppies behave like overtired toddlers: faster, rougher, unable to settle, and completely unresponsive to the training that worked that morning.</p>
        <p>This is why so many biting incidents happen between 7pm and 9pm. The puppy has been awake since 4pm, has had two walks and a visit, and is running on empty. The fix is not a correction, it is a nap &mdash; a chew in the crate or pen, lights low, no conversation. Owners who add a forced afternoon nap usually report the biting halved within a week, without changing any training.</p>
        <p>If a session is escalating and nothing you do is landing, that is the signal to end it rather than to try harder. Put the puppy somewhere quiet with something to chew, and start again after a sleep.</p>

        <h2>Chews by age</h2>
        <p>The right chew changes with the teeth, and the wrong one causes a different problem than biting:</p>
        <table>
          <thead><tr><th>Age</th><th>Good options</th><th>Avoid</th></tr></thead>
          <tbody>
            <tr><td>8&ndash;16 weeks</td><td>Frozen carrot, frozen damp cloth (supervised), soft rubber puppy chew</td><td>Anything harder than a thumbnail &mdash; milk teeth crack</td></tr>
            <tr><td>4&ndash;6 months</td><td>Rubber chew with some give, frozen stuffed toy, dental stick</td><td>Nylon bones and antlers, while the gums are open</td></tr>
            <tr><td>6 months +</td><td>Harder rubber, rope, textured dental chews</td><td>Cooked bones, hooves, anything that splinters or chips a tooth</td></tr>
          </tbody>
        </table>
        <p>The thumbnail test is a rough but reliable field check: if you cannot dent the chew with a fingernail, it is too hard for a puppy with milk teeth.</p>

        <h2>If there are children in the house</h2>
        <p>Most serious puppy-bite incidents involve a child and a puppy doing normal puppy things, so the rules are about geometry rather than discipline:</p>
        <ul>
          <li><strong>No play on the floor at puppy height.</strong> Hands near a puppy's face are the single most common trigger. Play at a table, or with the puppy on a lead.</li>
          <li><strong>Five seconds, then a break.</strong> Short turns keep the puppy under threshold. A ten-minute game is where the escalation happens.</li>
          <li><strong>No running and screaming.</strong> It is the most exciting thing a puppy has ever seen, and it invites chasing and ankle-biting.</li>
          <li><strong>Teach the child to stand still and look away</strong>, not to pull their hand back. Pulling turns a mouth into a chase.</li>
        </ul>

        <h2>What makes it worse</h2>
        <ul>
          <li><strong>Playing tug with hands or sleeves.</strong> It teaches that fabric and skin are fair targets, then punishes the puppy for following the rule you taught.</li>
          <li><strong>Punishing with the hand.</strong> A tap, a muzzle grab or a scruff shake all teach the same thing: hands can be scary. Some puppies get defensive; most get better at avoiding hands, which is not the lesson.</li>
          <li><strong>Ending the game only sometimes.</strong> Inconsistent withdrawal teaches a puppy to persist &mdash; it is a slot machine, not a rule.</li>
        </ul>

        <h2>When biting is not play</h2>
        <p>Three patterns are worth a professional's eyes rather than another week of redirection: a puppy that bites from a <strong>calm, still state</strong> rather than mid-play; a puppy that <strong>guards food or a toy</strong> and bites when approached; and a bite that <strong>holds and shakes</strong> rather than releasing. None of these are common in a young puppy, and all of them are easier to change at four months than at fourteen.</p>
        <p>For the rest &mdash; the mouthing, the ankle-biting, the holes in sleeves &mdash; the trajectory is reliable: it should be clearly fading by five months and largely gone by six to seven. Soft play-mouthing can linger in a dog that was never taught to stop, and it is worth finishing the job rather than waiting it out.</p>
        <p>The two habits that make the first month easier are built elsewhere: a puppy that sleeps enough bites less, and a puppy that has a place to settle learns to switch off. Our <a href="/dog-training/how-to-crate-train-a-puppy/">crate training plan</a> covers the settling side, and <a href="/dog-training/how-to-leash-train-a-dog/">leash training</a> covers the other half of the same month.</p>
        """,
        "faq": [
            ("At what age do puppies stop biting?", "Most puppies stop hard mouthing by 5 to 6 months, once adult teeth are in and bite inhibition is learned. Soft play-mouthing may linger longer."),
            ("How do I stop my puppy from biting me?", "The reliable fix is redirection plus a reverse timeout: the instant teeth touch skin, say a calm ouch, offer a toy, and if it keeps biting, stand up and step away for 20-30 seconds. Consistency from everyone in the home is what makes it work."),
            ("Why does my puppy bite my ankles when I walk?", "It is herding and chase instinct plus boredom. Stop moving, redirect to a toy, and give more exercise and mental games."),
            ("Is puppy biting a sign of aggression?", "Usually no. In young puppies it is teething and play, not real aggression. The exception is a puppy that growls or snaps from a calm state, which deserves a trainer's assessment."),
            ("Should I use a bitter spray?", "It can help as a backup, but the core fix is redirection and withdrawal of attention. Sprays alone rarely solve the habit."),
            ("How long does the puppy biting phase last?", "Hard mouthing should fade by 5-6 months as adult teeth come in. Gentle play-mouthing may continue but should not hurt."),
            ("What if my puppy breaks skin when biting?", "Clean the wound and watch it. A single playful nip that breaks skin is common, but if bites get harder, more frequent, or come with a growl from a calm state, see a qualified trainer."),
            ("Do puppies grow out of biting?", "Most do, with consistent guidance. Without redirection they can learn that biting is how to get attention, so teaching bite inhibition early matters."),
            ("Why is my puppy suddenly biting more at five months?", "Teeth. The canines and premolars are changing and the gums are sore, which is also why a puppy that liked hard chews suddenly refuses them. Expect two rough weeks around five to six months and offer softer chews rather than harder ones."),
            ("Should I let my puppy mouth my hand at all?", "Yes, in the early weeks, at level 1 or 2 on the five-point scale \u2014 snapping at air or teeth touching without pressure. That is how bite inhibition gets practised. What you stop is pressure: level 3 and above ends the game for 20-30 seconds."),
        ],
        "related": ["how-to-crate-train-a-puppy", "how-to-leash-train-a-dog", "dog-not-eating-but-drinking-water"],
        "sources": [
            ("American Veterinary Society of Animal Behavior — Position Statements",
             "https://avsab.org/resources/position-statements/"),
            ("ASPCA — Common Dog Behavior Issues",
             "https://www.aspca.org/pet-care/dog-care/common-dog-behavior-issues"),
            ("Merck Veterinary Manual — Behavior of Dogs",
             "https://www.merckvetmanual.com/dog-owners/behavior-of-dogs"),
        ],
        "experts": [
            "The board-certified behaviourists of the American Veterinary Society of Animal Behavior (AVSAB)",
            "The animal behaviour specialists at the ASPCA",
        ],
        "disclaimer": "Behavior guidance only. A puppy that breaks skin, growls, or snaps from a calm state should be assessed by a qualified trainer.",
    },
    {
        "slug": "how-to-leash-train-a-dog",
        "pillar": "dog-training",
        "title": "How to Leash Train a Dog — Loose Lead in Six Weeks",
        "url": "/dog-training/how-to-leash-train-a-dog/",
        "description": "Loose-leash walking is a taught skill, not obedience. The stop-and-turn method, why tightening the lead teaches pulling, and a six-week plan that works.",
        "lede": "A dog pulls because pulling works. The fix is not a firmer correction — it is making a loose lead the only way forward.",
        "eyebrow": "DOG TRAINING",
        "body": """
        <h2>Why dogs pull, in one sentence</h2>
        <p>A dog pulls because pulling gets it closer to what it wants. Every time a taut lead is rewarded with forward movement, the behaviour is reinforced — and most dogs are reinforced hundreds of times per walk.</p>
        <p>This is the whole mechanism, and it explains why a firmer lead, a louder correction, or a different collar does not fix it. Those add discomfort, but the dog still moves forward while pulling, so the lesson is unchanged.</p>

        <h2>Before you train anything: spend the energy</h2>
        <p>A dog that has been in the house for ten hours has a full tank. Expecting a trained walk from an untrained, over-aroused dog is setting both of you up to fail.</p>
        <p>Fifteen minutes of fetch, a sniff-heavy decompression walk on a long line, or a food-scatter in the garden before the training walk changes the whole session. This is not a trick — a dog below its arousal threshold can learn; one above it cannot.</p>

        <h2>Equipment: what to use and what to avoid</h2>
        <table>
          <thead><tr><th>Equipment</th><th>Verdict</th><th>Reason</th></tr></thead>
          <tbody>
            <tr><td>Fixed-length lead, 1.5–2 m</td><td>Best for training</td><td>Consistent length, no hand-burning, clear signal</td></tr>
            <tr><td>Y-shaped harness</td><td>Good</td><td>Does not press on the throat; comfortable for a dog that still pulls sometimes</td></tr>
            <tr><td>Flat collar</td><td>Fine for a dog that already walks well</td><td>Not for a determined puller — it presses on the trachea</td></tr>
            <tr><td>Retractable lead</td><td>Avoid during training</td><td>Constant tension teaches pulling, and the thin cord causes serious injuries</td></tr>
            <tr><td>Choke, prong or shock collar</td><td><strong>Avoid</strong></td><td>Associated with increased stress, fear and aggression, and they suppress rather than teach</td></tr>
          </tbody>
        </table>
        <p>The evidence on aversive collars is worth knowing: studies find higher rates of stress signals and increased aggression in dogs trained with them, and the behavioural suppression they produce often reappears as reactivity later. A harness and a bag of high-value treats will get further.</p>

        <h2>The core method: stop and turn</h2>
        <p>This is the technique that works on almost every dog, and it is almost aggressively simple.</p>
        <p><strong>1. Start walking.</strong> Lead loose, treat in hand at your side.</p>
        <p><strong>2. The moment the lead goes taut, stop.</strong> Not when the dog has been pulling for ten metres — the instant tension appears. Stand still and wait.</p>
        <p><strong>3. Wait for the dog to look back or step toward you.</strong> Any release of tension is the signal. Do not reel the dog in.</p>
        <p><strong>4. Mark and reward.</strong> Say "yes" the moment the lead slackens, then treat at your leg — the position you want the dog to occupy.</p>
        <p><strong>5. Walk on.</strong> Forward movement is the reward too, and it is the one the dog actually wants.</p>
        <p><strong>6. If the dog pulls again in three steps, stop again.</strong> In the first sessions you may cover twenty metres in ten minutes. That is normal, and it is the fastest route to a dog that walks properly.</p>

        <h2>Add the turn</h2>
        <p>For a dog that leans into the lead and will not stop pulling, add a direction change: the moment the lead tightens, say "this way" in a bright voice, turn 180 degrees and walk off in the other direction. The dog learns that tension means the walk changes direction, and that paying attention to you is what keeps things moving.</p>
        <p>Do not yank. The turn is the consequence; the lead should never jerk the dog's neck.</p>

        <h2>Reward the position, not just the behaviour</h2>
        <p>The most common mistake in loose-lead training is rewarding at the wrong place. If you call the dog to you and treat in front of your body, the dog learns to walk in front and look back. If you treat at your left leg, the dog learns that the left leg is where good things happen.</p>
        <p>Keep a handful of treats in the hand nearest the dog's reward position, and deliver low, at leg height, while you are still moving. Standing still to deliver every treat teaches the dog to stop.</p>

        <h2>Six-week plan</h2>
        <table>
          <thead><tr><th>Week</th><th>Where</th><th>Goal</th><th>Session length</th></tr></thead>
          <tbody>
            <tr><td>1</td><td>Living room, no distractions</td><td>Dog can take five steps at your side with a loose lead</td><td>3 × 3 minutes daily</td></tr>
            <tr><td>2</td><td>Garden or hallway</td><td>Ten steps, one turn, no tension</td><td>3 × 5 minutes daily</td></tr>
            <tr><td>3</td><td>Quiet street, low traffic</td><td>Twenty metres with no more than two stops</td><td>2 × 10 minutes daily</td></tr>
            <tr><td>4</td><td>Normal street, some people</td><td>Pass a person at a distance without lunging</td><td>1 × 15 minutes daily</td></tr>
            <tr><td>5</td><td>Street with dogs visible at a distance</td><td>Remain under threshold — able to take a treat and respond</td><td>1 × 20 minutes daily</td></tr>
            <tr><td>6</td><td>Normal walks</td><td>90% of the walk with a loose lead</td><td>Full walks</td></tr>
          </tbody>
        </table>
        <p>Move to the next week only when the current one is reliable. A dog that fails week 3 three times in a row is not ready for week 4 — go back a step and shorten the sessions.</p>

        <h2>The distraction ladder</h2>
        <p>Dogs do not generalise. A dog that walks perfectly in the kitchen has learned "kitchen", not "loose lead". Work up this ladder one rung at a time, and expect to repeat the process at each level:</p>
        <p>Kitchen → hallway → garden → quiet street → street with parked cars → street with people → street with dogs → park → park with squirrels. If the dog fails, you are one rung too high — drop back and build again.</p>

        <h2>Handling the determined puller</h2>
        <p><strong>Use a front-clip harness</strong> as a temporary aid. It redirects forward momentum sideways and reduces the leverage a dog can generate, which makes the training physically possible for a small owner with a large dog. It is a tool for the training period, not a permanent solution.</p>
        <p><strong>Teach a "find it" cue.</strong> Scatter a few treats on the ground when the dog is about to lunge. It breaks the fixed stare that precedes most pulling, and it gives you a second to reposition.</p>
        <p><strong>Avoid the trigger, do not confront it.</strong> A dog that pulls toward other dogs needs distance, not a shorter lead. Standing at the edge of its threshold and feeding while it watches is the standard desensitisation approach — but at a distance where the dog can still eat.</p>

        <h2>When the puppy bites the leash instead of pulling</h2>
        <p>Leash biting is not a different problem from puppy biting, it is the same mouth in a different costume: a moving rope at exactly mouth height is the most interesting thing on the walk. Tension is the reward &mdash; a taut line feels like a tug toy, which is why holding the leash short or pulling back makes it worse rather than better.</p>
        <p>The fix is the same bite-inhibition sequence used for hands, and it moves faster here because you can change the object. Let the line go slack the instant teeth touch it, stop walking, and put something legal in the mouth: a short length of chain or a plastic coil where the clip meets the collar is unrewarding to bite and is the cheapest version of this. Two or three sessions of &ldquo;teeth on the line ends the walk&rdquo; beats weeks of corrections, because the consequence is the thing the puppy actually wanted.</p>
        <p>If the mouthing is not limited to the leash, the five-level bite scale and the teething calendar are in <a href="/dog-training/how-to-stop-puppy-biting/">how to stop puppy biting</a> &mdash; both problems share one window, and it closes at about 18 weeks.</p>
        <h2>What does not work</h2>
        <p><strong>"He'll stop if I just keep walking."</strong> Dragging a dog on a taut lead reinforces pulling, because the dog is still moving forward.</p>
        <p><strong>Correcting with the lead.</strong> A pop on the lead suppresses the behaviour in that moment and teaches the dog that other dogs and people predict discomfort — one of the more reliable routes to reactivity.</p>
        <p><strong>Practising only on real walks.</strong> Real walks are the exam, not the lesson. The lesson happens in three-minute sessions in low-distraction places.</p>
        """,
        "faq": [
            ("How long does it take to leash train a dog?", "With daily short sessions, most dogs walk reasonably on a loose lead in four to six weeks. A dog with a long history of pulling, or a highly distractible breed, takes longer."),
            ("Why does my dog pull on the lead?", "Because pulling works — it moves the dog closer to what it wants. Every step taken while the lead is tight reinforces the behaviour."),
            ("Should I use a choke or prong collar?", "No. Studies link aversive collars to increased stress and aggression, and they suppress behaviour rather than teach a loose lead. A harness and reward-based training works better."),
            ("What is the best harness for a dog that pulls?", "A Y-shaped harness for comfort, or a front-clip harness as a temporary training aid that redirects forward momentum sideways."),
            ("How do I stop my dog pulling towards other dogs?", "Increase distance until the dog can still take a treat and respond, then reward calm behaviour while other dogs are visible. Never shorten the lead and push forward."),
            ("Should I use a retractable lead for training?", "No. A retractable lead keeps constant tension on the dog, which teaches pulling, and the thin cord causes serious injuries."),
            ("My dog walks well at home but pulls outside. Why?", "Dogs do not generalise. A behaviour learned in the kitchen has to be retaught in the garden, on the street, and near other dogs — one level of distraction at a time."),
            ("How long should training sessions be?", "Three to five minutes, three times a day. Short frequent sessions outperform one long one, and they end before the dog loses focus."),
        ],
        "related": ["how-to-trim-dog-nails", "why-do-dogs-eat-poop", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA — Common Dog Behavior Issues",
             "https://www.aspca.org/pet-care/dog-care/common-dog-behavior-issues"),
            ("Merck Veterinary Manual — Dog Owners: Behavior of Dogs",
             "https://www.merckvetmanual.com/dog-owners/behavior-of-dogs"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "Training guidance only. A dog showing aggression on the lead needs an assessment by a qualified behaviourist, not a tighter collar.",
    },


    # ---------------- Dog health ----------------
    {
        "slug": "dog-vomiting-causes",
        "pillar": "dog-health",
        "title": "Dog Vomiting Causes — What's Normal and What's Urgent",
        "url": "/dog-health/dog-vomiting-causes/",
        "description": "Why dogs throw up, when a single vomit is no big deal, the red-flag symptoms that mean a vet visit right now, and how to tell upset from something serious.",
        "lede": "A dog that vomits once, then acts normal, is usually fine. Vomiting paired with lethargy, repeated episodes, or a swollen belly is a different story.",
        "eyebrow": "DOG HEALTH",
        "body": """
        <h2>First, decide: is this vomiting or regurgitation?</h2>
        <p>These are different events and they point at different problems. Getting the label right changes what you should do tonight.</p>
        <table>
          <thead><tr><th></th><th>Vomiting</th><th>Regurgitation</th></tr></thead>
          <tbody>
            <tr><td>Effort</td><td>Active — retching, abdominal heaving, drooling first</td><td>Passive — food simply appears, often with no warning</td></tr>
            <tr><td>Timing</td><td>Variable</td><td>Usually within 30 minutes of eating</td></tr>
            <tr><td>Content</td><td>Digested or partly digested, bile-stained, may be liquid</td><td>Undigested food, still recognisable, often tube-shaped</td></tr>
            <tr><td>Usual cause</td><td>Stomach or intestinal disease, toxin, systemic illness</td><td>Eating too fast, oesophageal problem, megaoesophagus</td></tr>
          </tbody>
        </table>
        <p>Regurgitation after a fast meal is usually managed with a slow feeder and smaller, more frequent meals. Regurgitation that happens repeatedly, or with weight loss, is an oesophageal problem and needs a vet.</p>

        <h2>Read the vomit before you clean it up</h2>
        <p>It is unpleasant advice, but the content is diagnostic information your vet will ask about — and photographing it on a phone is the fastest way to answer those questions later.</p>
        <table>
          <thead><tr><th>What you see</th><th>Usually means</th><th>How urgent</th></tr></thead>
          <tbody>
            <tr><td>Yellow or greenish bile, often in the morning</td><td>Empty stomach — bilious vomiting syndrome, common in dogs fed once a day</td><td>Not urgent; try splitting meals</td></tr>
            <tr><td>White foam or froth</td><td>Stomach acid and swallowed air; often early in an episode</td><td>Watch</td></tr>
            <tr><td>Undigested food, once</td><td>Overeating or eating too fast</td><td>Not urgent</td></tr>
            <tr><td>Grass</td><td>Often incidental — dogs eat grass and then vomit; not a sign of illness on its own</td><td>Watch</td></tr>
            <tr><td>Fresh red blood</td><td>Irritation or ulceration in the upper gut, or a foreign body</td><td><strong>Vet today</strong></td></tr>
            <tr><td>Brown, grainy, like coffee grounds</td><td>Partially digested blood — bleeding in the stomach</td><td><strong>Emergency</strong></td></tr>
            <tr><td>Worms, or long white strands</td><td>Roundworm or tapeworm burden</td><td>Vet, not emergency — bring a sample</td></tr>
            <tr><td>Foreign material — plastic, string, fabric</td><td>Foreign body; string is especially dangerous</td><td><strong>Emergency</strong></td></tr>
          </tbody>
        </table>
        <div class="callout warn">A swallowed linear object — string, tinsel, a sock, a length of rope — is not a "wait and see". It can saw through the intestine as it moves. Never pull it if you see it at the mouth.</div>

        <h2>The frequency rule</h2>
        <p>The single most useful triage question is not what came up, but how many times and how the dog looks between episodes.</p>
        <ul>
          <li><strong>One vomit, then normal energy, normal appetite, normal drinking</strong> — usually nothing. Watch for 12 hours.</li>
          <li><strong>Two or three vomits in a day, dog still bright</strong> — withhold food for 4–6 hours, then small bland meals. Vet if it continues past 24 hours.</li>
          <li><strong>Vomiting more than 3–4 times in a day, or any vomiting with lethargy</strong> — vet visit today.</li>
          <li><strong>Vomiting with a distended, hard, painful belly, or unproductive retching</strong> — emergency, now. See the GDV section.</li>
        </ul>

        <h2>The emergencies that hide inside "just vomiting"</h2>
        <p>Four conditions present as vomiting and kill dogs that wait.</p>
        <p><strong>GDV — gastric dilatation-volvulus.</strong> The stomach fills with gas and twists. Signs: a hard, swollen belly that sounds like a drum, unproductive retching (trying to vomit and bringing up nothing or only foam), restlessness, drooling, rapid deterioration. This is a surgical emergency with a mortality rate that climbs steeply by the hour — a dog with these signs should be in a car, not on a forum.</p>
        <p><strong>Foreign body obstruction.</strong> Vomiting that persists, often after eating or drinking, with a dog that wants to eat but cannot keep anything down. Small dogs and puppies swallow stones, corn cobs, toys and bones.</p>
        <p><strong>Toxin ingestion.</strong> Chocolate, grapes and raisins, xylitol, onions, antifreeze, rodenticide, and human medication. See <a href="/dog-nutrition/foods-toxic-to-dogs/">the toxic foods list</a>. Do not wait for vomiting to start — call a vet or a poison service with the amount and the dog's weight.</p>
        <p><strong>Pancreatitis.</strong> Vomiting plus a hunched posture, abdominal pain, and often a history of a fatty meal. A dog with a pancreatitis history is at risk every time someone leaves a plate within reach.</p>

        <h2>What to do at home (the 12-hour protocol)</h2>
        <p>This applies only to an adult dog that vomited once or twice, is bright, and has no red-flag signs.</p>
        <p><strong>Hour 0–4:</strong> withhold food. Do not withhold water — offer small amounts frequently rather than a full bowl, so a dog that is going to vomit again does not take in a large volume first.</p>
        <p><strong>Hour 4–6:</strong> offer a small bland meal — plain boiled chicken with white rice, or plain boiled rice with a little cottage cheese. A couple of tablespoons, not a bowl.</p>
        <p><strong>Hour 6–24:</strong> if it stays down, two or three more small meals. If it comes back up, stop and call the vet — continuing to feed a dog that cannot keep food down only adds to the risk of aspiration.</p>
        <p><strong>Never</strong> give human anti-nausea medication or painkillers without veterinary instruction. Ibuprofen and paracetamol are toxic to dogs, and metoclopramide dosing is weight-dependent and contraindicated in obstruction — the very case you cannot rule out at home.</p>

        <h2>Checking for dehydration</h2>
        <p>Vomiting dehydrates dogs faster than most owners expect, and puppies and small breeds worse than large ones. Two checks you can do at home:</p>
        <p><strong>Skin tent.</strong> Gently lift the skin over the shoulders and release. It should snap back immediately. If it stays up or returns slowly, the dog is dehydrated.</p>
        <p><strong>Gums.</strong> They should be pink and wet. Pale, dry or tacky gums are a warning sign. Press a finger on the gum until it blanches white and count how long it takes to turn pink again — over two seconds is slow.</p>

        <h2>Causes worth knowing beyond "ate something odd"</h2>
        <p><strong>Chronic low-grade vomiting</strong> — a dog that vomits bile every few mornings, or intermittently for weeks — often has bilious vomiting syndrome, inflammatory bowel disease, or a food intolerance. This is not an emergency but it is not normal either, and it deserves a proper work-up rather than repeated bland diets.</p>
        <p><strong>Vomiting in an unvaccinated or incompletely vaccinated dog</strong> — parovirus is a real possibility and is a fast-moving emergency, particularly in puppies. Bloody diarrhoea plus vomiting plus lethargy is the classic picture.</p>
        <p><strong>Vomiting with increased drinking and urination</strong> — points toward kidney disease, diabetes, or an endocrine problem like Addison's disease. Addisonian crisis can present as vomiting, weakness and collapse and is easy to miss.</p>

        <h2>Prevention that actually works</h2>
        <p><strong>Slow feeders</strong> for dogs that inhale meals — a large part of daily vomiting in healthy dogs is simply eating too fast and drinking immediately afterwards.</p>
        <p><strong>Split the meals.</strong> Two or three smaller meals instead of one large one reduces bilious vomiting and bloat risk.</p>
        <p><strong>Bin discipline.</strong> Most vomiting episodes that reach a clinic start with a bin, a compost heap, or a plate left on a coffee table.</p>
        <p><strong>No sudden food changes.</strong> Transition over 7–10 days, mixing increasing proportions of the new food.</p>
        """,
        "faq": [
            ("Should I feed my dog after vomiting?", "Withhold food for 4–6 hours, keep offering small amounts of water, then give a small bland meal such as boiled chicken and rice. If it stays down, continue small meals over 24 hours."),
            ("When should I worry about my dog vomiting?", "Three or more episodes in a day, vomiting with lethargy, a swollen or painful belly, unproductive retching, blood, or any suspected toxin exposure. Those need a vet now."),
            ("What does yellow vomit mean in dogs?", "Usually bile from an empty stomach, common in dogs fed once a day. Splitting meals often fixes it. Recurrent bile vomiting should still be checked."),
            ("What does brown grainy vomit mean?", "It looks like coffee grounds and indicates partially digested blood from stomach bleeding. That is an emergency."),
            ("What is the difference between vomiting and regurgitation?", "Vomiting is active, with retching and drooling. Regurgitation is passive — undigested food appears soon after eating with no effort, often from eating too fast."),
            ("Is vomiting a sign of parovirus?", "It can be, especially with bloody diarrhea and lethargy in a puppy or an unvaccinated dog. That combination is an emergency."),
            ("Why does my dog vomit every morning?", "Bilious vomiting syndrome — an empty stomach producing bile — is the most common cause. Splitting meals and a late-night snack usually help. Persistent cases need a work-up."),
            ("Can I give my dog human anti-nausea medicine?", "No, not without veterinary instruction. Several human medications are toxic to dogs, and anti-nausea drugs are contraindicated in obstruction, which you cannot rule out at home."),
        ],
        "related": ["dog-not-eating-but-drinking-water", "why-is-my-dog-shaking", "foods-toxic-to-dogs"],
        "sources": [
            ("Merck Veterinary Manual — Digestive Disorders in Dogs",
             "https://www.merckvetmanual.com/dog-owners/digestive-disorders-of-dogs"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
        ],
        "disclaimer": "Health information only, not veterinary advice. Vomiting with lethargy, a distended belly, blood, or unproductive retching is an emergency — contact a vet immediately.",
    },

    {
        "slug": "dog-ear-infection-symptoms",
        "pillar": "dog-health",
        "title": "Dog Ear Infection Symptoms — And What Causes Them",
        "url": "/dog-health/dog-ear-infection-symptoms/",
        "description": "Head shaking, smell and discharge are the classic signs, but a head tilt means something deeper. How to tell outer, middle and inner ear disease apart.",
        "lede": "Ear infections are one of the most common reasons dogs visit a vet. The signs are recognisable — but a head tilt or loss of balance is a different, more serious problem.",
        "eyebrow": "DOG HEALTH",
        "body": """
        <h2>The signs, ranked by how often they appear</h2>
        <table>
          <thead><tr><th>Sign</th><th>What it suggests</th></tr></thead>
          <tbody>
            <tr><td>Head shaking, or scratching at one ear</td><td>The most common first sign of outer ear inflammation</td></tr>
            <tr><td>An unpleasant smell from the ear</td><td>Yeast or bacterial overgrowth</td></tr>
            <tr><td>Redness and swelling of the ear flap</td><td>Inflammation; the flap itself may be involved</td></tr>
            <tr><td>Discharge — brown, yellow, or black</td><td>Colour helps narrow the cause (see below)</td></tr>
            <tr><td>Whining when the ear is touched</td><td>Pain — the ear canal is inflamed</td></tr>
            <tr><td>Rubbing the side of the head along furniture</td><td>Itching, often allergic</td></tr>
            <tr><td><strong>Head tilt</strong></td><td><strong>Middle or inner ear, or a vestibular problem — more serious</strong></td></tr>
            <tr><td><strong>Loss of balance, circling, falling</strong></td><td><strong>Inner ear or vestibular disease — see a vet promptly</strong></td></tr>
            <tr><td><strong>Drooping eyelid or lip on one side</strong></td><td><strong>Facial nerve involvement — middle ear disease</strong></td></tr>
          </tbody>
        </table>
        <p>The bottom three rows are the ones that change the urgency. A dog with a smelly ear has an outer ear infection. A dog with a head tilt has something deeper, and the difference is not cosmetic.</p>

        <h2>What the discharge colour tells you</h2>
        <table>
          <thead><tr><th>Discharge</th><th>Most likely cause</th></tr></thead>
          <tbody>
            <tr><td>Dark brown or black, crumbly, like coffee grounds</td><td>Ear mites — especially in a young dog, and intensely itchy</td></tr>
            <tr><td>Brown, waxy, with a sweet or musty smell</td><td>Yeast (<em>Malassezia</em>) overgrowth — very common</td></tr>
            <tr><td>Yellow or greenish pus</td><td>Bacterial infection</td></tr>
            <tr><td>Reddish-brown, wet</td><td>Mixed infection, or chronic change to the canal</td></tr>
            <tr><td>Clear fluid, or none at all but the ear is painful</td><td>Early inflammation, foreign body, or allergy</td></tr>
          </tbody>
        </table>
        <p>None of this replaces a swab. Yeast and bacteria look nothing alike under a microscope and are treated with completely different drugs — guessing wastes weeks and lets the canal thicken, which makes the next infection harder to treat.</p>

        <h2>Outer, middle and inner: why the distinction matters</h2>
        <p><strong>Otitis externa</strong> — the outer canal. By far the most common. Itchy, smelly, uncomfortable but not dangerous. Most cases resolve with the right cleaning and the right medication.</p>
        <p><strong>Otitis media</strong> — the middle ear, behind the eardrum. Usually an extension of an untreated outer infection, sometimes a polyp or a grass seed. Signs include head tilt, pain when the mouth is opened, and sometimes facial nerve weakness on that side. It needs longer treatment and often imaging.</p>
        <p><strong>Otitis interna</strong> — the inner ear, which contains the balance organ. Signs are head tilt, nystagmus (the eyes flickering side to side), circling, falling, and sometimes vomiting. This is a neurological problem, not a hygiene problem.</p>
        <div class="callout warn">A head tilt that appears suddenly, with eyes flickering or the dog unable to walk straight, is a vet visit today. It may be an inner ear infection, but it can also be vestibular disease, a stroke-like event, or a toxin — and those look similar from the outside.</div>

        <h2>Why you should not just use leftover ear drops</h2>
        <p>This is the most important practical warning on this page.</p>
        <p>Some ear medications contain ingredients that are safe on an intact eardrum and <strong>damaging if the eardrum is ruptured</strong>. You cannot see whether the eardrum is intact without an otoscope, and chronic or severe infections rupture it more often than owners expect. Instilling an ototoxic drug into a middle ear can cause permanent hearing loss and worsen the vestibular signs.</p>
        <p>There is a second reason: the wrong drug for the organism. An antibacterial given for a yeast infection does nothing except select for resistant bacteria, and by the time the dog reaches the clinic the infection is established and the canal is swollen shut.</p>

        <h2>The underlying cause is the real problem</h2>
        <p>Most recurrent ear infections in dogs are not primarily ear problems. Something else keeps inflaming the canal, and until that is addressed the infections return every few months.</p>
        <ul>
          <li><strong>Allergy</strong> — environmental or food allergy is the single most common underlying cause of recurrent otitis in dogs. If the ears are involved along with paws, face and groin, think allergy first.</li>
          <li><strong>Anatomy</strong> — floppy ears and hair growing inside the canal trap moisture and reduce airflow. Cocker spaniels, basset hounds, poodles and schnauzers are over-represented.</li>
          <li><strong>Hypothyroidism</strong> — an underactive thyroid predisposes to ear disease, along with weight gain and lethargy. Worth testing in a dog with recurrent otitis and other compatible signs.</li>
          <li><strong>Foreign bodies</strong> — grass seeds, especially in summer. A dog that was fine yesterday and is now violently shaking its head may have a seed in the canal.</li>
          <li><strong>Swimming and bathing</strong> — moisture left in the canal is a culture medium. Drying the ears after water contact helps.</li>
          <li><strong>Polyps or tumours</strong> — in older dogs with a one-sided, non-responsive infection, the vet will look for a mass.</li>
        </ul>

        <h2>How to clean an ear properly</h2>
        <p><strong>Use a dog-specific ear cleaner</strong>, not water, not vinegar, not alcohol, not hydrogen peroxide. Vinegar and alcohol sting inflamed tissue, and peroxide damages the delicate lining.</p>
        <p><strong>Fill, massage, let the dog shake.</strong> Squeeze cleaner into the canal, massage the base of the ear for a few seconds (you will hear it squelch), then stand back and let the dog shake it out. Wipe the visible part of the flap with cotton wool.</p>
        <p><strong>Do not push cotton buds down the canal.</strong> You will pack debris against the eardrum. The canal is L-shaped and you cannot see round the bend.</p>
        <p><strong>Do not clean a painful ear.</strong> If the dog cries when the ear is touched, cleaning at home will hurt and may make it worse. That ear needs a vet and probably pain relief first.</p>

        <h2>When it is urgent</h2>
        <ul>
          <li>Sudden head tilt, nystagmus, circling or falling.</li>
          <li>Facial droop on one side, or inability to close the eye.</li>
          <li>A soft, fluid-filled swelling on the ear flap — an aural haematoma, which forms when a dog shakes violently and bursts a vessel.</li>
          <li>Severe pain, or the dog will not let the head be touched at all.</li>
          <li>Any ear problem in a dog that is also off food and lethargic.</li>
        </ul>
        """,
        "faq": [
            ("What are the first signs of an ear infection in dogs?", "Head shaking, scratching at one ear, an unpleasant smell, redness of the ear flap and discharge. Pain when the ear is touched is common."),
            ("When is an ear infection an emergency?", "A sudden head tilt, eyes flickering side to side, loss of balance, circling, or facial droop on one side. Those suggest middle or inner ear involvement and need prompt veterinary attention."),
            ("Can I use human ear drops on my dog?", "No. Some ingredients are toxic to the inner ear if the eardrum is ruptured, which you cannot see at home. Wrong-drug treatment also lets the infection establish."),
            ("Why does my dog keep getting ear infections?", "Recurrence usually means an underlying cause: allergy, ear anatomy, hypothyroidism, or moisture from swimming. Until that is treated, the infections return."),
            ("How do I clean my dog's ears?", "Use a dog-specific ear cleaner: fill the canal, massage the base, let the dog shake, then wipe the flap with cotton wool. Never push cotton buds into the canal."),
            ("What does brown ear discharge mean in dogs?", "Dark brown crumbly discharge suggests ear mites, especially in a young intensely itchy dog. Brown waxy discharge with a musty smell more often means yeast."),
            ("Are ear infections contagious to other pets?", "Bacterial and yeast infections are not contagious. Ear mites are — they spread readily between pets in the same household, so all animals need treating."),
            ("Can ear infections cause a head tilt in dogs?", "Yes. A head tilt indicates middle or inner ear involvement, or a vestibular problem. It is more serious than an outer ear infection and needs a vet."),
        ],
        "related": ["how-to-brush-dog-teeth", "why-is-my-dog-shaking", "how-to-trim-dog-nails"],
        "sources": [
            ("Merck Veterinary Manual — Dog Owners: Ear Disorders",
             "https://www.merckvetmanual.com/dog-owners/ear-disorders-of-dogs"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("ASPCA — Dog Care",
             "https://www.aspca.org/pet-care/dog-care"),
        ],
        "disclaimer": "Health information only, not veterinary advice. A sudden head tilt, loss of balance or facial droop needs prompt veterinary attention.",
    },

    {
        "slug": "dog-not-eating-but-drinking-water",
        "pillar": "dog-health",
        "title": "Dog Not Eating but Drinking Water — Should You Worry?",
        "url": "/dog-health/dog-not-eating-but-drinking-water/",
        "description": "Why a dog may stop eating but keep drinking water — from mild causes like stress to serious illness — and when not eating becomes a true medical emergency.",
        "lede": "A dog that drinks but refuses food for a day is often just under the weather. Skipping food for more than two days, or any lethargy with it, needs a vet.",
        "eyebrow": "DOG HEALTH",
        "body": """
        <h2>The pattern matters more than the skipped meal</h2>
        <p>"Not eating but drinking" is not one condition. It is a pattern with a shortlist of causes, and the combination of <em>normal thirst with no appetite</em> is more informative than either sign alone.</p>
        <p>The distinction that matters clinically: a dog that refuses food but still drinks is usually not dehydrated yet, which buys time. A dog that refuses both is a faster problem. And a dog that drinks <em>much more than usual</em> while not eating is pointing at a specific set of diseases rather than a mild upset.</p>

        <h2>How long a dog can actually go without food</h2>
        <p>Dogs cope with short fasts far better than people assume, and far better than cats do. Cats mobilise fat in a way that can destroy the liver within days; dogs are much more resistant to that. This is why a one-day fast in a healthy adult dog is not itself dangerous.</p>
        <table>
          <thead><tr><th>Dog</th><th>When refusal becomes a vet visit</th><th>Why</th></tr></thead>
          <tbody>
            <tr><td>Puppy under 12 weeks</td><td><strong>12–24 hours</strong>, or two skipped meals</td><td>No reserves, dehydrates fast, and parvovirus is a real risk</td></tr>
            <tr><td>Toy / small breed adult</td><td><strong>24 hours</strong></td><td>Low glycogen reserves; hypoglycaemia risk in the smallest</td></tr>
            <tr><td>Medium / large adult</td><td><strong>48 hours</strong></td><td>Generally tolerant of a fast, but not of an undiagnosed cause</td></tr>
            <tr><td>Senior or chronically ill</td><td><strong>24 hours</strong></td><td>Less reserve, and weight loss is harder to recover from</td></tr>
            <tr><td>Any dog refusing water too</td><td><strong>Immediately</strong></td><td>Dehydration becomes the primary danger, not nutrition</td></tr>
          </tbody>
        </table>
        <p>Those thresholds are about <em>hydration and energy</em>. The reason to see a vet is almost never the fasting itself — it is that the cause behind it might be something that gets worse every day.</p>

        <h2>What "drinking more than usual" points to</h2>
        <p>A dog that stops eating and starts drinking noticeably more is displaying a recognised pattern — polyuria and polydipsia with anorexia. The differential list is short and worth knowing, because it changes how urgently you act.</p>
        <table>
          <thead><tr><th>Condition</th><th>Other signs to look for</th></tr></thead>
          <tbody>
            <tr><td><strong>Kidney disease</strong></td><td>Increased urination, dilute urine, bad breath, weight loss, vomiting</td></tr>
            <tr><td><strong>Diabetes mellitus</strong></td><td>Large volumes of urine, weight loss despite eating previously well, sudden cataracts in older dogs</td></tr>
            <tr><td><strong>Pancreatitis</strong></td><td>Hunched back, abdominal pain, vomiting, recent fatty meal</td></tr>
            <tr><td><strong>Pyometra</strong> (unspayed female)</td><td>Drinking a lot, lethargy, discharge, recent season 2–8 weeks ago — surgical emergency</td></tr>
            <tr><td><strong>Addison's disease</strong></td><td>Waxing and waning lethargy, vomiting, weakness — can present as a crisis</td></tr>
            <tr><td><strong>Fever / infection</strong></td><td>Warm ears and paws, shivering, low energy</td></tr>
            <tr><td><strong>Dental or oral pain</strong></td><td>Drooling, dropping food, chewing on one side, bad breath</td></tr>
            <tr><td><strong>Nausea</strong></td><td>Lip licking, swallowing repeatedly, drooling, eating grass</td></tr>
          </tbody>
        </table>
        <p>Two of those are surgical emergencies that hide behind "off his food": pyometra in an unspayed female, and a foreign body obstruction in any dog that also vomits.</p>

        <h2>Four checks you can do at home</h2>
        <p><strong>1. The mouth.</strong> Lift the lip and look at the gums — should be pink and wet, not pale, not brick red. Look for tartar build-up, a broken tooth, a swollen gum, or something stuck across the roof of the mouth. Dental pain is one of the most common and most overlooked reasons a dog stops eating while still drinking normally.</p>
        <p><strong>2. Hydration.</strong> Lift the skin over the shoulders. It should snap back instantly. Slow return means dehydration, which changes the timeline to "today".</p>
        <p><strong>3. Hydration status of the gums.</strong> Press a finger on the gum until it goes white, then count until the colour returns. Over two seconds is slow.</p>
        <p><strong>4. Temperature, if you have a rectal thermometer.</strong> Normal is roughly 38.0–39.2 °C. A fever explains the loss of appetite and the thirst in one reading. Do not guess by feel — ears and noses are unreliable indicators.</p>
        <div class="callout warn">Do not press hard on the abdomen to "check for pain". A dog with an obstruction, an inflamed pancreas or a pyometra can be seriously harmed by a firm hand, and the information you get is not reliable.</div>

        <h2>What actually helps a fussy or nauseous dog eat</h2>
        <p><strong>Warm the food.</strong> Warming to body temperature releases aroma, and smell is what drives a dog's appetite. A few seconds in the microwave, stirred and tested for hot spots.</p>
        <p><strong>Add a small amount of something strong-smelling</strong> — a spoon of plain boiled chicken, a little low-sodium chicken broth with no onion or garlic, or a teaspoon of plain yoghurt. Mixed through, not on top, so the dog cannot pick out only the good part.</p>
        <p><strong>Feed by hand, one piece at a time.</strong> A nauseous dog will often take food from a hand when it will not approach a bowl, because the bowl is now associated with feeling sick.</p>
        <p><strong>Offer a small amount, frequently.</strong> Four small meals are far better than one large one that gets refused entirely.</p>
        <p><strong>Change the texture, not the food.</strong> A little warm water mixed into kibble, or the same food mashed, is less disruptive than switching brands.</p>

        <h2>What not to do</h2>
        <p><strong>Do not cycle through ten different foods.</strong> Offering a new food every few hours teaches a dog to hold out for something better, and it makes a later elimination diet impossible. Pick one option and offer it consistently.</p>
        <p><strong>Do not force food into the mouth.</strong> A nauseous dog that is force-fed is likely to aspirate, and it damages trust at the moment you need cooperation.</p>
        <p><strong>Do not use human appetite stimulants or anti-nausea drugs</strong> without veterinary advice. Dosing is weight-dependent, and some are contraindicated in obstruction.</p>
        <p><strong>Do not assume it will pass because the dog is drinking.</strong> Drinking protects against dehydration; it does nothing about the underlying cause.</p>

        <h2>Keeping a record your vet will thank you for</h2>
        <p>Before you call, write down: how many days of reduced or zero intake; approximate water consumed per day; whether urination has increased; any vomiting or diarrhoea and how often; whether the dog is drinking more than before this started; weight change if you can weigh the dog; and any medication started in the two weeks before the refusal.</p>
        <p>That last item is frequently the answer. Many drugs — antibiotics, NSAIDs, chemotherapy agents, some cardiac medications — cause appetite loss, and the timing is the clue.</p>

        <h2>When it is an emergency</h2>
        <p>Go now, not tomorrow, if any of these are present:</p>
        <ul>
          <li>Refusing water as well as food.</li>
          <li>An unspayed female with a recent season who is drinking a lot and lethargic — possible pyometra.</li>
          <li>Vomiting plus a distended or painful abdomen.</li>
          <li>Collapse, weakness, or inability to stand.</li>
          <li>Pale or white gums.</li>
          <li>A puppy that has skipped two meals, or any dog with bloody diarrhea.</li>
          <li>Known access to a toxin — chocolate, grapes, raisins, xylitol, rodenticide, human medication.</li>
        </ul>
        """,
        "faq": [
            ("How long can a dog go without eating?", "A healthy adult can miss a day or two, but more than 48 hours — or any refusal in a puppy — warrants a vet visit. Refusing water as well is urgent at any age."),
            ("Why is my dog drinking a lot of water but not eating?", "That specific pattern points to kidney disease, diabetes, pancreatitis, pyometra in an unspayed female, fever or an infection. It needs a vet rather than home monitoring."),
            ("Is it normal for a dog to skip a meal?", "An occasional skipped meal in an otherwise bright, drinking adult dog is common and usually harmless. Repeated skipping, or skipping plus lethargy, is not."),
            ("What can I do to get my dog to eat?", "Warm the food, add a small amount of strong-smelling topper mixed through, offer small amounts frequently, and try hand-feeding. Do not cycle through many different foods."),
            ("Should I worry if my dog only eats grass and drinks water?", "Grass eating alone is not a diagnosis. Combined with not eating normal food, it usually indicates nausea — check for other signs and see a vet if it lasts more than a day."),
            ("Can stress stop a dog from eating?", "Yes. A move, a new pet, a boarding stay, or a change in routine commonly causes a day or two of reduced appetite. It should resolve once the stressor settles."),
            ("What if my dog is not eating after surgery or medication?", "Appetite loss for 24 hours after anaesthesia is common. Beyond that, or with any medication started recently, call the vet — many drugs cause nausea and the dose may need adjusting."),
            ("When is not eating an emergency?", "Refusing water too, pale gums, collapse, vomiting with a distended belly, an unspayed female with a recent season who is lethargic and thirsty, or a puppy that has skipped two meals."),
        ],
        "related": ["dog-vomiting-causes", "why-is-my-dog-shaking", "how-much-to-feed-my-dog"],
        "sources": [
            ("Merck Veterinary Manual — Digestive Disorders in Dogs",
             "https://www.merckvetmanual.com/dog-owners/digestive-disorders-of-dogs"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("ASPCA — Dog Care: Nutrition and Feeding",
             "https://www.aspca.org/pet-care/dog-care"),
        ],
        "disclaimer": "Health information only, not veterinary advice. Refusing water, pale gums, collapse, or vomiting with a distended abdomen are emergencies — contact a vet now.",
    },

    {
        "slug": "why-is-my-dog-shaking",
        "pillar": "dog-health",
        "title": "Why Is My Dog Shaking? 8 Common Reasons",
        "url": "/dog-health/why-is-my-dog-shaking/",
        "description": "Dogs shake for many reasons — cold, stress, excitement, pain, nausea, or illness. How to tell harmless shivers from symptoms that need a vet's attention.",
        "lede": "Shaking can be as simple as being cold or as serious as pain or poisoning. The context — other symptoms, body temperature, behavior — tells you which.",
        "eyebrow": "DOG HEALTH",
        "body": """
        <h2>First, name the movement correctly</h2>
        <p>"Shaking" covers at least four different things, and each points somewhere different. Watch for fifteen seconds before you do anything else.</p>
        <table>
          <thead><tr><th>What it looks like</th><th>What it is</th><th>Typical cause</th></tr></thead>
          <tbody>
            <tr><td>Fine, fast whole-body vibration; dog is aware and responsive</td><td><strong>Tremor</strong></td><td>Cold, fear, pain, toxin, metabolic problem</td></tr>
            <tr><td>Rhythmic shivering with hunched posture, ears back</td><td><strong>Shivering</strong></td><td>Cold or anxiety — the two most common and most benign</td></tr>
            <tr><td>Loss of awareness, paddling legs, jaw chomping, urination</td><td><strong>Seizure</strong></td><td>Epilepsy, toxin, brain lesion, low blood sugar</td></tr>
            <tr><td>Head bobs rhythmically up and down, body still, dog fully conscious</td><td><strong>Head tremor</strong></td><td>Idiopathic head tremor syndrome — benign in most cases</td></tr>
          </tbody>
        </table>
        <p>That head tremor distinction saves a lot of unnecessary panic. A dog whose head bobs while it stands normally, walks normally and responds normally is usually showing idiopathic head tremor syndrome — it stops on its own, and it is not a seizure. Video it for the vet rather than rushing in.</p>

        <h2>The benign causes, in order of frequency</h2>
        <p><strong>Cold.</strong> Small breeds, short coats, very old and very young dogs shiver first. Obvious in winter, less obvious after a swim or in an air-conditioned room.</p>
        <p><strong>Anxiety and fear.</strong> Thunder, fireworks, vet visits, a new person in the house. Look for the rest of the body language: tucked tail, ears back, yawning, lip licking, refusing food.</p>
        <p><strong>Excitement.</strong> The full-body quiver before a walk or when you come home. It resolves in minutes and the dog looks happy, not distressed.</p>

        <h2>Pain — the cause most often missed</h2>
        <p>Dogs do not cry out for most pain. They tremble. Chronic pain that shows up as shivering includes:</p>
        <ul>
          <li><strong>Abdominal pain</strong> — hunched back, reluctance to lie down, looking at the flank. Pancreatitis is the classic.</li>
          <li><strong>Back or neck pain</strong> — IVDD in dachshunds and other long-backed breeds; a dog that will not turn its head or yelps when picked up.</li>
          <li><strong>Dental pain</strong> — often missed entirely; a dog that trembles while eating and chews on one side.</li>
          <li><strong>Ear infection</strong> &mdash; head shaking, one ear held lower than the other, a yelp when the flap is touched. An infected ear produces trembling more often than scratching, which is why it gets filed under &ldquo;shivering&rdquo;; the <a href="/dog-health/dog-ear-infection-symptoms/">symptom list</a> separates it from a burst blood vessel in the flap.</li>
          <li><strong>Arthritis</strong> — a senior dog trembling after a walk, or first thing in the morning.</li>
          <li><strong>Anal gland impaction or abscess</strong> — scooting plus trembling plus licking at the rear.</li>
        </ul>
        <p>A useful test: if the trembling started after activity, or it stops when the dog is comfortable and warm on a soft bed, pain is high on the list.</p>

        <h2>Toxins that cause trembling</h2>
        <p>This is the group where waiting costs the dog. Trembling plus vomiting, drooling, unsteadiness or hyperactivity after possible exposure is an emergency call, not a wait-and-see.</p>
        <table>
          <thead><tr><th>Toxin</th><th>Signs beyond trembling</th></tr></thead>
          <tbody>
            <tr><td><a href="/tools/chocolate-toxicity-calculator/">Chocolate (theobromine)</a></td><td>Vomiting, hyperactivity, racing heart, seizures</td></tr>
            <tr><td>Xylitol</td><td>Weakness, collapse, seizures — from hypoglycaemia and liver injury</td></tr>
            <tr><td>Grapes and raisins</td><td>Vomiting, then kidney failure over days</td></tr>
            <tr><td><strong>Pyrethrin / permethrin flea products</strong></td><td>Tremors, drooling, twitching, unsteadiness — <strong>especially when a cat product is applied to a dog</strong></td></tr>
            <tr><td>Metaldehyde (slug pellets)</td><td>Tremors, high temperature, seizures</td></tr>
            <tr><td>Rodenticide</td><td>Bleeding, weakness — tremors less typical but possible</td></tr>
            <tr><td>Human medication — ADHD stimulants, antidepressants, nicotine</td><td>Agitation, tremors, racing heart</td></tr>
          </tbody>
        </table>
        <div class="callout warn">The permethrin one catches people out every year. Some dog flea products and cat flea products look identical, and a concentrated permethrin spot-on meant for a dog can cause severe, sometimes fatal, tremors in a cat — and an accidental high dose in a small dog causes the same picture. Never swap products between species.</div>

        <h2>Metabolic causes</h2>
        <p><strong>Low blood sugar.</strong> Typical in toy breeds and puppies: trembling, weakness, wobbly walking, sometimes collapse. A small dog that trembles before breakfast is the classic presentation. A drop of honey or glucose syrup on the gums buys minutes while you call the vet.</p>
        <p><strong>Fever.</strong> A dog with an infection shivers to raise its temperature — the shivering is the mechanism, not the disease. A thermometer is the only way to tell this from cold.</p>
        <p><strong>Addison's disease.</strong> Underdiagnosed and dangerous. Waxing and waning weakness, vomiting, trembling, and collapse, often triggered by stress. An Addisonian crisis is a genuine emergency that looks like "a dog that keeps going off its legs".</p>
        <p><strong>Electrolyte disturbance</strong> — low calcium or low potassium, from illness or from some medications — produces tremors and muscle twitching.</p>

        <h2>Tremor syndromes specific to dogs</h2>
        <p><strong>Idiopathic head tremor.</strong> Rhythmic vertical or horizontal head bobbing, dog fully conscious and otherwise normal, episodes of minutes. Most common in small breeds and in English bulldogs and Dobermanns. Benign in most cases; video it and show the vet.</p>
        <p><strong>"White shaker dog" syndrome.</strong> Generalised tremor in small white breeds — Maltese, West Highland whites, Spitz types — typically young adults. It is a steroid-responsive inflammatory condition and generally improves well with treatment. It looks alarming and is one of the more treatable causes.</p>
        <p><strong>Senile tremor and cognitive change.</strong> Older dogs can develop mild tremor alongside the other signs of cognitive dysfunction — pacing, staring at walls, reversed day and night. Worth a vet visit, and worth asking about cognitive support.</p>

        <h2>The 60-second assessment</h2>
        <p><strong>Is the dog aware and responsive?</strong> If yes, it is a tremor, not a seizure.</p>
        <p><strong>Take the temperature.</strong> Around 38.0–39.2 °C is normal. High means fever or a toxin; low means shock or cold. Do not judge by the ears.</p>
        <p><strong>Check the gums.</strong> Pink and wet is normal. Pale, grey or brick red is a reason to go now.</p>
        <p><strong>Look at the pupils.</strong> Equal and responsive is reassuring. Pinpoint or widely dilated and unresponsive is not.</p>
        <p><strong>Watch for a trigger.</strong> Did this start after a walk, a meal, a flea treatment, a thunderstorm, or when you came home? The answer usually names the cause.</p>

        <h2>What to do, by scenario</h2>
        <p><strong>Cold or anxious, otherwise normal:</strong> warm the dog, reduce the stressor, and observe. If it resolves within minutes and the dog behaves normally, nothing more is needed.</p>
        <p><strong>Trembling plus pain signs:</strong> vet visit today. Do not give human painkillers — ibuprofen and paracetamol are toxic to dogs, and the wrong painkiller can worsen an abdominal problem.</p>
        <p><strong>Trembling plus vomiting, drooling or unsteadiness:</strong> emergency. Bring the packaging of anything the dog may have eaten.</p>
        <p><strong>Full seizure — loss of awareness, paddling:</strong> do not restrain the dog or put anything in its mouth. Clear the area, time the episode, keep it cool, and call the vet. A seizure lasting over five minutes, or more than two in 24 hours, is an emergency.</p>
        """,
        "faq": [
            ("Why is my dog shaking but acting normal?", "Excitement, mild cold, or stress can cause shivering with normal behaviour. If it passes quickly and the dog is otherwise well, it is usually nothing."),
            ("Why is my dog trembling for no reason?", "There is always a reason — cold, pain, nausea, low blood sugar, fever or a toxin. If the trembling is persistent and you cannot identify a trigger, get the dog examined."),
            ("Is head bobbing a seizure in dogs?", "Usually not. Idiopathic head tremor looks like rhythmic head bobbing while the dog stays fully conscious and otherwise normal. Video it for the vet."),
            ("Can flea treatment make a dog shake?", "Yes. Permethrin and pyrethrin products cause tremors, drooling and unsteadiness, especially at high doses or in small dogs. Never use a cat product on a dog."),
            ("Why does my small dog shake in the morning?", "Possible low blood sugar. Toy breeds and puppies have small glycogen reserves — trembling before breakfast is the classic sign. Feed more frequent small meals and have it checked."),
            ("When is dog shaking an emergency?", "Trembling with vomiting, drooling or unsteadiness after possible toxin exposure, a seizure lasting over five minutes, collapse, pale gums, or trembling with a distended abdomen."),
            ("Do dogs shake when they are in pain?", "Yes — trembling is one of the main ways dogs show pain, especially abdominal, back, dental and joint pain. Dogs rarely cry out."),
            ("Why does my old dog shake?", "Arthritis, dental pain, muscle weakness, cognitive dysfunction, or a metabolic problem. In a senior dog, persistent trembling should always be examined rather than put down to age."),
        ],
        "related": ["dog-vomiting-causes", "dog-not-eating-but-drinking-water", "foods-toxic-to-dogs"],
        "sources": [
            ("Merck Veterinary Manual — Dog Owners: Introduction",
             "https://www.merckvetmanual.com/dog-owners"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "Health information only, not veterinary advice. Trembling with vomiting, collapse, pale gums or a seizure over five minutes is an emergency — contact a vet now.",
    },

    {
        "slug": "why-do-dogs-eat-grass",
        "pillar": "dog-health",
        "title": "Why Do Dogs Eat Grass? The Evidence, Not the Myth",
        "url": "/dog-health/why-do-dogs-eat-grass/",
        "description": "The idea that dogs eat grass to settle an upset stomach is mostly wrong. What the research actually shows, and the real risks grass carries in summer.",
        "lede": "Most dogs that eat grass are perfectly healthy, and most do not vomit afterwards. The stomach-upset theory is the popular one and the weakest one.",
        "eyebrow": "DOG HEALTH",
        "body": """
        <h2>The popular explanation does not hold up</h2>
        <p>Almost every owner has been told that dogs eat grass because their stomach is upset. It is a tidy theory, and the evidence does not support it.</p>
        <p>A survey of more than 1,500 dog owners found that grass eating was reported in a large majority of dogs, that only a small minority showed any sign of illness before eating grass, and that most dogs did not vomit afterwards. If grass eating were a response to nausea, you would expect the opposite pattern: sick dogs, frequently.</p>
        <p>What the data actually supports is simpler — grass eating is normal canine behaviour, it is common in well dogs, and in most cases it means nothing at all.</p>

        <h2>Why dogs might eat grass</h2>
        <p>No single explanation has been proven. The candidates, in rough order of how much support each has:</p>
        <table>
          <thead><tr><th>Explanation</th><th>How much evidence</th><th>Comment</th></tr></thead>
          <tbody>
            <tr><td>Normal foraging behaviour, inherited from wild canids</td><td>Moderate</td><td>Wolves and wild canids eat grass; stomach content analysis shows it regularly</td></tr>
            <tr><td>Dietary fiber — the dog is seeking roughage</td><td>Moderate</td><td>Plausible, and a fiber-poor diet is worth reviewing if it is constant</td></tr>
            <tr><td>Taste and texture — young spring grass is sweet</td><td>Reasonable</td><td>Explains why some dogs are picky about which grass</td></tr>
            <tr><td>Boredom or displacement behaviour</td><td>Reasonable</td><td>Common in dogs left in a yard for long periods</td></tr>
            <tr><td>Nausea relief</td><td><strong>Weak</strong></td><td>The popular explanation, and the one the surveys argue against</td></tr>
            <tr><td>Self-medication against intestinal worms</td><td>Very weak</td><td>Repeated online; no meaningful evidence</td></tr>
          </tbody>
        </table>
        <p>The nausea idea is not completely impossible — grass can irritate the stomach lining, and some dogs do vomit after eating a lot of it. But that is grass causing the vomiting, not the dog eating grass because it feels sick.</p>

        <h2>When grass eating is actually a signal</h2>
        <p>It stops being normal when it comes with other signs. Worth a vet visit:</p>
        <ul>
          <li><strong>Eating grass and vomiting repeatedly</strong> — especially if the dog also seems uncomfortable or refuses food.</li>
          <li><strong>Eating grass plus a swollen or painful abdomen</strong> — possible bloat, which is an emergency.</li>
          <li><strong>Pica</strong> — eating soil, stones, plastic, fabric or wood alongside grass. This can indicate anaemia, a mineral deficiency, gastrointestinal disease or a behavioural problem, and it needs investigation.</li>
          <li><strong>Weight loss despite a good appetite</strong> — malabsorption or a parasitic burden.</li>
          <li><strong>Grass eating that starts suddenly in an adult dog</strong> — a change in established behaviour is always worth noting.</li>
        </ul>

        <h2>The real danger is not the grass — it is what is on it</h2>
        <p>This is the part that matters practically, and the part that most articles skip.</p>
        <p><strong>Herbicides and pesticides.</strong> A treated lawn is a low-dose toxin exposure every time the dog grazes. Weedkiller, fertiliser granules and insecticide are all worth keeping a dog off for the interval stated on the label — usually longer than people wait.</p>
        <p><strong>Slug pellets (metaldehyde).</strong> Extremely attractive to dogs, extremely toxic, and scattered at ground level exactly where a grass-eating dog's nose goes. Tremors, high temperature and seizures follow quickly. This is one of the more common serious poisonings in garden dogs, and it is entirely preventable by not using the product.</p>
        <p><strong>Foxtail grass.</strong> In summer, the seed heads of foxtail and similar grasses harden into barbed awns that work their way into ears, noses, eyes, paw pads and even the skin between toes — and they only travel inward, because of the barbs. A dog that suddenly shakes its head, sneezes violently, or licks obsessively at a paw after walking in long grass may have a foxtail. Removal often needs sedation. This is a genuine seasonal emergency and the reason to keep dogs out of long dry grass in late summer.</p>
        <p><strong>Ticks.</strong> Long grass is where they wait. A grass-eating dog puts its face directly into the habitat.</p>

        <h2>What to do about it</h2>
        <p><strong>If the dog is healthy and eats a bit of grass:</strong> nothing. Really — nothing. It is not a problem to solve.</p>
        <p><strong>If it is constant:</strong> review the diet for fiber content, and consider whether the dog is bored. A higher-fiber food or a vegetable addition to the bowl is a cheap trial. Increase exercise and enrichment if the dog spends long stretches alone in a yard.</p>
        <p><strong>If you want to offer grass safely:</strong> grow a tray of oat grass or wheatgrass indoors, or buy cat grass. It is cheap, it is clean, and it removes the pesticide and foxtail variables entirely. Many dogs that graze outdoors will happily use an indoor tray.</p>
        <p><strong>If the dog vomits after every grass session:</strong> that is worth a vet visit, because a dog that is repeatedly irritating its stomach is either eating too much of it or has an underlying stomach issue.</p>

        <h2>The short version</h2>
        <p>Grass eating in a well dog is not a symptom, not a mystery, and not something to treat. The stomach-upset theory is the one everybody repeats and the one the evidence least supports. Keep the dog off treated lawns and out of long dry grass in late summer, offer a clean indoor tray if you want to indulge it, and spend your worry on the things that are actually dangerous.</p>
        """,
        "faq": [
            ("Why does my dog eat grass?", "Most likely normal foraging behaviour, possibly seeking fiber or because young grass tastes sweet. The popular 'upset stomach' explanation is not supported by the survey evidence — most grass-eating dogs are healthy and do not vomit."),
            ("Does eating grass mean my dog is sick?", "Usually not. Most dogs that eat grass show no other signs of illness. It becomes a concern if it comes with repeated vomiting, a painful abdomen, weight loss, or eating non-food items like stones and plastic."),
            ("Why does my dog vomit after eating grass?", "Grass irritates the stomach lining, especially in quantity. That means the grass caused the vomiting, not that the dog ate grass because it felt sick."),
            ("Is it safe for dogs to eat grass?", "The grass itself is harmless. The risks are herbicides, pesticides, slug pellets, ticks and foxtail awns, all of which are on the grass rather than in it."),
            ("What is a foxtail and why is it dangerous?", "A grass seed head with barbed awns that only travel inward. They lodge in ears, noses, eyes and paws and often need sedation to remove. Keep dogs out of long dry grass in late summer."),
            ("Can I grow grass for my dog indoors?", "Yes — oat grass or wheatgrass trays are cheap and remove the pesticide and foxtail risks entirely. Many dogs use an indoor tray readily."),
            ("Should I stop my dog eating grass?", "Not if the dog is healthy. If it is constant, review dietary fiber and check for boredom. Keep the dog off treated lawns and away from slug pellets."),
            ("Is grass eating a sign of worms?", "There is no meaningful evidence for it, despite the claim being repeated widely. If worms are a concern, a faecal test is the way to find out."),
        ],
        "related": ["why-do-dogs-eat-poop", "dog-vomiting-causes", "foods-toxic-to-dogs"],
        "sources": [
            ("Merck Veterinary Manual — Dog Owners: Digestive Disorders",
             "https://www.merckvetmanual.com/dog-owners/digestive-disorders-of-dogs"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("ASPCA — Common Dog Behavior Issues",
             "https://www.aspca.org/pet-care/dog-care/common-dog-behavior-issues"),
        ],
        "disclaimer": "Health information only, not veterinary advice. Grass eating with repeated vomiting, a painful abdomen or weight loss should be examined by a vet.",
    },

    {
        "slug": "why-do-dogs-eat-poop",
        "pillar": "dog-health",
        "title": "Why Do Dogs Eat Poop? And How to Stop It",
        "url": "/dog-health/why-do-dogs-eat-poop/",
        "description": "Coprophagia is common, usually harmless, and almost never fixed by punishment. The medical causes worth ruling out, and the interventions that actually work.",
        "lede": "Eating poop is normal dog behaviour with a short list of causes. Punishment makes it worse; the fixes are mostly management, diet and ruling out malabsorption.",
        "eyebrow": "DOG HEALTH",
        "body": """
        <h2>What it is called, and how common it is</h2>
        <p>The medical term is <em>coprophagia</em>. It is not a sign of a disturbed dog, and it is not rare — surveys suggest a substantial minority of dogs do it at some point, with the highest rates in puppies under a year and in dogs kept in kennels or confined spaces.</p>
        <p>Most cases are behavioural and harmless. A minority point at a digestive problem that is worth finding, and there is one scenario — a dog that eats its own stool and then gets re-infected with worms — where it turns into a cycle that is genuinely hard to break.</p>

        <h2>The causes, in the order worth checking</h2>
        <table>
          <thead><tr><th>Cause</th><th>What it looks like</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td><strong>Normal maternal behaviour</strong></td><td>A bitch cleaning up after puppies under 3 weeks</td><td>Nothing — it is adaptive and stops</td></tr>
            <tr><td><strong>Puppy exploration</strong></td><td>Puppies under 9 months tasting everything</td><td>Management and a firm "leave it"; most outgrow it</td></tr>
            <tr><td><strong>Undigested food in stool</strong></td><td>Visible food pieces in the stool; large stool volume; weight loss despite eating</td><td>Vet — check for malabsorption, pancreatic insufficiency, parasites</td></tr>
            <tr><td><strong>Pancreatic exocrine insufficiency (EPI)</strong></td><td>Chronic weight loss, ravenous appetite, pale greasy voluminous stool</td><td>Vet — a TLI blood test diagnoses it, and treatment is effective</td></tr>
            <tr><td><strong>Parasites</strong></td><td>Worms visible, pot belly, poor coat</td><td>Faecal test and a proper worming schedule</td></tr>
            <tr><td><strong>Boredom or confinement</strong></td><td>Kennelled dogs, dogs left alone for long stretches, dogs on a small territory</td><td>Exercise, enrichment, more frequent toilet breaks</td></tr>
            <tr><td><strong>Punishment for toileting indoors</strong></td><td>Dog toilets out of sight, then eats it before you find it</td><td><strong>Stop punishing.</strong> This is the one cause that is entirely created by the owner</td></tr>
            <tr><td><strong>Attention-seeking</strong></td><td>Dog eats stool, owner reacts loudly, dog repeats</td><td>Remove the reaction entirely — no shouting, no chase</td></tr>
            <tr><td><strong>Hunger or rationing</strong></td><td>Meals too small, or one meal a day</td><td>Appropriate portions, split into two meals</td></tr>
          </tbody>
        </table>

        <h2>Why punishment is the wrong answer</h2>
        <p>This is the single most important point on this page, and it is the one most owners get wrong.</p>
        <p>A dog that is scolded for toileting indoors does not learn "don't toilet indoors". It learns "toileting near humans is dangerous". The predictable result is a dog that toilets in a back room and then eats the evidence before you find it — which reads to the owner as a completely new and worse problem, when it is actually the old one made invisible.</p>
        <p>The same applies to chasing a dog away from stool. Chasing is attention. For a dog that eats stool partly for the reaction, being chased is a reward. Remove the reaction and you remove the reinforcement.</p>
        <div class="callout warn">Never use a punishment-based approach to coprophagia. It reliably converts an occasional habit into a secret one, and it is the reason many cases seem to "suddenly get worse".</div>

        <h2>The medical checks worth doing</h2>
        <p>If a dog is eating stool alongside any of these, book a vet visit rather than trying home remedies:</p>
        <ul>
          <li>Weight loss or difficulty maintaining weight despite a good appetite.</li>
          <li>Large volume, pale, greasy or unusually smelly stool.</li>
          <li>Visible undigested food in the stool.</li>
          <li>Vomiting, diarrhoea, or a pot-bellied appearance.</li>
          <li>Flatulence that is markedly worse than normal.</li>
          <li>Any dog that has never been wormed on a proper schedule.</li>
        </ul>
        <p>The two tests that pay for themselves are a <strong>faecal flotation</strong> (parasites) and a <strong>TLI test</strong> (pancreatic exocrine insufficiency). EPI is underdiagnosed, is treatable with enzyme supplementation, and produces exactly the picture of a dog that is always hungry and eating anything.</p>

        <h2>What actually works</h2>
        <p><strong>1. Pick up immediately.</strong> Boring, unglamorous, and more effective than every product on the market. A dog cannot eat what is not there. In a multi-dog household, clear the yard before letting dogs out.</p>
        <p><strong>2. Teach "leave it" properly.</strong> Practise with low-value items first, reward heavily, and generalise to stool. This is the only intervention that works at a distance and in real time.</p>
        <p><strong>3. Manage the environment.</strong> Leash walks in areas with heavy stool, muzzle for a determined eater in public parks, and separate the dogs at toilet time if one is a scavenger.</p>
        <p><strong>4. Review the diet.</strong> A highly digestible diet produces less appealing stool and less undigested residue. If the current food is a low-quality one with a lot of filler, a change is worth trying for six weeks.</p>
        <p><strong>5. Split the meals.</strong> Two meals instead of one reduces the hunger drive that makes stool look like food.</p>
        <p><strong>6. Increase enrichment.</strong> For kennelled or under-exercised dogs, the behaviour usually drops when the dog has something else to do. Sniffing games, scatter feeding, chew items.</p>

        <h2>The products, honestly</h2>
        <p>The market for stool-eating deterrents is large and the evidence is thin. The two approaches that exist:</p>
        <p><strong>Stool additives</strong> — usually MSG, yucca, or enzymes, given to the dog so the stool tastes unpleasant. Anecdotally helpful for some dogs; controlled evidence is weak. Worth a try if the dog eats stool from other dogs and you can treat all of them.</p>
        <p><strong>Taste deterrents applied to stool</strong> — such as hot sauce or commercial sprays. Impractical outdoors, and it does not address the motivation.</p>
        <p>Popular home remedies — pineapple, pumpkin, spinach — have no meaningful evidence behind them. They are harmless, so trying them costs nothing, but do not expect much and do not let them delay the medical checks.</p>

        <h2>Why cat stool is a different problem</h2>
        <p>A dog that raids the litter tray is a step up in risk. Cat faeces can carry <em>Toxoplasma gondii</em>, and dogs that eat cat stool are exposed to a parasite that dogs do not normally encounter. Cat litter should be physically inaccessible — a covered tray, a baby gate the cat can jump, or a tray positioned where the dog cannot reach.</p>
        <p>There is also a practical risk: some cat medications and dewormers are excreted in faeces, and a dog eating that stool gets a dose of a drug dosed for a cat.</p>

        <h2>When to see a vet</h2>
        <p><strong>Urgently</strong> if the dog is eating stool alongside weight loss, vomiting, or diarrhoea — that combination points at malabsorption or EPI rather than habit.</p>
        <p><strong>Routinely</strong> if the behaviour is persistent beyond 12 months of age, if it started suddenly in an adult dog, or if there has never been a faecal test.</p>
        <p><strong>Not urgently</strong> for a healthy, well-conditioned dog that occasionally eats stool. Manage it, do not panic about it, and do not punish it.</p>
        """,
        "faq": [
            ("Why does my dog eat poop?", "Usually habit or exploration, especially in puppies. Medical causes worth ruling out include parasites, malabsorption and pancreatic exocrine insufficiency, which produce undigested food in the stool."),
            ("Is eating poop harmful to dogs?", "Usually not directly, but it re-exposes the dog to parasites and can transmit bacteria. It also creates a worm reinfection cycle if the dog is not on a proper worming schedule."),
            ("How do I stop my dog eating poop?", "Pick it up immediately, teach a solid 'leave it', review the diet, split meals, and increase enrichment. Punishment makes it worse — it teaches the dog to do it out of sight."),
            ("Do pineapple or pumpkin stop dogs eating poop?", "There is no meaningful evidence behind either. They are harmless to try, but do not rely on them or let them delay a vet check if other signs are present."),
            ("Why did my dog suddenly start eating poop?", "In an adult dog, a sudden onset warrants a vet visit — parasites, malabsorption and pancreatic problems are possibilities. Also check for a recent change in food, routine or household stress."),
            ("Should I punish my dog for eating poop?", "No. Punishment teaches the dog to toilet and eat it out of sight, and it damages trust. It is the single most common reason the behaviour appears to get worse."),
            ("Why does my dog eat cat poop?", "Cat faeces is high in protein and dogs find it appealing. The risk is Toxoplasma exposure and medication excreted in cat stool — keep the litter tray physically inaccessible."),
            ("Can worms cause a dog to eat poop?", "A heavy worm burden can increase appetite and reduce nutrient absorption, which can drive the behaviour. A faecal test and correct worming is part of the work-up."),
        ],
        "related": ["why-do-dogs-eat-grass", "dog-vomiting-causes", "how-much-to-feed-my-dog"],
        "sources": [
            ("Merck Veterinary Manual — Dog Owners: Digestive Disorders",
             "https://www.merckvetmanual.com/dog-owners/digestive-disorders-of-dogs"),
            ("ASPCA — Common Dog Behavior Issues",
             "https://www.aspca.org/pet-care/dog-care/common-dog-behavior-issues"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "Health information only, not veterinary advice. Persistent coprophagia with weight loss, vomiting or diarrhoea should be examined by a vet.",
    },


    # ---------------- Dog nutrition ----------------
    {
        "slug": "foods-toxic-to-dogs",
        "pillar": "dog-nutrition",
        "title": "Foods Toxic to Dogs — The List Every Owner Needs",
        "url": "/dog-nutrition/foods-toxic-to-dogs/",
        "description": "The human foods that can poison a dog — chocolate, grapes, onions, garlic, xylitol, alcohol — and the emergency steps to take if your dog eats any of them.",
        "lede": "The most dangerous are chocolate, grapes and raisins, onions and garlic, xylitol (in sugar-free gum), and alcohol. Even small amounts can be serious for a small dog.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>The four tiers, in one table</h2>
        <p>Most "toxic food" lists are a flat alphabetical dump, which is not how an owner needs the information at 10pm. What matters is how fast you have to act. These four tiers sort the same foods by the decision they trigger, and every item links to a full write-up with doses and symptoms.</p>
        <table>
          <tr><th style="text-align:left">Tier</th><th style="text-align:left">Foods</th><th style="text-align:left">What it means</th></tr>
          <tr><td><b>1. Never — call the vet</b></td><td>Chocolate, grapes and raisins, onions, garlic, xylitol, alcohol, caffeine, macadamia nuts, raw yeast dough</td><td>Any amount in a small dog is a phone call at minimum. Several are emergencies regardless of dose.</td></tr>
          <tr><td><b>2. High risk — depends on dose</b></td><td>Avocado, cherry and peach and plum stones, walnuts, potato (raw or green), tomato leaves, salt, cooked bones</td><td>Often survivable, sometimes not. The dose and the size of the dog decide it.</td></tr>
          <tr><td><b>3. Caution — small amounts only</b></td><td>Milk, cheese, ice cream, ham, honey, bread, popcorn, corn on the cob, almonds, spinach, salmon, shrimp, eggs</td><td>Not poisonous, but fat, salt, lactose or a physical hazard. Measure rather than guess.</td></tr>
          <tr><td><b>4. Safe in moderation</b></td><td>Apples, bananas, blueberries, strawberries, watermelon, pumpkin, sweet potato, rice, cucumber, broccoli, green beans, pineapple, mango, peas, carrots, plain yoghurt, plain peanut butter, cooked chicken</td><td>Fine as treats, inside the 10% calorie budget, prepared correctly.</td></tr>
        </table>
<p>Every row on this page is a dose, not a verdict, and the ones where the arithmetic changes the answer are all in one place: the <a href="/tools/toxic-food-dose-calculator/">toxic food dose calculator</a> converts xylitol, grapes, onion, garlic, macadamia, caffeine and alcohol into grams or milligrams per kilogram for your dog's weight.</p>

        <h2>All 48 foods we cover, verdict at a glance</h2>
        <p>The tier table above sorts the dangerous half by how fast you have to act. This is the other half of the question owners actually type: the full list of every food we have a guide for, sorted by verdict. Each line links to the full write-up with doses, symptoms, and serving sizes.</p>
        <h3>Never — toxic or dangerous in any amount</h3>
        <table>
          <tr><th>Food</th><th>The rule</th></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-xylitol/">Xylitol</a></td><td>A tiny amount triggers a rapid insulin crash — check every peanut butter and "sugar-free" label.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-grapes/">Grapes and raisins</a></td><td>No safe amount is known; even a few can cause sudden kidney failure.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-chocolate/">Chocolate</a></td><td>Theobromine, which dogs metabolize slowly; dark and baking chocolate are the worst.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-macadamia-nuts/">Macadamia nuts</a></td><td>Weakness, tremors and vomiting within 12 hours of even a small number.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-onion/">Onions</a></td><td>Toxic in every form and in every amount; powder is the most concentrated.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-garlic/">Garlic</a></td><td>Same red-blood-cell damage as onion, and the "garlic for fleas" remedy is a myth.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-alcohol/">Alcohol</a></td><td>Even a sip of a strong drink can crash a small dog's blood sugar and temperature.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-caffeine/">Caffeine</a></td><td>Coffee, tea, energy drinks, grounds and pills all speed the heart past what a dog can handle.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-raw-dough/">Raw yeast dough</a></td><td>Keeps rising in the warm stomach — bloat plus alcohol poisoning at the same time.</td></tr>
        </table>
        <h3>Only with conditions</h3>
        <table>
          <tr><th>Food</th><th>The rule</th></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-avocado/">Avocado</a></td><td>A little flesh is fine — persin is a bird toxin, not a dog one; never the pit or skin.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-cherries/">Cherries</a></td><td>Flesh is fine; the pit carries cyanide compounds and can block the gut.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-peaches/">Peaches</a></td><td>Fresh flesh in slices; the pit is a double hazard — cyanide and obstruction.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-plums/">Plums</a></td><td>Same deal as peaches: flesh yes, pit never.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-potato/">Potato</a></td><td>Fully cooked only; raw potato and green skins are toxic.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-tomato/">Tomato</a></td><td>Ripe red flesh in small amounts; stems, leaves and green fruit carry solanine.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-corn/">Corn</a></td><td>Kernels are fine; the cob is a serious choking and blockage hazard.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-almonds/">Almonds</a></td><td>Not poisonous, but a choke and pancreatitis risk — most vets still say no.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-walnuts/">Walnuts</a></td><td>Not recommended at all; black walnuts in particular can carry a fungus toxin.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-ham/">Ham</a></td><td>Not poisonous, just one of the worst everyday meats: salt, fat, and glazes.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-ice-cream/">Ice cream</a></td><td>Lactose, sugar, and flavorings like chocolate or xylitol make it a bad trade.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-milk/">Milk</a></td><td>Most adult dogs are lactose intolerant; a bowl usually ends in an upset stomach.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-cheese/">Cheese</a></td><td>A small piece of plain hard cheese is fine; it is high-fat and high-salt.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-peanut-butter/">Peanut butter</a></td><td>A great treat, but only if the label confirms no xylitol.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-broccoli/">Broccoli</a></td><td>Small amounts are healthy; large amounts irritate the stomach.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-spinach/">Spinach</a></td><td>Safe in small amounts; the oxalates add up, so keep it occasional.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-bread/">Bread</a></td><td>A piece of baked bread is harmless; it is raw dough that is dangerous.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-popcorn/">Popcorn</a></td><td>Plain air-popped only; butter, salt and unpopped kernels are the problem.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-honey/">Honey</a></td><td>Not toxic, essentially sugar — tiny amounts only.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-yogurt/">Yogurt</a></td><td>Plain and unsweetened only; skip anything flavored or sweetened.</td></tr>
        </table>
        <h3>Safe in reasonable amounts</h3>
        <table>
          <tr><th>Food</th><th>The rule</th></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-apples/">Apples</a></td><td>Crunchy and low-calorie; remove the core and seeds first.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-bananas/">Bananas</a></td><td>Safe in small pieces; one of the sweeter fruits, so the portion matters.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-blueberries/">Blueberries</a></td><td>Among the safest treats you can give: low calorie, high antioxidant.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-strawberries/">Strawberries</a></td><td>Safe in moderation; the natural sugar adds up.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-watermelon/">Watermelon</a></td><td>Red flesh only; no rind and no seeds.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-oranges/">Oranges</a></td><td>Peeled flesh, seeds out — no peel and no pith; a segment or two is a treat.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-carrots/">Carrots</a></td><td>One of the best treats: low-calorie, high-fiber, and good for teeth.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-cucumber/">Cucumber</a></td><td>Near-zero-calorie crunch that is mostly water.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-green-beans/">Green beans</a></td><td>Plain, raw or cooked; a staple of canine weight-loss diets.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-peas/">Peas</a></td><td>Plain peas are fine; skip the canned kind with added salt.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-pumpkin/">Pumpkin</a></td><td>Plain cooked pumpkin (never pie filling) is genuinely good for digestion.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-sweet-potato/">Sweet potato</a></td><td>Plain and cooked; packed with fiber and beta-carotene.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-rice/">Rice</a></td><td>Plain cooked white rice — the backbone of every bland diet.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-eggs/">Eggs</a></td><td>Cooked only; raw carries a salmonella risk.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-chicken/">Chicken</a></td><td>Plain, boneless, cooked; never cooked bones.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-salmon/">Salmon</a></td><td>Cooked; never raw or lightly cured.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-shrimp/">Shrimp</a></td><td>Cooked and peeled, no seasoning.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-mango/">Mango</a></td><td>Flesh in small pieces; peel it and remove the pit.</td></tr>
          <tr><td><a href="/dog-nutrition/can-dogs-eat-pineapple/">Pineapple</a></td><td>Fresh flesh in small pieces; skip the core and the canned syrup.</td></tr>
        </table>
        <h2>Tier 1 in detail — the ones that actually kill</h2>
        <p><b>Chocolate.</b> The toxin is theobromine and the dose is everything. Roughly: white chocolate 0.25 mg per gram, milk chocolate 2.4, dark chocolate 5 to 6, unsweetened baking chocolate 16 to 26, cocoa powder around 26 mg per gram. Signs start at about 20 mg per kg of body weight, heart rhythm problems appear around 40 to 50, and seizures above 60. A 10 kg dog eating 100 g of dark chocolate takes in roughly 550 mg — 55 mg per kg, squarely in the cardiac range. The same weight of milk chocolate lands at 24 mg per kg: upset stomach territory, not emergency territory. That gap is why "how much chocolate" has no single answer, and why <a href="/tools/chocolate-toxicity-calculator/">the chocolate dose calculator</a> matters more than the rule.</p>
        <p><b>Grapes and raisins.</b> No known safe dose. The mechanism is still unidentified, and individual dogs vary enormously — some eat a handful with no effect, others go into kidney failure from a few. Because the sensitivity cannot be predicted, any ingestion is treated as serious. Raisins are worse by weight, since drying concentrates whatever the toxin is.</p>
        <p><b>Xylitol.</b> A sugar alcohol in sugar-free gum, some mints, some peanut butters and an increasing number of "no added sugar" products. About 0.1 g per kg causes dangerous hypoglycaemia within 30 minutes; around 0.5 g per kg brings liver injury into play. For a 10 kg dog, that first threshold is one gram — less than a single stick of gum.</p>
        <p><b>Onions and garlic.</b> Both damage red blood cells; garlic is the more concentrated of the two. A single large ingestion causes haemolytic anaemia, but repeated small amounts in leftovers do the same thing slowly, which is how it is usually missed. Signs can take days to appear — pale gums, weakness, dark urine.</p>
        <p><b>Alcohol and raw dough.</b> Ethanol is ethanol whatever the source. Bread dough is a double problem: it rises in the warm stomach and distends it, and it ferments into alcohol while it sits there. A dog that ate dough is both bloated and drunk.</p>

        <h2>The dose that matters: a reference table</h2>
        <table>
          <tr><th style="text-align:left">Substance</th><th style="text-align:left">Threshold for concern</th><th style="text-align:left">First signs</th></tr>
          <tr><td>Chocolate (theobromine)</td><td>20 mg/kg mild, 40–50 mg/kg cardiac, 60+ seizures</td><td>Vomiting, restlessness, racing heart</td></tr>
          <tr><td>Xylitol</td><td>0.1 g/kg hypoglycaemia, 0.5 g/kg liver</td><td>Wobbling, weakness, collapse within 30 min</td></tr>
          <tr><td>Grapes and raisins</td><td>No known safe dose</td><td>Vomiting, then lethargy 12–24 h later</td></tr>
          <tr><td>Onion and garlic</td><td>Large single dose, or repeated small amounts</td><td>Pale gums, weakness, dark urine after 2–5 days</td></tr>
          <tr><td>Alcohol</td><td>Roughly 5.5 g/kg is life-threatening</td><td>Wobbling, vomiting, low body temperature</td></tr>
          <tr><td>Caffeine</td><td>20 mg/kg signs, 140 mg/kg severe</td><td>Restlessness, panting, tremors</td></tr>
          <tr><td>Macadamia nuts</td><td>Around 2 g/kg</td><td>Hind-leg weakness, tremors, fever</td></tr>
        </table>

        <h2>The eight symptoms that mean poisoning</h2>
        <p>Poisoning does not announce itself with one clean sign. The pattern to watch for is a dog that was normal an hour ago and is now some combination of: vomiting, drooling more than usual, tremors or twitching, wobbling or unable to stand, panting at rest, a racing or irregular heartbeat, gums that are pale or brick-red, and collapse. Seizures and bloody diarrhea are late signs, not early ones.</p>
        <p>Two behavioural signals are easy to dismiss and worth taking seriously: a dog that has suddenly gone very quiet and hidden, and a dog that is pressing its head against a wall or the back of the sofa. Both suggest something neurological rather than a stomach upset.</p>

        <h2>The first ten minutes</h2>
        <p><b>1. Remove access.</b> Move the dog away from the source, then secure the packaging. You will need it.</p>
        <p><b>2. Work out what and how much.</b> The three numbers every vet or poison line will ask for: what was eaten, how much, and the dog's weight. The wrapper gives you the first two, and the cocoa percentage if it is chocolate.</p>
        <p><b>3. Call before you act.</b> Your vet, the practice's emergency number, or a pet poison service. Describe the numbers and the time it happened.</p>
        <p><b>4. Note the time.</b> Everything in toxicology is time-dependent — what can be done at 30 minutes cannot be done at three hours.</p>
        <div class="callout warn"><b>Do not induce vomiting unless a vet tells you to.</b> It is wrong for caustic substances, wrong for a dog that is already wobbly, and it carries a real risk of aspiration pneumonia. The old advice to force salt water or hydrogen peroxide down a dog's throat causes more harm than the chocolate does.</div>

        <h2>What not to do</h2>
        <p><b>Do not give milk.</b> It does not dilute a toxin, and it adds a lactose problem to an existing one.</p>
        <p><b>Do not wait for symptoms.</b> With xylitol and grapes in particular, the window where treatment is simple closes before the dog looks unwell. A dog that seems fine at 20 minutes is the normal presentation, not evidence that nothing happened.</p>
        <p><b>Do not "dilute" with a big meal.</b> Food in the stomach can delay absorption, but it also makes induced vomiting harder and can complicate anaesthesia if the dog needs it.</p>
        <p><b>Do not rely on the internet instead of a professional.</b> Use a page like this one to decide how urgent it is, then call.</p>

        <h2>Not food, but in the same category</h2>
        <p>The most common pet poisonings are not food at all. Human medication — ibuprofen, paracetamol, antidepressants, ADHD medication — is the leading category, and a single tablet can be enough for a small dog. Then antifreeze, which is sweet and lethal in tiny volumes; rodenticide, which causes internal bleeding days later; slug pellets; nicotine and cannabis edibles; and lilies, which cause kidney failure in cats from pollen alone. Grapes and chocolate get the headlines, but the medicine cabinet and the garage do more damage.</p>

        <h2>Safe swaps that keep the begging quiet</h2>
        <p>A dog that is used to getting something from your plate does not need the plate. Plain cooked chicken, a carrot, a green bean, a slice of cucumber, or a piece of apple with the core removed all satisfy the same ritual. Keep a small box of dog-safe treats where the human snacks live, so the thing you reach for is already the right thing.</p>
        <p>If you want the detail behind any item above, each food has its own page in this section with the safe amount by body weight and the preparation that matters — see <a href="/dog-nutrition/can-dogs-eat-chocolate/">chocolate</a>, <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes</a>, <a href="/dog-nutrition/can-dogs-eat-xylitol/">xylitol</a>, <a href="/dog-nutrition/can-dogs-eat-onion/">onion</a> and <a href="/dog-nutrition/can-dogs-eat-macadamia-nuts/">macadamia nuts</a> for the five that send most dogs to the vet.</p>

        <h2>Keeping it from happening again</h2>
        <p>Most repeat incidents come from the same three places: a bag left within reach, a child sharing food, and a counter surfer. Move chocolate and raisins into a closed cupboard rather than a low shelf, keep gum and mints out of bags on the floor, and teach a reliable "leave it" — it is the one cue that pays for itself in this exact situation. If your dog is a counter surfer, nothing on the worktop is safe; treat the kitchen as a room with a lid.</p>
        """,
        "faq": [
            ("How much chocolate is toxic to a dog?", "Around 20 mg of theobromine per kg of body weight brings the first signs, 40 to 50 mg/kg causes heart rhythm problems, and above 60 mg/kg seizures are possible. A 10 kg dog reaches the cardiac range at roughly 100 g of dark chocolate, but would need far more milk chocolate to get there."),
            ("Are grapes really that dangerous?", "Yes. There is no known safe dose and sensitivity varies between dogs, so a handful of grapes or raisins can cause acute kidney failure in one dog and nothing in another. Any ingestion is treated as serious."),
            ("Is xylitol in peanut butter?", "In some brands. It appears on labels as xylitol, birch sugar, birch bark sugar or wood sugar, and it is most common in reduced-fat and no-added-sugar products. Read the ingredient list every time, because recipes change."),
            ("How long after eating poison do symptoms show?", "It depends on the substance. Xylitol can collapse a dog within 30 minutes; chocolate signs usually appear in 4 to 12 hours; onion and garlic damage shows up 2 to 5 days later; kidney failure from grapes can take 24 to 72 hours. A dog that looks fine early on has not necessarily escaped it."),
            ("Should I make my dog vomit?", "Only if a vet or poison service tells you to. It is dangerous with caustic substances, unsafe in a dog that is already wobbly or unconscious, and carries a risk of aspiration pneumonia. Never use salt water or hydrogen peroxide on your own."),
            ("My dog ate a small amount of onion — is that an emergency?", "A single small piece in a medium or large dog is unlikely to cause a crisis, but repeated small amounts in leftovers cause the same anaemia slowly. Call your vet with the amount and the dog's weight, and watch for pale gums and weakness over the following days."),
            ("What foods are safe to share with a dog?", "Plain cooked chicken, carrot, green beans, cucumber, apple without the core, blueberries, watermelon without seeds, plain cooked rice, and plain unsweetened yoghurt in small amounts. All of them count toward the 10% of daily calories that treats are allowed."),
            ("Is peanut butter safe if it is organic?", "Organic says nothing about xylitol. The risk is the sweetener, not the farming method, so read the ingredient list on organic jars exactly as you would on any other."),
        ],
        "related": ["can-dogs-eat-chocolate", "can-dogs-eat-grapes", "can-dogs-eat-xylitol"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Pet Poison Helpline — Xylitol",
             "https://www.petpoisonhelpline.com/poison/xylitol/"),
            ("Pet Poison Helpline — Grapes",
             "https://www.petpoisonhelpline.com/poison/grapes/"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The Veterinary Toxicology team at Pet Poison Helpline",
        ],
        "disclaimer": HEALTH_DISCLAIMER,
    },

    {
        "slug": "can-dogs-eat-bananas",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Bananas? Yes — Small Pieces, Not the Peel",
        "url": "/dog-nutrition/can-dogs-eat-bananas/",
        "description": "Bananas are safe for dogs in small amounts, but they are high in sugar and low in water. How much a dog can have, why the peel is a bad idea, and who should skip.",
        "lede": "Bananas are safe for dogs in small pieces — but they are one of the sweeter fruits, so the portion matters more than for most treats.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Can dogs eat bananas? Yes, in small pieces</h2>
        <p>Banana flesh is safe for dogs and genuinely useful as a treat: soft enough for old dogs and puppies, easy to break into small pieces, and palatable enough to hide a tablet. It supplies potassium, vitamin B6, vitamin C and some fiber.</p>
        <p>What makes banana different from apple or carrot is the sugar. A ripe banana is about 20–23% carbohydrate, most of it sugar, and very little of it water. That changes the portion size a dog should get, and it is the reason banana is a "sometimes" treat rather than a daily one.</p>

        <h2>How much banana can a dog have?</h2>
        <table>
          <thead><tr><th>Dog size</th><th>Weight</th><th>Serving</th><th>Calories</th></tr></thead>
          <tbody>
            <tr><td>Toy</td><td>under 5 kg</td><td>One 1 cm slice</td><td>~5</td></tr>
            <tr><td>Small</td><td>5–10 kg</td><td>Two 1 cm slices</td><td>~10</td></tr>
            <tr><td>Medium</td><td>10–25 kg</td><td>A third of a small banana</td><td>~30</td></tr>
            <tr><td>Large</td><td>25–40 kg</td><td>Half a small banana</td><td>~45</td></tr>
            <tr><td>Giant</td><td>over 40 kg</td><td>Half to two-thirds of a small banana</td><td>~60</td></tr>
          </tbody>
        </table>
        <p>A medium banana is about 105 calories — for a 5 kg dog that is more than a tenth of its entire daily energy. This is why the size scaling above matters more than it does for vegetables.</p>
        <p>Frequency: two or three times a week is reasonable for a healthy dog. Daily banana plus other fruit plus biscuits is how a dog gains weight without anyone noticing.</p>

        <h2>Why the peel should not be given</h2>
        <p>The peel is not toxic, despite what some lists say. The problems are mechanical and practical:</p>
        <ul>
          <li><strong>It is hard to digest.</strong> Dogs lack the enzymes to break down the fibrous peel, and a large piece can sit in the stomach or cause a blockage in a small dog.</li>
          <li><strong>Pesticide residue.</strong> Banana skins carry more residue than the flesh, and they are not something you scrub.</li>
          <li><strong>Choking and obstruction risk.</strong> A whole peel is a long, tough sheet — exactly the sort of thing that can cause a linear obstruction in the intestine, which is a surgical problem.</li>
        </ul>
        <div class="callout">If your dog eats a small piece of peel, nothing will happen. A whole peel, especially in a small dog, is worth a call to the vet — not because of poison, but because of obstruction.</div>

        <h2>Bananas and potassium</h2>
        <p>Bananas are famous for potassium, and that is usually fine — a dog's kidneys regulate potassium efficiently. It stops being fine in <strong>kidney disease</strong>, where potassium can accumulate to dangerous levels. If your dog has been diagnosed with chronic kidney disease (CKD), bananas should be cleared with the vet first, and the portion kept small.</p>
        <p>The same caution applies to any dog on a potassium-sparing diuretic or an ACE inhibitor, both of which raise blood potassium.</p>

        <h2>Bananas and blood sugar</h2>
        <p>For a diabetic dog, banana is one of the less suitable fruits. It has a moderate-to-high glycemic index, and the sugar is largely free rather than locked in fiber. If a diabetic dog gets banana at all, it should be a small piece after a meal, counted in the carbohydrate allowance, and the blood glucose response checked.</p>
        <p>Overripe bananas — the spotted, soft ones — are sweeter still. A firm, just-yellow banana has less sugar than a blackened one.</p>

        <h2>Ways to use banana that work well</h2>
        <p><strong>Frozen slices.</strong> The single best use. Freeze 1 cm rounds on a tray and keep them bagged — they take minutes to eat, work as a teething soother, and cost almost nothing.</p>
        <p><strong>Mashed into a food toy.</strong> A spoon of mashed banana in a rubber toy, frozen, buys ten quiet minutes. Check any yoghurt you mix in contains no xylitol.</p>
        <p><strong>Pill delivery.</strong> A piece of banana moulds around a tablet better than most foods and is soft enough for a dog with few teeth.</p>
        <p><strong>Training treats.</strong> Cut into 5 mm cubes. Banana is high-value for most dogs, which makes it useful for teaching a recall indoors — though it is messy in a pocket.</p>

        <h2>When to skip bananas</h2>
        <ul>
          <li><strong>Kidney disease</strong> or any dog on potassium-raising medication.</li>
          <li><strong>Diabetes</strong> — or strictly limited and vet-approved.</li>
          <li><strong>Overweight dogs</strong> — banana is one of the first fruits to cut, because the calorie density is high for a fruit.</li>
          <li><strong>Dogs with a sensitive gut</strong> — the sugar and fiber combination can produce gas and loose stool.</li>
          <li><strong>Puppies under 12 weeks</strong> — keep the diet simple and let the gut mature before adding fruit.</li>
        </ul>

        <h2>Banana products that are not bananas</h2>
        <table>
          <thead><tr><th>Product</th><th>Why not</th></tr></thead>
          <tbody>
            <tr><td>Banana bread / cake</td><td>Sugar, butter, sometimes raisins or xylitol — raisins are a kidney risk</td></tr>
            <tr><td>Banana chips</td><td>Fried in oil and often sugared; very high calorie</td></tr>
            <tr><td>Banana ice cream</td><td>Sugar plus dairy fat, and some brands use xylitol</td></tr>
            <tr><td>"Banana flavour" dog treats</td><td>Usually sugar and flavouring, no banana</td></tr>
          </tbody>
        </table>
        <p>The raisin and xylitol angles are the ones that matter. Both are far more dangerous than banana could ever be, and both turn up in banana baked goods routinely. Check <a href="/dog-nutrition/foods-toxic-to-dogs/">the toxic foods list</a> before sharing anything from the kitchen counter.</p>
        """,
        "faq": [
            ("Can dogs eat bananas?", "Yes, in small pieces. Banana is safe but high in sugar for a fruit, so a medium dog should get no more than about a third of a small banana, a few times a week."),
            ("Can dogs eat banana peel?", "It is not toxic, but it is hard to digest, carries pesticide residue, and a whole peel can cause an obstruction. Keep it away."),
            ("How much banana can a dog have?", "One 1 cm slice for a toy breed, two for a small dog, a third of a banana for a medium dog, half for a large dog — two or three times a week."),
            ("Are bananas good for dogs?", "They supply potassium, vitamin B6 and fiber, and work well as a frozen treat or pill vehicle. They are not a health food for dogs, and the sugar limits the portion."),
            ("Can diabetic dogs eat bananas?", "Only a small piece, counted in the carbohydrate allowance, and preferably after a meal. Banana has a moderate-to-high glycemic index. Ask the vet first."),
            ("Can dogs with kidney disease eat bananas?", "Generally no. Bananas are high in potassium, and in kidney disease potassium can accumulate to dangerous levels. Clear it with the vet."),
            ("Can puppies eat bananas?", "Yes, in tiny pieces, from around 8–12 weeks. Mash them for very young puppies and introduce one new food at a time."),
            ("Are frozen bananas safe for dogs?", "Yes — frozen 1 cm slices are one of the best dog treats there is: cheap, slow to eat, and soothing for teething gums."),
        ],
        "related": ["can-dogs-eat-apples", "can-dogs-eat-carrots", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "how-much-to-feed-my-dog",
        "pillar": "dog-nutrition",
        "title": "How Much Should I Feed My Dog? (By Weight and Age)",
        "url": "/dog-nutrition/how-much-to-feed-my-dog/",
        "description": "A practical feeding guide: daily amounts by body weight, how often to feed puppies versus adults, and the body condition signs that show the portion is right.",
        "lede": "Start from your dog's target weight and the food's calorie label, then adjust by body condition — you should feel ribs but not see them.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>The bag chart is a starting point, not an answer</h2>
        <p>Every bag has a feeding table by body weight. It is a reasonable place to begin and a poor place to finish, for three reasons: the ranges are wide, the figures are usually calculated for an intact moderately active dog, and most dogs in most households are neither.</p>
        <p>The reliable method is to calculate a calorie target from body weight, convert it using the food's actual calorie content, and then adjust based on what the dog's body looks like after two weeks. That is only slightly more work than reading the bag, and it is far more accurate.</p>
        <p>If you would rather not do the four steps by hand, the <a href="/tools/dog-food-calculator/">dog food calculator</a> runs them for you and prints the range the answer sits in &mdash; the rest of this page explains why each step is there, and what to change when the dog disagrees with the arithmetic.</p>

        <h2>Step 1: resting energy requirement</h2>
        <p>Veterinary nutrition uses a formula for resting energy requirement (RER), which is the energy a dog needs at complete rest:</p>
        <p><strong>RER (kcal/day) = 70 × (body weight in kg)<sup>0.75</sup></strong></p>
        <p>You do not need to compute the exponent by hand — the table below gives the values for common weights, and the pattern is what matters: energy scales with weight raised to 0.75, not linearly. A dog twice the weight does not need twice the food.</p>
        <table>
          <thead><tr><th>Weight</th><th>RER (rest)</th><th>Maintenance, neutered adult (×1.6)</th><th>Weight loss (×1.0 of target weight)</th></tr></thead>
          <tbody>
            <tr><td>5 kg</td><td>234 kcal</td><td>375 kcal</td><td>234 kcal</td></tr>
            <tr><td>10 kg</td><td>394 kcal</td><td>630 kcal</td><td>394 kcal</td></tr>
            <tr><td>20 kg</td><td>662 kcal</td><td>1,060 kcal</td><td>662 kcal</td></tr>
            <tr><td>30 kg</td><td>897 kcal</td><td>1,435 kcal</td><td>897 kcal</td></tr>
            <tr><td>40 kg</td><td>1,113 kcal</td><td>1,780 kcal</td><td>1,113 kcal</td></tr>
          </tbody>
        </table>

        <h2>Step 2: multiply by a life-stage factor</h2>
        <p>RER is multiplied by a factor to get maintenance energy requirement (MER) — the actual daily need.</p>
        <table>
          <thead><tr><th>Dog</th><th>Factor</th></tr></thead>
          <tbody>
            <tr><td>Neutered adult, low activity</td><td>1.4–1.6</td></tr>
            <tr><td>Intact adult, normal activity</td><td>1.6–1.8</td></tr>
            <tr><td>Active working dog</td><td>2.0–3.0</td></tr>
            <tr><td>Weight loss programme</td><td>1.0 × RER of the <em>target</em> weight</td></tr>
            <tr><td>Weight gain</td><td>1.2–1.4</td></tr>
            <tr><td>Puppy, under 4 months</td><td>2.5–3.0</td></tr>
            <tr><td>Puppy, 4 months to adult</td><td>1.6–2.0</td></tr>
          </tbody>
        </table>
        <p>Two things worth knowing. First, neutering reduces energy requirement by roughly 20–30% in many dogs — the appetite does not drop with it, which is why so many dogs gain weight in the year after the operation. Second, for weight loss you calculate from the <em>target</em> weight, not the current one. Using the current weight to calculate a diet is the most common reason a weight-loss plan stalls.</p>

        <h2>Step 3: convert calories into grams</h2>
        <p>Food labels state calorie content in different ways. Look for "metabolisable energy" in kcal/kg or kcal/100 g. Dry food is typically 3,500–4,500 kcal/kg; wet food is far lower because of the water.</p>
        <p><strong>Worked example.</strong> A 10 kg neutered adult dog: MER ≈ 630 kcal/day. On a food that states 4,000 kcal/kg, that is 630 ÷ 4,000 = 0.158 kg, or about <strong>158 g per day</strong>.</p>
        <p>If the same dog were on a wet food at 1,000 kcal/kg, the same 630 kcal would be 630 g. This is why "how many cups" is a question without an answer — cups measure volume, and calorie density varies by more than 2× between foods.</p>
        <div class="callout">Weigh the food. Studies of owners using measuring cups find errors of 20–80% depending on the food's shape and how the cup is filled. A kitchen scale costing very little removes an entire category of overfeeding error.</div>

        <h2>Step 4: check body condition, not the scale alone</h2>
        <p>Body condition score (BCS) is a 1–9 scale, and 4–5 is ideal. It is more informative than weight because it accounts for frame size.</p>
        <table>
          <thead><tr><th>Score</th><th>Ribs</th><th>From above</th><th>From the side</th></tr></thead>
          <tbody>
            <tr><td>1–2 (too thin)</td><td>Visible from a distance, no fat cover</td><td>Severe tuck, no muscle</td><td>Deep abdominal tuck, bones visible</td></tr>
            <tr><td>3 (thin)</td><td>Easily felt, slightly visible</td><td>Clear waist</td><td>Obvious tuck</td></tr>
            <tr><td><strong>4–5 (ideal)</strong></td><td><strong>Felt easily under light pressure, not visible</strong></td><td><strong>Visible waist behind the ribs</strong></td><td><strong>Abdominal tuck present</strong></td></tr>
            <tr><td>6–7 (overweight)</td><td>Felt only with firm pressure, fat cover</td><td>Waist barely visible or absent</td><td>No tuck, level belly line</td></tr>
            <tr><td>8–9 (obese)</td><td>Cannot be felt, thick fat pad</td><td>No waist, back looks broad</td><td>Abdomen hangs below the chest line</td></tr>
          </tbody>
        </table>
        <p>Check every two weeks. If the dog is drifting up the scale, cut the portion by about 10% and recheck in two weeks. That is a safe rate of change; cutting by a third overnight produces a hungry dog and a plan nobody sticks to.</p>

        <h2>How often to feed</h2>
        <table>
          <thead><tr><th>Age</th><th>Meals per day</th><th>Note</th></tr></thead>
          <tbody>
            <tr><td>Under 4 months</td><td>3–4</td><td>Small stomachs, high energy need, hypoglycaemia risk in toy breeds</td></tr>
            <tr><td>4–12 months</td><td>2–3</td><td>Watch growth rate — overfeeding a large breed puppy causes joint problems</td></tr>
            <tr><td>Adult</td><td>2</td><td>Reduces bilious vomiting and bloat risk compared with one large meal</td></tr>
            <tr><td>Senior</td><td>2</td><td>Same, plus easier on digestion</td></tr>
          </tbody>
        </table>
        <p>Free-feeding — leaving food down all day — works for a small minority of dogs that self-regulate. Most do not, and it makes it impossible to notice a loss of appetite, which is one of the earliest signs of illness.</p>
        <p>If you are crate training, the two schedules are the same schedule: a puppy that is fed on a fixed clock also toilets on a fixed clock, which is what makes a crate workable overnight. Serve at least one meal inside or right beside the crate so the crate becomes a place where good things happen — the sizes that fit which dog are in our <a href="/best/dog-crate/">best dog crate</a> guide.</p>

        <h2>The treat budget</h2>
        <p>Treats and chews should stay under 10% of daily calories. The arithmetic catches people out: for that 10 kg dog on 630 kcal, the treat budget is about 63 kcal — which is roughly one dental chew, or two small biscuits. A dog getting a chew, a few biscuits and a piece of cheese most days is not getting treats, it is getting a second meal, and the main meal needs to come down to compensate.</p>

        <h2>Common feeding mistakes</h2>
        <p><strong>Measuring by volume instead of weight.</strong> The single largest source of inadvertent overfeeding. Use a scale.</p>
        <p><strong>Ignoring the label's basis.</strong> Some charts give a range per day of <em>body weight</em> in a way that assumes the dog's current weight is ideal. A 12 kg dog that should be 9 kg is being fed for 12 kg.</p>
        <p><strong>Not adjusting after neutering.</strong> Energy needs drop; appetite does not. Reduce the portion at the same time as the operation.</p>
        <p><strong>Feeding to the bag's maximum.</strong> The top of the range is for a working dog. Most pets need the bottom of it.</p>
        <p><strong>Improvised home cooking.</strong> A diet of chicken and rice is not complete — it is deficient in calcium and unbalanced in calcium-to-phosphorus ratio. Home-prepared diets need formulation by a veterinary nutritionist; that is not a formality.</p>

        <h2>When the numbers need a vet</h2>
        <p>Weight loss despite a calculated adequate intake, weight gain on a measured intake, or a dog that is always hungry on a reasonable portion — those are medical questions, not feeding questions. Thyroid disease, pancreatic insufficiency, parasites and diabetes all present this way. Bring the actual numbers: what you feed, how much, and the dog's weight trend over months.</p>
        """,
        "faq": [
            ("How many cups of food per day for a dog?", "There is no universal number — cups measure volume, and calorie density varies by more than 2× between foods. Calculate calories from weight, then divide by the food's kcal/kg. Weighing the food is more accurate than any cup."),
            ("How often should I feed my puppy?", "Three to four meals a day under four months, dropping to two or three between 4–12 months, and two as an adult."),
            ("How do I know if I feed too much?", "Loss of a visible waist and ribs that can only be felt with firm pressure mean too much. Reduce portions about 10% and recheck in two weeks."),
            ("How many calories should my dog eat a day?", "RER = 70 × (weight in kg)^0.75, then multiply by a life-stage factor: about 1.6 for a neutered adult, 1.0 for weight loss (using target weight), 2.5–3.0 for a young puppy."),
            ("Does neutering change how much I should feed?", "Yes. Energy requirement typically drops 20–30% after neutering while appetite stays the same, which is why weight gain is common. Reduce the portion at the time of the operation."),
            ("Should I feed my dog once or twice a day?", "Twice is better for most dogs — it reduces the risk of bilious vomiting and bloat compared with one large meal."),
            ("Why is my dog always hungry?", "Portions may be too small for its activity level, the food may be low in fiber or protein, or there may be a medical cause such as thyroid disease, pancreatic insufficiency or parasites. Bring the actual numbers to the vet."),
            ("Can I feed my dog home-cooked food?", "Only with a formulated recipe from a veterinary nutritionist. Chicken and rice alone is deficient in calcium and unbalanced in calcium-to-phosphorus ratio, which causes bone and growth problems over months."),
        ],
        "related": ["foods-toxic-to-dogs", "can-dogs-eat-bananas", "dog-not-eating-but-drinking-water"],
        "sources": [
            ("Merck Veterinary Manual — Routine Health Care of Dogs",
             "https://www.merckvetmanual.com/dog-owners/routine-care-of-dogs/routine-health-care-of-dogs"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
            ("ASPCA — Dog Care",
             "https://www.aspca.org/pet-care/dog-care"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "General feeding guidance. Dogs with medical conditions need a vet-tailored plan.",
    },


    # ---------------- Dog care & grooming ----------------
    {
        "slug": "how-to-trim-dog-nails",
        "pillar": "dog-care",
        "title": "How to Trim a Dog's Nails Without Hitting the Quick",
        "url": "/dog-care/how-to-trim-dog-nails/",
        "description": "Overgrown nails change how a dog walks. Where the quick sits, how to find it on black nails, and a low-stress method that works even on dogs that hate it.",
        "lede": "Nail trimming is simple once you know where the quick is — and most nails are overgrown because owners are afraid of cutting it.",
        "eyebrow": "DOG CARE",
        "body": """
        <h2>Why overgrown nails are not just cosmetic</h2>
        <p>A dog's nails should clear the ground when it stands. When they touch the floor, every step pushes the toe joint upward and back, which changes the whole posture of the leg. Over months and years that contributes to splayed feet, altered gait, and arthritis in the toes and wrist.</p>
        <p>Long nails also curl under and press into the paw pads, which is painful in a way that is easy to miss because dogs do not limp until it is severe. And a long nail catches on fabric, carpet and car doors, and can tear off at the base — a genuinely painful injury.</p>
        <p>Most dogs' nails are overgrown for one reason: the owner tried once, hit the quick, the dog yelped, and neither of them wanted to repeat it.</p>

        <h2>Where the quick is</h2>
        <p>The quick is the blood and nerve supply that runs down the centre of the nail. On a clear or light-coloured nail you can see it as a pink core. Cut past it and the nail bleeds and hurts.</p>
        <table>
          <thead><tr><th>Nail type</th><th>How to find the limit</th></tr></thead>
          <tbody>
            <tr><td>Clear / light</td><td>The pink core is visible — leave 2 mm of clear nail beyond it</td></tr>
            <tr><td>Black</td><td>Cut 1–2 mm at a time and look at the cut face. A chalky grey-white centre means keep going slowly; a dark dot or a pinkish tinge in the middle means stop</td></tr>
            <tr><td>Dewclaw (the thumb-like nail higher up the leg)</td><td>Same rule, but it never touches the ground so it never wears down — it needs trimming most often and is the one people forget</td></tr>
          </tbody>
        </table>
        <div class="callout">On a black nail, cut less than you think you need and come back in two weeks. A nail cut too short takes weeks to recover and sets the training back months; a nail cut slightly too long costs nothing.</div>

        <h2>Tools</h2>
        <p><strong>Scissor-style clippers</strong> are the most controllable for most owners — you can see the blade and the nail at the same time.</p>
        <p><strong>Guillotine clippers</strong> work but tend to crush thick nails rather than cut cleanly, which is uncomfortable for large dogs with hard nails.</p>
        <p><strong>A rotary grinder (Dremel type)</strong> is the safest option once a dog accepts it, because it removes material in tiny increments and cannot take off a large slice by accident. It also leaves a rounded tip instead of a sharp edge. The trade-off is noise, which needs its own desensitisation.</p>
        <p><strong>Styptic powder</strong> — or plain cornflour in an emergency — for a nail that bleeds.</p>

        <h2>The low-stress method</h2>
        <p>Do not start by picking up a foot and cutting. Build the tolerance first, in short sessions, over a week or two.</p>
        <p><strong>Step 1: handling.</strong> Touch each paw, hold it for two seconds, release, treat. Repeat until the dog stops pulling the foot away. Two minutes a day.</p>
        <p><strong>Step 2: the tool.</strong> Show the clippers, touch them to the nail without cutting, treat. The sound matters — several dogs are more bothered by the click than the cut.</p>
        <p><strong>Step 3: one nail.</strong> Cut a single nail, treat generously, stop for the day. One nail a day for a week is faster overall than a fight that ends the whole project.</p>
        <p><strong>Step 4: build up.</strong> Two nails, then a paw, then all four. Treat after every paw, not just at the end.</p>
        <p>Position matters too. For most dogs, the easiest is to have them standing on a non-slip surface with you beside or slightly behind, so you are not leaning over them. A nervous dog is often calmer on a table with a non-slip mat, at your chest height.</p>

        <h2>How to cut</h2>
        <p>Hold the paw firmly but not tightly. Place the blade across the nail at right angles to its length — not at an angle, which encourages splitting. Cut 1–2 mm at a time.</p>
        <p>On a dog whose nails have not been trimmed in a long time, the quick will have grown out along the nail. You cannot take it all back in one session. Trim a little every one to two weeks and the quick recedes gradually — this takes two to three months, and it is the correct way to shorten a badly overgrown nail.</p>

        <h2>If you cut the quick</h2>
        <p>Stay calm — your reaction sets the dog's. Apply styptic powder or cornflour with firm pressure for 30 seconds. If you have neither, press a clean cloth firmly. It usually stops within a couple of minutes.</p>
        <p>Do not panic and do not scold. Finish the session with a treat and stop for that day. A dog that has one bad experience and is forced through the rest of the nails will be harder next time.</p>

        <h2>How often</h2>
        <p>Every two to four weeks for most dogs. A dog that walks a lot on pavement wears the front nails down and may need the dewclaws and rear nails done more often than the fronts. Dogs that walk mainly on grass or soft ground need all four feet done on schedule.</p>
        <p>A useful test: stand the dog on a hard floor. If you can hear clicking, the nails are too long.</p>

        <h2>Dogs that genuinely will not tolerate it</h2>
        <p>Some dogs — often those with a history of a painful trim, or with nail-bed disease — will not accept clipping at home. Options that are better than a weekly fight:</p>
        <ul>
          <li><strong>Switch to a grinder.</strong> Many dogs that refuse clippers tolerate a grinder, because there is no sudden pressure.</li>
          <li><strong>Ask a vet nurse.</strong> Most practices offer nail trims cheaply, and a trained handler can do in two minutes what takes an owner twenty.</li>
          <li><strong>Ask about anxiety medication</strong> for pre-visit use if the dog is genuinely panicked. This is a legitimate welfare tool, not a last resort to be ashamed of.</li>
          <li><strong>Scratch board.</strong> A board covered in coarse sandpaper, taught as a trick, files the front nails while the dog digs at it. It does not solve dewclaws, but it genuinely reduces the frequency of clipping.</li>
        </ul>
        """,
        "faq": [
            ("How often should I trim my dog's nails?", "Every two to four weeks for most dogs. If you can hear the nails clicking on a hard floor, they are too long."),
            ("How do I find the quick on black nails?", "Cut 1–2 mm at a time and inspect the cut face. A chalky grey-white centre means continue slowly; a dark dot or pink tinge means stop."),
            ("What happens if I cut the quick?", "It bleeds and hurts. Apply styptic powder or cornflour with firm pressure for 30 seconds, keep calm, and stop the session for that day."),
            ("Can I use human nail clippers on a dog?", "No. They crush and split a dog's nail instead of cutting cleanly. Use scissor-style dog clippers or a rotary grinder."),
            ("Are long nails bad for dogs?", "Yes. They push the toe joint upward on every step, altering gait and contributing to arthritis, and they can curl into the paw pad."),
            ("Should I trim the dewclaws?", "Yes — they never touch the ground so they never wear down, and they are the nails most often forgotten and most likely to curl into the skin."),
            ("My dog hates having its nails trimmed. What can I do?", "Build tolerance in stages: handle the paws, then touch the tool, then one nail a day with generous treats. Many dogs that refuse clippers accept a grinder."),
            ("Can I shorten badly overgrown nails in one session?", "No. The quick grows out with the nail, so it has to recede gradually. Trim a little every one to two weeks over two to three months."),
        ],
        "related": ["how-to-brush-dog-teeth", "dog-ear-infection-symptoms", "how-to-leash-train-a-dog"],
        "sources": [
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("ASPCA — Dog Care",
             "https://www.aspca.org/pet-care/dog-care"),
            ("Merck Veterinary Manual — Dog Owners",
             "https://www.merckvetmanual.com/dog-owners"),
        ],
        "disclaimer": "Care guidance only, not veterinary advice. Nails that are torn, infected, or growing into the paw pad need a vet.",
    },

    {
        "slug": "how-to-brush-dog-teeth",
        "pillar": "dog-care",
        "title": "How to Brush a Dog's Teeth — A Step-by-Step Method",
        "url": "/dog-care/how-to-brush-dog-teeth/",
        "description": "Most dogs over three have dental disease. How to brush a dog's teeth without a fight: the right tools, a three-week training plan, and what actually works.",
        "lede": "Daily brushing is the only proven way to prevent periodontal disease in dogs. Done in stages, most dogs accept it within three weeks.",
        "eyebrow": "DOG CARE",
        "body": """
        <h2>Why this matters more than most owners think</h2>
        <p>By around three years of age, the majority of dogs have some degree of periodontal disease. It is the most common disease in dogs, and it is almost entirely preventable with one daily habit.</p>
        <p>The consequences are not cosmetic. Periodontal bacteria enter the bloodstream through inflamed gums and are associated with changes in the heart, kidneys and liver. A dog with painful gums often eats less, loses weight, and becomes withdrawn in ways owners attribute to ageing. Dental pain in dogs is chronically under-recognised because dogs do not stop eating until it is severe.</p>
        <p>The good news: brushing works, and a dog can be trained to accept it at almost any age.</p>

        <h2>The right tools</h2>
        <table>
          <thead><tr><th>Item</th><th>What to get</th><th>What to avoid</th></tr></thead>
          <tbody>
            <tr><td>Toothpaste</td><td>Dog-specific enzymatic paste — poultry or malt flavour</td><td><strong>Human toothpaste.</strong> Contains fluoride and often xylitol, both toxic to dogs, and the foaming agent makes them gag</td></tr>
            <tr><td>Brush</td><td>Soft-bristled dog toothbrush, or a finger brush to start</td><td>Human medium or hard brushes — too coarse for a dog's gum line</td></tr>
            <tr><td>Alternative</td><td>A soft gauze square wrapped round a finger works well for large dogs</td><td>Cotton buds — too small, and they push debris into the gum line</td></tr>
          </tbody>
        </table>
        <p>Do not use bicarbonate of soda as a substitute paste. It is abrasive on enamel, and in quantity it disturbs the dog's acid-base balance. Dog toothpaste is cheap; human toothpaste is a poisoning risk.</p>

        <h2>The three-week training plan</h2>
        <p>Most brushing failures are not technique problems — they happen because the owner went from zero to a full brush in one session. Build it in stages, and stop each session while the dog is still comfortable.</p>
        <table>
          <thead><tr><th>Week</th><th>What you do</th><th>Session length</th></tr></thead>
          <tbody>
            <tr><td>1</td><td>Let the dog lick paste off your finger. Nothing else. Praise, finish.</td><td>10–20 seconds</td></tr>
            <tr><td>2</td><td>Rub paste onto the outer surface of the canine teeth with a finger, then a finger brush</td><td>20–30 seconds</td></tr>
            <tr><td>3</td><td>Introduce the brush, one or two strokes per side, then build up</td><td>30–60 seconds</td></tr>
            <tr><td>Week 4+</td><td>Full brush, all outer surfaces</td><td>1–2 minutes</td></tr>
          </tbody>
        </table>
        <p>Do this at a calm time, not when the dog is excited about a walk. Many owners find it easiest after the evening meal, when the dog is settled. Keep sessions short and end on success — a two-second session that goes well is worth more than a two-minute session that ends in a struggle.</p>

        <h2>The technique</h2>
        <p><strong>Angle.</strong> Hold the brush at about 45 degrees to the tooth, pointing toward the gum line. That is where plaque accumulates and where periodontal disease starts.</p>
        <p><strong>Motion.</strong> Small circles along the gum line, then a sweep downward toward the tip of the tooth. Work in sections: back molars on one side, then the canines, then the incisors at the front.</p>
        <p><strong>Focus on the outer surfaces.</strong> That is where plaque forms; the inner surfaces are cleaned largely by the tongue and are hard to reach without a fight. Brushing the outside well beats a stressful attempt at both.</p>
        <p><strong>Do not force the mouth open.</strong> Lift the lip with one hand while supporting the head with the other. A dog that has its mouth held open will struggle; a dog whose lip is lifted usually will not.</p>
        <div class="callout">If the gums bleed during brushing, do not stop — mild bleeding in an early-gum-disease dog usually improves within a week or two of daily brushing, because the inflammation is what is bleeding. Bleeding that gets worse, or that comes with a bad smell, needs a vet.</div>

        <p><strong>If the puppy treats the brush as a chew toy</strong>, that is not a toothbrushing problem and no amount of paste will fix it: a brush handle at mouth height is a chew, the same as a hand or a leash. End the session the moment teeth close on the handle, swap in something legal to bite, and come back tomorrow &mdash; the sequence is in <a href="/dog-training/how-to-stop-puppy-biting/">how to stop puppy biting</a>. Brushing a puppy whose mouth is already trained takes about a week; training the mouth through a toothbrush takes months.</p>
        <h2>How often is enough</h2>
        <p>Daily is the target: plaque mineralises into tartar within about 24–48 hours, and once it hardens, brushing cannot remove it. Every other day is the realistic minimum for meaningful protection. Once a week is mostly symbolic — better than nothing, but not disease-preventing.</p>
        <p>If your routine can only support three sessions a week, do three sessions, and add a dental chew on the other days. Partial protection is worth having.</p>

        <h2>What else helps, and how much</h2>
        <table>
          <thead><tr><th>Method</th><th>Evidence</th><th>Reality</th></tr></thead>
          <tbody>
            <tr><td>Brushing</td><td>Strong</td><td>The reference standard</td></tr>
            <tr><td>Dental chews with the VOHC seal</td><td>Moderate</td><td>Genuinely helps between brushings; check the calorie count</td></tr>
            <tr><td>Dental diets</td><td>Moderate</td><td>Kibble designed to scrub; useful for dogs that will not tolerate brushing</td></tr>
            <tr><td>Water additives</td><td>Weak to moderate</td><td>Some help; a dog that drinks little gets little benefit</td></tr>
            <tr><td>Raw bones</td><td>Mixed</td><td>Can clean teeth but carry fracture and bacterial risks — not a recommendation</td></tr>
            <tr><td>Antlers and hard nylon</td><td>None</td><td>High slab-fracture risk on the carnassial teeth. Avoid</td></tr>
          </tbody>
        </table>
        <p>Look for the VOHC (Veterinary Oral Health Council) seal on chews and diets. It means the product has been tested against a standard, which most dental products have not.</p>

        <h2>Professional cleaning, and the anaesthesia question</h2>
        <p>Brushing prevents disease; it does not remove tartar that has already formed. A dog with visible tartar, inflamed gums or bad breath needs a professional scale and polish, and that requires general anaesthesia — the cleaning has to go under the gum line, which cannot be done on a conscious dog.</p>
        <p><strong>Avoid "anaesthesia-free dental cleaning".</strong> It is offered widely and it is a bad deal: only the visible crown surface can be scaled, the subgingival deposits that cause disease are untouched, and the process often damages the enamel. Worse, it creates the impression that the mouth has been treated, which delays the procedure that would actually help. The American Veterinary Dental College advises against it.</p>

        <h2>Warning signs that need a vet, not a brush</h2>
        <ul>
          <li>Persistent bad breath that returns quickly after brushing.</li>
          <li>Gums that are red, swollen, or bleeding spontaneously.</li>
          <li>Loose teeth, or a tooth that has changed colour.</li>
          <li>Chewing on one side, dropping food, or refusing hard food.</li>
          <li>Pawing at the mouth or rubbing the face on furniture.</li>
          <li>Swelling under the eye — a tooth-root abscess can drain there.</li>
          <li>Sudden refusal to eat, with drooling.</li>
        </ul>
        """,
        "faq": [
            ("How often should I brush my dog's teeth?", "Daily is ideal — plaque hardens into tartar within 24–48 hours. Every other day is the realistic minimum for disease prevention. Once a week offers little protection."),
            ("Can I use human toothpaste on my dog?", "No. Human toothpaste contains fluoride and often xylitol, both toxic to dogs, and the foaming agent makes them gag. Use dog-specific enzymatic paste."),
            ("What if my dog won't let me brush its teeth?", "Build it in stages over three weeks: paste on a finger, then a finger brush, then a soft brush, keeping each session under 30 seconds at first. End on success rather than pushing through resistance."),
            ("Do dental chews replace brushing?", "No, but VOHC-approved chews help between brushings. They are a supplement to brushing, not a replacement."),
            ("Why do my dog's gums bleed when I brush?", "Mild bleeding from inflamed gums usually improves within a week or two of daily brushing. Bleeding that worsens, or comes with a bad smell, needs a vet."),
            ("Is anaesthesia-free teeth cleaning safe?", "It is not recommended. It only cleans the visible crown, leaves the disease-causing deposits under the gum line, and can damage enamel while creating a false sense of security."),
            ("How do I know if my dog has dental disease?", "Bad breath, red or bleeding gums, tartar on the teeth, chewing on one side, dropping food, or pawing at the mouth. Most dogs over three have some degree of it."),
            ("Can puppies have their teeth brushed?", "Yes — start early with a finger and paste so the habit forms before the adult teeth arrive. Puppies lose their baby teeth around 4–6 months, so keep sessions gentle during that period."),
        ],
        "related": ["how-to-trim-dog-nails", "how-much-to-feed-my-dog", "dog-ear-infection-symptoms"],
        "sources": [
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("Merck Veterinary Manual — Dog Owners: Digestive Disorders",
             "https://www.merckvetmanual.com/dog-owners/digestive-disorders-of-dogs"),
            ("ASPCA — Dog Care",
             "https://www.aspca.org/pet-care/dog-care"),
        ],
        "disclaimer": "Care guidance only, not veterinary advice. Bad breath, bleeding gums, loose teeth or facial swelling need a veterinary dental examination.",
    },


    # ---------------- Cat care ----------------
    {
        "slug": "cat-litter-training",
        "pillar": "cat",
        "title": "Cat Litter Training — Faster Than You Think",
        "url": "/cat/cat-litter-training/",
        "description": "Most cats litter train themselves. How to set up the box right, where to place it, and how to fix the few things that cause accidents outside the box.",
        "lede": "Cats are naturally clean and most use a litter box with almost no teaching. The work is in the setup: the right box, the right litter, and a good location.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>The good news: cats arrive pre-trained</h2>
        <p>Kittens learn to dig and bury from their mother by around four weeks, and the instinct to use loose substrate is strong enough that most cats will use any reasonable tray put in front of them. Litter training is not really training — it is setting up an environment that does not give the cat a reason to refuse.</p>
        <p>Almost every "litter problem" is one of four things: the box is wrong, the litter is wrong, the location is wrong, or the cat is in pain. The rest of this page works through those in order.</p>

        <h2>The box: size, number and type</h2>
        <table>
          <thead><tr><th>Rule</th><th>What it means in practice</th></tr></thead>
          <tbody>
            <tr><td>One per cat, plus one</td><td>Two cats need three boxes. Three cats need four.</td></tr>
            <tr><td>Length = 1.5 × body length</td><td>Nose to base of tail, then add half. Most commercial boxes are too small.</td></tr>
            <tr><td>Open, not covered</td><td>Covered boxes trap smell and give a cat only one exit — a real problem in a multi-cat home.</td></tr>
            <tr><td>Low entry for seniors</td><td>A high-sided box is a barrier for a cat with arthritis. Cut a doorway into the side.</td></tr>
          </tbody>
        </table>
        <p>Box size is the most commonly ignored rule. A cat needs to be able to turn around fully and dig without touching the sides. A box the length of the cat is a box the cat will eventually stop using.</p>

        <h2>Choosing the litter</h2>
        <p>Cats have preferences, and they are usually conservative. The safest choice is an <strong>unscented, clumping, fine-grain</strong> litter — closest in texture to sand, which is what the instinct is calibrated for.</p>
        <ul>
          <li><strong>Unscented.</strong> Perfumed litter is for humans. Many cats actively avoid it.</li>
          <li><strong>Fine grain clumping.</strong> Easy to dig, easy to keep clean.</li>
          <li><strong>Depth of 5–7 cm.</strong> Enough to dig and bury; too little and the cat cannot cover, which is stressful.</li>
          <li><strong>Change brand gradually.</strong> Mix the new litter into the old over a week.</li>
        </ul>
        <p>Pelleted wood, tofu and crystal litters all work for many cats. If you are switching because of a problem, change one thing at a time so you can tell what fixed it.</p>

        <h2>Where to put it</h2>
        <p>A cat will not use a box it considers unsafe or disgusting. The placement rules:</p>
        <ul>
          <li><strong>Quiet</strong> — not next to a washing machine, boiler, or a door that slams.</li>
          <li><strong>Two exits from the room</strong> where possible. A box in a dead-end corner is a trap for a low-ranking cat in a multi-cat home.</li>
          <li><strong>Away from food and water.</strong> Cats will not eat next to where they toilet, and putting the bowl beside the box can reduce water intake — which matters for urinary health.</li>
          <li><strong>Not hidden in a distant basement.</strong> Convenience matters: a cat in a hurry will use the nearest acceptable surface, and if the box is two floors away, the bath mat becomes acceptable.</li>
        </ul>

        <h2>Training a kitten or a new cat</h2>
        <p><strong>Start small.</strong> Confine a new kitten to one room with the box, food and bed for the first few days, then open up the house. A kitten that cannot find the box in a large house will not use it.</p>
        <p><strong>Use timing.</strong> Put the kitten in the box after every meal, after every nap, and after every play session. Those are the three moments a kitten needs to go. Scratch the litter gently with a finger to demonstrate.</p>
        <p><strong>Praise, never punish.</strong> If the kitten goes in the box, calm praise. If it goes elsewhere, clean it with an enzyme cleaner and move the waste into the box so the scent guides it — then place the kitten in the box immediately afterwards.</p>
        <div class="callout warn">Never rub a cat's nose in waste or use a spray bottle. It teaches fear of the owner, not the location, and cats that are punished around the box often start avoiding the box entirely.</div>

        <h2>Maintenance: the part that prevents most problems</h2>
        <table>
          <thead><tr><th>Task</th><th>Frequency</th><th>Why it matters</th></tr></thead>
          <tbody>
            <tr><td>Scoop solids</td><td>Twice daily</td><td>Cats will refuse a box with waste in it — this is the number one cause of accidents</td></tr>
            <tr><td>Stir the litter</td><td>Daily</td><td>Stops clumps sticking to the base</td></tr>
            <tr><td>Top up litter</td><td>As needed</td><td>Depth drops as litter is removed with clumps</td></tr>
            <tr><td>Full change and wash</td><td>Every 2–4 weeks</td><td>Wash with unscented soap; avoid strong disinfectants</td></tr>
          </tbody>
        </table>
        <p>Two boxes scooped twice a day beats one box scooped twice a day, by a wider margin than most people expect. If you can only do one thing, add a box.</p>

        <h2>When a trained cat stops using the box</h2>
        <p>A sudden change in a cat that was reliable is a signal, not defiance. Work down this list in order.</p>
        <table>
          <thead><tr><th>Possible cause</th><th>How to check</th></tr></thead>
          <tbody>
            <tr><td><strong>Medical — cystitis, stones, blockage</strong></td><td>Vet first, always. Straining with little output in a male cat is an emergency.</td></tr>
            <tr><td>Dirty box</td><td>Is it scooped twice a day? Be honest.</td></tr>
            <tr><td>Litter change</td><td>Did the brand, texture or scent change recently?</td></tr>
            <tr><td>Box moved or replaced</td><td>A new box, or a clean box that lost its familiar smell, can trigger avoidance</td></tr>
            <tr><td>New stressor</td><td>New pet, new baby, builders, a move, a new cat outside the window</td></tr>
            <tr><td>Multi-cat conflict</td><td>Is one cat guarding the path to the box?</td></tr>
            <tr><td>Arthritis</td><td>Senior cat, high-sided box — can it step in comfortably?</td></tr>
          </tbody>
        </table>
        <p>Clean every accident with a biological enzyme cleaner, not a normal household spray. Residual scent tells the cat the spot is a legitimate toilet. A UV torch in a dark room will reveal marks you have not found.</p>

        <h2>Moving house with a cat</h2>
        <p>Set up one room first — box, food, water, bed, and something that smells of the old home. Keep the cat in that room for two or three days, then let it explore the rest of the house with the door open. Put a box on each floor during the first weeks. A cat that cannot find a box in an unfamiliar house will not wait.</p>

        <h2>Senior cats</h2>
        <p>Arthritis is the most under-recognised cause of litter box failure in older cats. The changes that help: a box with a low entry (or a cut-down side), one box per floor so the cat does not have to manage stairs, a softer litter if the cat's paws are sore, and a ramp to favourite resting spots. If a previously reliable older cat starts missing the box, ask the vet about pain relief before assuming a behaviour problem.</p>
        <p>If the box is clean, large enough and well placed and the cat still avoids it, the cause is usually medical or stress rather than training \u2014 work through <a href="/cat/cat-not-using-litter-box/">why cats stop using the litter box</a> in that order, vet first.</p>
        """,
        "faq": [
            ("How long does it take to litter train a cat?", "Most cats and kittens learn within days with a well-placed, clean box — they are naturally inclined to bury waste. A kitten raised with a mother is usually already trained by four weeks."),
            ("Why is my cat pooping outside the litter box?", "Usually a dirty box, a box that is too small or covered, a location it dislikes, or a medical issue. Rule out pain first, then fix the setup."),
            ("How many litter boxes do I need?", "One per cat plus one extra. Two cats do best with three boxes in separate locations — not three boxes side by side."),
            ("What is the best litter for a cat?", "An unscented, fine-grain clumping litter, about 5–7 cm deep. Most cats avoid perfumed litters and prefer a sand-like texture."),
            ("Should I use a covered litter box?", "Usually not. Covered boxes trap odour and leave only one exit, which is a real problem in homes with more than one cat."),
            ("Why did my cat suddenly stop using the litter box?", "A sudden change in a reliable cat is usually medical — cystitis, stones or pain — or a new stressor. See a vet first, then check litter, box and location."),
            ("How often should I change the litter completely?", "Every two to four weeks, with daily scooping of solids twice a day. Wash the box with unscented soap rather than strong disinfectants."),
            ("How do I stop my cat peeing outside the box after cleaning?", "Clean with a biological enzyme cleaner, not household spray. Residual scent marks the spot as a toilet and invites repeat use."),
        ],
        "related": ["cat-not-using-litter-box", "cat-spraying-how-to-stop", "signs-of-stress-in-cats"],
        "sources": [
            ("Cornell Feline Health Center",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center"),
            ("ASPCA — Cat Care",
             "https://www.aspca.org/pet-care/cat-care"),
            ("International Cat Care — Advice",
             "https://icatcare.org/advice/"),
            ("Merck Veterinary Manual — Behavior of Cats",
             "https://www.merckvetmanual.com/cat-owners/behavior-of-cats"),
        ],
        "disclaimer": "Cat care guidance only. Sudden litter box avoidance warrants a vet check for urinary issues.",
    },

    {
        "slug": "cat-scratching-furniture",
        "pillar": "cat",
        "title": "How to Stop a Cat Scratching Furniture",
        "url": "/cat/cat-scratching-furniture/",
        "description": "Cats scratch to mark territory and shed old claw sheaths — not to ruin your sofa. How to redirect them to posts and make your furniture less appealing.",
        "lede": "Scratching is normal cat behavior you cannot train away — but you can redirect it. Give appealing posts and make the furniture boring.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>Why cats scratch, and why punishment never works</h2>
        <p>Scratching is not destruction and it is not spite. It does four things at once: it sheds the outer sheath of the claw, it stretches the muscles of the shoulders and back, it leaves visible marks that read as territory to other cats, and it deposits scent from glands between the paw pads.</p>
        <p>That last point is why punishment backfires so reliably. A cat that is squirted or shouted at while scratching does not learn "don't scratch" — it learns "don't scratch <em>while the human is watching</em>", and it moves to a quieter corner of the same sofa. You lose the ability to see where the marking is happening, which makes the problem harder, not easier.</p>

        <h2>The three features that make a post get used</h2>
        <p>Most rejected scratching posts were rejected for measurable reasons. Get these three right and the odds improve immediately.</p>
        <table>
          <thead><tr><th>Feature</th><th>What works</th><th>What fails</th></tr></thead>
          <tbody>
            <tr><td>Height</td><td>Tall enough that the cat can stretch fully upright — at least 80 cm, more for a large cat</td><td>Knee-height posts the cat cannot extend on</td></tr>
            <tr><td>Stability</td><td>Base heavy enough that it does not wobble or tip when pulled</td><td>A post that rocks — cats will not commit weight to it</td></tr>
            <tr><td>Material</td><td>Sisal rope wound around a post, or corrugated cardboard</td><td>Smooth carpet that gives no resistance and shreds</td></tr>
          </tbody>
        </table>
        <p>The single most common mistake is buying a post that is too short. A cat wants to hang its full body weight off the front paws and stretch — a short post forces it into a crouch, which is not the movement it is trying to perform.</p>

        <h2>Vertical or horizontal?</h2>
        <p>Cats have a preference and they will tell you which. A cat that scratches the arm of the sofa, the door frame, or the corner of the wall wants <strong>vertical</strong>. A cat that scratches the carpet, a rug, or the top of a wooden floor wants <strong>horizontal</strong> — provide a cardboard scratcher laid flat.</p>
        <p>Many cats want both, at different times. If you only offer vertical and the cat keeps going for the rug, you have offered the wrong thing, not a bad cat.</p>

        <h2>Where to put it</h2>
        <p>Position matters more than most people expect. Put a post:</p>
        <ul>
          <li><strong>Right next to the furniture being scratched</strong> — this is the single highest-value placement, because it competes directly with the existing habit.</li>
          <li><strong>Next to where the cat sleeps.</strong> Most scratching happens on waking, as a stretch. A post by the sleeping spot gets used several times a day for free.</li>
          <li><strong>Near the entrance to the room</strong>, and near the main path through the house.</li>
        </ul>
        <p>One post in a spare room will not compete with a sofa in the living room. In a multi-cat household, one per room the cat spends time in is closer to right than one per house.</p>

        <h2>How to redirect, step by step</h2>
        <p><strong>1. Make the post more interesting than the sofa.</strong> Rub catnip or silvervine on the sisal, or hang a toy from the top. Some cats ignore both; a piece of string dragged up the post works on nearly all of them.</p>
        <p><strong>2. Move the cat, don't move the post.</strong> When you catch the cat scratching furniture, pick it up calmly and place it on the post — front paws on the sisal. Do not scold. Praise and treat when it scratches the post on its own.</p>
        <p><strong>3. Make the furniture unrewarding.</strong> Double-sided tape on the scratched corner, a throw over the arm, or a sheet of aluminium foil. Cats dislike the feel and the noise. This is temporary — it buys time for the new habit to form, usually two to four weeks.</p>
        <p><strong>4. Do not remove the tape too early.</strong> The most common failure is taking the deterrent off after three days, at which point the cat returns to the sofa and the post goes back to being ignored.</p>

        <h2>Nail trims and soft caps</h2>
        <p><strong>Trimming</strong> every two to three weeks reduces the damage each scratch does, even though it does nothing about the motivation. Cut only the clear tip, well in front of the pink quick — cutting into the quick is painful and makes the cat uncooperative for months. If you are unsure, ask a vet nurse to show you once.</p>
        <p><strong>Soft plastic caps</strong> glued over the claws are safe and effective for furniture protection, and they last four to six weeks. They must be replaced as the claw grows, and they do not remove the need to scratch — the post stays essential.</p>

        <h2>Why declawing is not an option</h2>
        <p>Declawing is not nail removal. It is amputation of the last bone of each toe — ten separate amputations, equivalent to removing the tips of a person's fingers at the last joint. Documented consequences include chronic pain, reluctance to use the litter box (because scratching in litter hurts), increased biting, and lifelong gait changes.</p>
        <p>It is banned or restricted in much of Europe, in parts of Canada and Australia, and in several US states and cities. Every major veterinary behaviour body advises against it. If a landlord or a partner is pushing for it, the answer is a behaviour consultation, not surgery.</p>

        <h2>Special cases</h2>
        <p><strong>Senior cats.</strong> Arthritis makes stretching on a tall post painful. Add a low, horizontal scratcher and a ramp to the favourite high spot. A cat that suddenly stops scratching and starts missing the litter box may be in pain, not badly behaved.</p>
        <p><strong>Kittens.</strong> Scratch drive is strongest during play and after sleep. Provide a post next to the play area and redirect every time — this is the easiest age at which to build the habit.</p>
        <p><strong>Multi-cat homes.</strong> Scratching is also communication between cats. A household with four cats needs several posts in separate locations, or the lowest-ranked cat will scratch where it feels safe and that is usually the back of a sofa.</p>
        <p>Scratching is one of three behaviours that usually travel together, because all three are outlets for the same unmet need. If your cat is also <a href="/cat/cat-spraying-how-to-stop/">spraying indoors</a> or <a href="/cat/why-does-my-cat-meow-at-night/">calling at night</a>, treat the routine and the territory first — adding posts to an anxious house fixes the sofa and nothing else.</p>
        """,
        "faq": [
            ("How do I stop my cat scratching the couch?", "Put an appealing post right beside the couch, use catnip or a toy to draw attention to it, and make the couch unrewarding with double-sided tape or a cover for two to four weeks. Reward post use."),
            ("Should I declaw my cat?", "No. Declawing amputates the last bone of each toe — ten amputations — and causes chronic pain and behaviour problems. It is banned in many countries. Redirect scratching instead."),
            ("Do claw caps work?", "Yes. Soft caps protect furniture for four to six weeks and are safe. They do not remove the need to scratch, so keep the posts."),
            ("Why won't my cat use the scratching post?", "Usually because it is too short, unstable, or made of smooth carpet. It needs to be tall enough for a full stretch, heavy enough not to wobble, and covered in sisal or cardboard."),
            ("How tall should a scratching post be?", "At least 80 cm for an average cat, and taller for a large breed — the cat must be able to stretch fully upright with front paws extended."),
            ("Does punishing a cat for scratching work?", "No. Punishment teaches the cat to scratch out of sight, which makes the problem invisible rather than solved, and damages trust."),
            ("How often should I trim my cat's claws?", "Every two to three weeks. Cut only the clear tip in front of the pink quick — cutting into the quick is painful."),
            ("Do cats prefer vertical or horizontal scratchers?", "It varies. A cat scratching the sofa arm or door frame wants vertical; a cat scratching the carpet wants horizontal. Many want both."),
        ],
        "related": ["cat-litter-training", "cat-spraying-how-to-stop", "signs-of-stress-in-cats"],
        "sources": [
            ("ASPCA — Common Cat Behavior Issues",
             "https://www.aspca.org/pet-care/cat-care/common-cat-behavior-issues"),
            ("Cornell Feline Health Center — Feline Health Topics",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics"),
            ("International Cat Care — Advice",
             "https://icatcare.org/advice/"),
            ("Merck Veterinary Manual — Behavior of Cats",
             "https://www.merckvetmanual.com/cat-owners/behavior-of-cats"),
        ],
        "disclaimer": "Cat care guidance only. Sudden changes in scratching or litter habits warrant a vet check for pain or illness.",
    },

    {
        "slug": "cat-spraying-how-to-stop",
        "pillar": "cat",
        "title": "How to Stop a Cat Spraying Indoors",
        "url": "/cat/cat-spraying-how-to-stop/",
        "description": "Spraying is scent-marking, not a litter box problem. How to reduce stress, clean with enzymes, and use pheromones and consider neutering to stop it for good.",
        "lede": "Spraying is your cat marking territory with urine on vertical surfaces — different from litter accidents. The fix is reducing stress and conflict, not punishment.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>Spraying or urinating outside the box? They are different problems</h2>
        <p>Getting this distinction right decides whether you fix it in a week or fight it for a year. They look similar in a house and have almost nothing in common in cause.</p>
        <table>
          <thead><tr><th></th><th>Spraying (marking)</th><th>Inappropriate urination</th></tr></thead>
          <tbody>
            <tr><td>Posture</td><td>Standing, tail up and often quivering, urine directed backwards at a vertical surface</td><td>Crouching, normal squat, urine on a horizontal surface</td></tr>
            <tr><td>Volume</td><td>Small — a few millilitres</td><td>Normal or large amount</td></tr>
            <tr><td>Height</td><td>Usually 20–60 cm up a wall, door, curtain or chair back</td><td>On the floor, a bed, in the bath</td></tr>
            <tr><td>Typical cause</td><td>Territorial stress — other cats, changes, conflict</td><td>Medical (cystitis, stones, arthritis) or litter aversion</td></tr>
          </tbody>
        </table>
        <p>If it is crouching and producing a full bladder's worth, stop reading about marking and read <a href="/cat/cat-litter-training/">litter box avoidance</a> instead — and book a vet visit, because urinary disease in cats is common and painful.</p>

        <h2>Rule out medical causes first</h2>
        <p>Spraying is behavioural, but cats in pain also mark. Before treating this as a stress problem, have a vet check for:</p>
        <ul>
          <li><strong>Feline lower urinary tract disease (FLUTD)</strong> — cystitis is extremely common in cats and causes frequent, painful urination that can look like marking.</li>
          <li><strong>Bladder stones or crystals</strong> — a male cat with an obstruction is a genuine emergency and can die within 24–48 hours. Straining with no urine produced is an emergency, not a behaviour issue.</li>
          <li><strong>Hyperthyroidism and diabetes</strong> — both increase urination.</li>
          <li><strong>Arthritis</strong> — a cat that cannot comfortably get into the box may urinate somewhere easier to reach.</li>
        </ul>
        <div class="callout warn">A male cat straining in the litter box with little or nothing coming out, crying, or licking at the genitals needs a vet now. That is a urethral obstruction, not marking, and it is fatal without treatment.</div>

        <h2>Why cats mark: the territorial math</h2>
        <p>Cats mark when they perceive that their territory is contested, unstable, or too small for the number of cats in it. The usual triggers, in rough order of frequency:</p>
        <ul>
          <li><strong>Other cats outdoors</strong> — visible through a window or glass door, or entering through a cat flap. This is the most under-diagnosed trigger: the cat is not in the house and the owner never sees it.</li>
          <li><strong>Too many cats in too little space</strong>, or a change in the group's dynamics.</li>
          <li><strong>New furniture, a new baby, a new partner, a renovation</strong> — anything that changes the smell of the core territory.</li>
          <li><strong>A move</strong>, especially in the first weeks when the cat has no established scent map.</li>
          <li><strong>Unneutered males</strong>, and females in season.</li>
        </ul>

        <h2>Neutering: the biggest single lever</h2>
        <p>Around 90% of entire male cats spray, and neutering reduces or eliminates it in the large majority — roughly 80–90% stop, with the best results when the operation happens before the habit is established. A male neutered after years of marking often reduces but does not fully stop, because the behaviour has become a learned routine on top of the hormonal drive.</p>
        <p>Females spray far less often, but spaying removes the oestrus-driven marking entirely. If a cat in the house is entire, that is the first thing to change.</p>

        <h2>Cleaning: the part most people get wrong</h2>
        <p>Cat urine contains uric acid crystals that bind to porous surfaces and keep releasing scent for years. Ordinary household cleaner removes the smell for humans and leaves the marker intact for the cat — which is why the same corner gets marked again and again.</p>
        <p>Use a <strong>biological enzyme cleaner</strong>, flood the area rather than wiping it, and let it air dry rather than towelling it off — the enzymes need contact time. For carpets, work it down to the underlay. If the spot keeps coming back, a UV torch in a dark room will find dried marks you never knew about, including on skirting boards and the backs of furniture.</p>
        <p>Do not use ammonia-based cleaners. Urine contains ammonia, so an ammonia cleaner reads to the cat as "another cat's mark here", which invites overmarking. Do not use bleach either — the chlorine smell is unpleasant to cats and the mixture with urine is not something to create indoors.</p>

        <h2>Reducing the territorial pressure</h2>
        <p><strong>Block the view of outdoor cats.</strong> Frosted film on the lower half of the window, or a curtain drawn to cat height. It sounds trivial; it is often the whole fix.</p>
        <p><strong>Stop cats entering.</strong> Lock or microchip the cat flap. If a neighbour's cat comes in to eat, that is a direct territorial invasion and the marking will continue until it stops.</p>
        <p><strong>Increase resources so nobody competes.</strong> The rule is one litter box per cat plus one, in separate locations; separate feeding stations; multiple water sources; and vertical space — shelving, cat trees, high resting spots — so a lower-ranked cat can get out of sight. Resource competition is a major driver of marking in multi-cat homes.</p>
        <p><strong>Use synthetic pheromones.</strong> A plug-in diffuser (Feliway Classic) in the main marked room reduces anxiety-driven marking in a meaningful share of households. It is not a cure alone, and it takes a few weeks. It is worth trying because it is cheap and harmless.</p>

        <h2>What not to do</h2>
        <p><strong>Do not punish.</strong> Shouting, spraying water, or pushing the cat's nose in it does three things: it raises the anxiety that causes marking, it teaches the cat to mark where you cannot see, and it damages the relationship that makes the cat feel secure in the territory. All three make the problem worse.</p>
        <p><strong>Do not confine the cat indefinitely</strong> as a solution. Short-term confinement to a small, scent-familiar room can be part of a reset in a multi-cat conflict, but it is a technique with a plan and an end point, not a permanent answer.</p>
        <p><strong>Do not add another cat</strong> to "keep it company". It increases competition for territory and usually increases marking.</p>

        <h2>When to ask for medication</h2>
        <p>If marking continues after neutering, medical clearance, environmental change, pheromones and six to eight weeks of consistent work, a behaviourally trained vet can prescribe. Clomipramine and fluoxetine are the two most used, and both have reasonable evidence for reducing anxiety-driven marking in cats.</p>
        <p>Medication is not a failure and it is not a sedative — it lowers the anxiety baseline enough for the environmental work to take effect. It is usually combined with behaviour modification, not used instead of it.</p>
        <p>If marking started after a household change \u2014 a move, a new baby, building work, or a new cat next door \u2014 treat it as a <a href="/cat/signs-of-stress-in-cats/">stress signal</a> rather than a habit. The spraying is usually just the most visible part of a wider picture, and cleaning without addressing the stress gets you a repeat performance in a few weeks.</p>
        <p>Marking also tends to arrive with company. Two other behaviours come from the same under-stimulated, insecure territory, and they are worth fixing in the same pass: <a href="/cat/why-does-my-cat-meow-at-night/">night-time calling</a> and <a href="/cat/cat-scratching-furniture/">scratching the furniture</a>. A cat that is marking the door frame, yelling at 3 a.m. and shredding the sofa arm is not three problems — it is one cat with nothing to do and no room that feels like its own.</p>
        """,
        "faq": [
            ("Is cat spraying the same as peeing outside the box?", "No. Spraying is a small amount on a vertical surface with the tail up, for marking. Accidents are a full-volume crouching urination on the floor, usually medical or litter-related."),
            ("Will neutering stop my cat spraying?", "Usually — roughly 80–90% of males stop or greatly reduce, with the best results when neutered before the habit forms. An older male may reduce rather than stop completely."),
            ("How do I clean cat spray?", "Use a biological enzyme cleaner, flood the area and let it air dry so the enzymes have contact time. Never use ammonia or bleach — ammonia smells like urine and invites remarking."),
            ("Why has my cat suddenly started spraying?", "The most common triggers are another cat outside the window, a new cat or pet in the home, a move or renovation, and resource competition. Rule out urinary disease first."),
            ("Does spraying mean my cat is angry at me?", "No. It is territorial communication driven by insecurity, not spite. Punishment increases anxiety and makes marking more likely, and it teaches the cat to hide it."),
            ("Do pheromone diffusers work for spraying?", "They help in a meaningful share of cases by lowering anxiety, and they are cheap and harmless. They work best combined with environmental changes, not alone."),
            ("Can female cats spray?", "Yes, though less often than males. Entire females spray around oestrus; spaying removes that driver."),
            ("When should I see a vet about spraying?", "Immediately if the cat is straining to urinate with little output, especially a male — that is a possible obstruction and an emergency. Otherwise, see a vet early to rule out FLUTD before treating it as behaviour."),
        ],
        "related": ["signs-of-stress-in-cats", "why-does-my-cat-meow-at-night", "cat-scratching-furniture"],
        "sources": [
            ("ASPCA — Common Cat Behavior Issues",
             "https://www.aspca.org/pet-care/cat-care/common-cat-behavior-issues"),
            ("Merck Veterinary Manual — Behavior of Cats",
             "https://www.merckvetmanual.com/cat-owners/behavior-of-cats"),
            ("Cornell Feline Health Center",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center"),
            ("International Cat Care — Advice",
             "https://icatcare.org/advice/"),
        ],
        "disclaimer": "Cat care guidance only. Straining to urinate with little or no output, especially in a male cat, is an emergency — see a vet immediately.",
    },


    # ---------------- Reviews / best ----------------
    {
        "slug": "best-dog-crate",
        "pillar": "best",
        "title": "Best Dog Crate 2026: 5 Picks by Size & Price",
        "url": "/best/dog-crate/",
        "description": "The 5 best dog crates for 2026 compared: prices, sizes, dividers and failure modes for the MidWest iCrate, Ultima Pro, Amazon Basics, Petmate Sky Kennel and Gunner G1.",
        "lede": "Five crates cover almost every dog: a divider wire crate for a puppy, a heavier wire crate for a strong dog, a budget folding crate, an airline plastic crate, and a crash-tested box for serious road miles. Sizes and price bands below.",
        "eyebrow": "REVIEWS",
        "body": """
        <h2>The 5 best dog crates for 2026</h2>
        <p>Quick compare — then each pick in detail. Price bands are typical US retail ranges and move around; the link under each pick goes to where you can check today's price.</p>
        <table>
          <thead><tr><th>Model</th><th>Type</th><th>Sizes</th><th>Rough price</th><th>Best for</th></tr></thead>
          <tbody>
            <tr><td>MidWest iCrate</td><td>Folding wire + divider</td><td>18–48 in</td><td>$30–$85</td><td>Puppies and most homes</td></tr>
            <tr><td>MidWest Ultima Pro</td><td>Heavy-gauge wire</td><td>22–54 in</td><td>$70–$140</td><td>Strong or large dogs</td></tr>
            <tr><td>Amazon Basics Folding Metal</td><td>Budget wire</td><td>Small–XL</td><td>$35–$90</td><td>Tight budget</td></tr>
            <tr><td>Petmate Sky Kennel</td><td>Solid plastic</td><td>21–48 in</td><td>$90–$260</td><td>Air travel, anxious dogs</td></tr>
            <tr><td>Gunner G1</td><td>Crash-tested plastic</td><td>S–XL</td><td>$400–$800</td><td>Regular car travel</td></tr>
          </tbody>
        </table>
        <h3>1. MidWest iCrate — best for a puppy (and most homes)</h3>
        <p>A folding wire crate with a divider panel and a removable floor tray. Shrink the space now, expand it as the puppy grows — no second purchase. The single most-bought crate in the US for a reason.</p>
        <ul>
          <li><strong>Pros:</strong> divider included in most sizes, fold-flat storage, wide size range, the usual budget starting point.</li>
          <li><strong>Watch for:</strong> confirm your size actually ships with the divider; bar spacing is wide for toy breeds — measure before trusting it with a small puppy.</li>
        </ul>
        <p><a href="https://www.amazon.com/s?k=midwest+icrate+folding+dog+crate&tag=__AMZ_TAG__" rel="nofollow sponsored noopener" target="_blank">Check current iCrate prices on Amazon &rarr;</a></p>
        <h3>2. MidWest Ultima Pro — best for strong or large dogs</h3>
        <p>The iCrate's heavier-gauge sibling: thicker bars, a stronger door panel, and a tougher tray. The step-up once a dog has bent a standard crate or is a known puller on the door panel.</p>
        <ul>
          <li><strong>Pros:</strong> noticeably thicker wire than the standard iCrate, tighter lockable latches, sizes up to extra-large breeds.</li>
          <li><strong>Watch for:</strong> heavier to move and fold; still wire, so it is not a solution for separation anxiety.</li>
        </ul>
        <p><a href="https://www.amazon.com/s?k=midwest+ultima+pro+dog+crate&tag=__AMZ_TAG__" rel="nofollow sponsored noopener" target="_blank">Check current Ultima Pro prices on Amazon &rarr;</a></p>
        <h3>3. Amazon Basics Folding Metal — best on a tight budget</h3>
        <p>The generic folding wire crate that undercuts the name brands. Does the same job; the differences show up in the details, so inspect rather than assume.</p>
        <ul>
          <li><strong>Pros:</strong> lowest price per size, folds flat, widely stocked so replacements are easy.</li>
          <li><strong>Watch for:</strong> check bar spacing and the latch on arrival — cheap single-point latches are the most common escape point (see the failure table below).</li>
        </ul>
        <p><a href="https://www.amazon.com/s?k=amazonbasics+folding+metal+dog+crate&tag=__AMZ_TAG__" rel="nofollow sponsored noopener" target="_blank">Check current Amazon Basics crate prices &rarr;</a></p>
        <h3>4. Petmate Sky Kennel — best for air travel and anxious dogs</h3>
        <p>A solid plastic crate that meets most airline container rules and feels den-like to a dog that startles at movement. The hardware accepts tie-downs for flights and car use.</p>
        <ul>
          <li><strong>Pros:</strong> long-standing airline-container standard, ventilation on all four sides, takes tie-down hardware.</li>
          <li><strong>Watch for:</strong> verify your airline's current container rules and your dog's standing height in the size you pick; plastic in direct sun or a warm car is a real heat risk.</li>
        </ul>
        <p><a href="https://www.amazon.com/s?k=petmate+sky+kennel&tag=__AMZ_TAG__" rel="nofollow sponsored noopener" target="_blank">Check current Sky Kennel prices on Amazon &rarr;</a></p>
        <h3>5. Gunner G1 — best when you actually drive a lot</h3>
        <p>A double-wall rotationally molded plastic crate with published crash-test claims and anchor hardware. The premium option for people who regularly travel on roads at speed with the dog secured.</p>
        <ul>
          <li><strong>Pros:</strong> double-wall construction, dedicated anchor points, the brand most often named in crash-test discussions.</li>
          <li><strong>Watch for:</strong> the price is several standard crates; always verify which published standard the crash test cites before paying a premium for the word "tested".</li>
        </ul>
        <p><a href="https://gunner.com/" rel="nofollow noopener" target="_blank">Check the Gunner G1 on gunner.com &rarr;</a></p>

        <h2>How these picks were made — and what they are not</h2>
        <p>No crate was bought, destroyed, or crash-tested for this page. There is no laboratory here and nobody on the team is a veterinary behaviourist.</p>
        <p>What these picks are based on: published internal dimensions against the sizing rule below, the failure modes that show up repeatedly in owner reports and veterinary behaviour literature (latch failure, bar spacing, floor tray collapse, plastic becoming brittle in cold), and the ergonomics of actually cleaning a crate twice a week for a year.</p>
        <p>That is a real basis for a recommendation, but it is not the same as a physical test, and we would rather say so than imply otherwise.</p>

        <h2>The sizing rule that decides everything</h2>
        <p>Most crate problems start with the wrong size, and most wrong sizes are too big rather than too small.</p>
        <table>
          <thead><tr><th>Measurement</th><th>How to take it</th><th>What the crate needs</th></tr></thead>
          <tbody>
            <tr><td>Length</td><td>Nose to base of tail, standing</td><td>Add 5–10 cm so the dog can turn around</td></tr>
            <tr><td>Height</td><td>Floor to top of head, standing normally, ears up</td><td>Add 5–10 cm so the head clears when standing</td></tr>
            <tr><td>Width</td><td>Widest point across the shoulders</td><td>Enough to lie down fully stretched on one side</td></tr>
          </tbody>
        </table>
        <p>Now the part that matters for puppies: buy the adult size and use a divider panel. A puppy in a crate sized for its current body will need a second crate within months. A puppy in an adult crate without a divider will toilet in one corner and sleep in the other, which defeats the entire point of crate training.</p>
        <div class="callout good">A divider is not an accessory — it is the feature that makes an adult crate usable for a puppy. If a crate does not offer one, it is the wrong crate for a puppy.</div>
        <h3>Weight to crate size — a starting point, not an answer</h3>
        <p>Manufacturer charts roughly agree on these bands, so they are useful for shortlisting. They are not a substitute for the tape measure above — a deep-chested breed can need the next size up at the same weight.</p>
        <table>
          <thead><tr><th>Typical adult weight</th><th>Common crate size</th><th>Rough internal length</th></tr></thead>
          <tbody>
            <tr><td>Up to 5 kg (11 lb)</td><td>Small — 18 in</td><td>≈ 45–48 cm</td></tr>
            <tr><td>5–11 kg (11–25 lb)</td><td>Medium — 24 in</td><td>≈ 61 cm</td></tr>
            <tr><td>11–18 kg (25–40 lb)</td><td>Intermediate — 30 in</td><td>≈ 76 cm</td></tr>
            <tr><td>18–32 kg (40–70 lb)</td><td>Large — 36 in</td><td>≈ 91 cm</td></tr>
            <tr><td>32–41 kg (70–90 lb)</td><td>Extra large — 42 in</td><td>≈ 107 cm</td></tr>
            <tr><td>Over 41 kg (90 lb)</td><td>XXL — 48 in</td><td>≈ 122 cm</td></tr>
          </tbody>
        </table>
        <p>Treat any weight chart as the start of the decision, not the end of it: two dogs of the same weight can differ by 10 cm at the shoulder, and the standing-height rule outranks the chart every time.</p>

        <h2>Which crate fits which dog</h2>
        <p><strong>Puppy or first crate:</strong> the iCrate, because the divider is the feature that makes adult sizing work — buy the adult size, shrink it now, expand later. <strong>Strong dog or known escape artist:</strong> the Ultima Pro's heavier gauge, plus the latch checklist below; if the dog has already broken out of a standard crate, no crate is the answer — the real fix is a behaviour plan. <strong>Anxious dog:</strong> a solid plastic crate such as the Sky Kennel, which feels more den-like and blocks visual triggers. <strong>Regular car travel:</strong> a crash-tested crate like the Gunner G1, anchored properly — and "crash tested" must mean a published standard, not a phrase on the box. <strong>Tight budget:</strong> the Amazon Basics crate does the same job as the iCrate; check bar spacing and latch quality before paying less.</p>

        <h2>The failure modes worth checking before you buy</h2>
        <table>
          <thead><tr><th>Part</th><th>What goes wrong</th><th>What to look for</th></tr></thead>
          <tbody>
            <tr><td>Door latch</td><td>The single most common escape point; a sliding bolt that a paw can nudge</td><td>Two-point latching, or a bolt with a secondary lock</td></tr>
            <tr><td>Bar spacing</td><td>A puppy's head or jaw can lodge between bars</td><td>Under 4 cm for small breeds and puppies</td></tr>
            <tr><td>Floor tray</td><td>Thin plastic cracks, then the dog stands on wire</td><td>A rigid tray that slides out without lifting the crate</td></tr>
            <tr><td>Wire gauge</td><td>Thin bars bend outward under a determined dog</td><td>Thicker gauge on the door panel specifically — that is where the load is</td></tr>
            <tr><td>Coating</td><td>Cheap powder coat chips, then rusts</td><td>Even coating at the weld points, which is where it usually fails first</td></tr>
            <tr><td>Collapsibility</td><td>Folding mechanisms that do not lock positively</td><td>A crate that clicks into place rather than one that relies on friction</td></tr>
          </tbody>
        </table>

        <h2>What we skip, and why</h2>
        <p><strong>Furniture crates.</strong> Attractive, expensive, usually poor ventilation, and the enclosed design makes cleaning harder. A dog that is warm and bored will chew the wooden frame. Pretty is the last thing to optimise.</p>
        <p><strong>Very cheap crates with single-point latches.</strong> The cheapest crate that fails its latch costs more than a good one once the dog is loose in the house at night.</p>
        <p><strong>"Indestructible" crates marketed for escape artists.</strong> Some are genuinely stronger, but no crate substitutes for addressing the separation anxiety that drives the escaping. A dog that has broken out of a standard crate needs a behaviour plan, not a thicker crate.</p>

        <h2>Crate training is a separate skill from buying the crate</h2>
        <p>A good crate used wrongly produces a dog that fears it. Three rules that matter more than the product:</p>
        <p><strong>The crate is never punishment.</strong> A dog sent to the crate after misbehaving learns that the crate predicts bad things, and the one place you need it to be safe becomes the place it avoids.</p>
        <p><strong>Feed in it, with the door open.</strong> For the first week, meals go in the crate and the door stays open. Duration comes later. A frozen stuffed toy is the usual way to make the crate worth entering, and a smear of peanut butter is the usual filling &mdash; read the label first, because xylitol in a &ldquo;no added sugar&rdquo; jar is the one additive that turns a training aid into an emergency. Our <a href="/dog-nutrition/can-dogs-eat-peanut-butter/">guide to peanut butter</a> lists the brands and the dose thresholds.</p>
        <p><strong>Do not use it for long confinement.</strong> A crate is a management tool for short periods and overnight, not a substitute for exercise and company. A dog crated for a full working day is a welfare problem regardless of how good the crate is.</p>

        <h2>Bottom line</h2>
        <p>Buy once: a size-adjustable wire crate with a divider and a rigid tray for the house, and a crash-tested travel crate only if you drive with your dog regularly. Spend the effort on sizing and on the first week of training — those two things decide whether the crate works, far more than the brand does.</p>
        <p>Buying is only half of it — the first week is what decides whether the crate becomes a retreat or a battle. Our <a href="/dog-training/how-to-crate-train-a-puppy/">crate training guide</a> covers the first night step by step, including the mistakes that teach a puppy to hate the box.</p>
        """,
        "faq": [
            ("What size crate does my dog need?", "Big enough to stand, turn, and lie down. Measure nose to tail base and floor to head, then add 5–10 cm to each. For a puppy, buy the adult size and use a divider to keep the space snug now."),
            ("Wire or plastic crate?", "Wire for home — airflow, visibility, divider options, easier cleaning. Plastic for anxious dogs and car travel, where the enclosed feel is an advantage and crash testing matters."),
            ("Do I need a crate for my dog?", "Not required, but it speeds house training and gives a dog a safe space. Many dogs come to choose it voluntarily when it is introduced properly."),
            ("Is it cruel to crate a dog?", "Not for short periods and overnight, when the dog is trained to it and the crate is the right size. Long daily confinement without exercise or company is a welfare problem."),
            ("Should I put a bed in the crate?", "Yes, once the dog is not chewing it. A flat bed or vet-bed lining is safer than a thick cushion for a puppy that shreds things."),
            ("How do I stop my dog escaping the crate?", "Check the latch first — most escapes are latch failures, not strength. Then look at whether separation anxiety is the real cause, because no crate fixes that."),
            ("Can a crate be too big?", "For a puppy, yes. Too much space lets the puppy toilet in one corner and sleep in another, which undoes house training. Use a divider."),
            ("Do you earn a commission from these picks?", "If you buy through a link on this page we may earn a commission at no extra cost to you. The picks are ranked by published dimensions, price and known failure modes — never by commission rate."),
        ],
        "related": ["how-to-crate-train-a-puppy", "best-dog-harness-for-pulling", "how-to-leash-train-a-dog"],
        "sources": [
            ("ASPCA — Common Dog Behavior Issues",
             "https://www.aspca.org/pet-care/dog-care/common-dog-behavior-issues"),
            ("American Veterinary Society of Animal Behavior — Position Statements",
             "https://avsab.org/resources/position-statements/"),
            ("Merck Veterinary Manual — Behavior of Dogs",
             "https://www.merckvetmanual.com/dog-owners/behavior-of-dogs"),
        ],
        "disclaimer": "If you buy through a link on this page we may earn a commission at no extra cost to you. Picks are based on published specifications, price bands and common failure modes — not laboratory testing or commission rates.",
    },

    {
        "slug": "best-dog-harness-for-pulling",
        "pillar": "best",
        "title": "Best Front Clip Dog Harness for Pulling — Types, Sizing & Fit",
        "url": "/best/dog-harness-for-pulling/",
        "description": "Only a front-clip harness reduces pulling. What the six harness types actually do, how to size one by chest girth, and the fit checks that keep a strong dog in it.",
        "lede": "A front-clip harness turns a pulling dog back toward you, which gently discourages leaning in. We favor padded, adjustable, easy-on designs over trendy ones.",
        "eyebrow": "REVIEWS",
        "body": """
        <h2>How these picks were made</h2>
        <p>No harness here was pull-tested to failure, and nobody measured gait changes with a force plate. What these picks rest on: strap geometry and how a front clip actually redirects load, the fit problems that consistently show up on dogs wearing harnesses badly (armpit rub, shoulder restriction, slipping out backwards), and the hardware details that fail first — buckles, D-rings and the stitching at the chest plate.</p>
        <p>We have no affiliate links on this page and earn nothing from it. That is worth stating plainly, because most "best harness" pages are ranked by commission rate.</p>

        <h2>Six kinds of harness, and the one problem each solves</h2>
        <p>Almost every harness sold is one of six designs. The design decides what the harness can do; the brand decides how well it does it. If your dog pulls, only the second row matters, and the rest of this page is about getting that row right.</p>
        <table>
          <thead><tr><th>Type</th><th>Lead attaches</th><th>What it is for</th><th>Where it fails</th></tr></thead>
          <tbody>
            <tr><td>Back-clip</td><td>On the shoulders</td><td>Everyday walking for a dog that already walks on a loose lead; long lines and hiking</td><td>Nothing about pulling. It gives a strong dog a comfortable anchor to lean into</td></tr>
            <tr><td>Front-clip (chest-clip)</td><td>On the chest</td><td>Teaching a dog not to pull. Tension turns the front end sideways</td><td>Needs a Y-shaped front panel. A straight strap across the shoulder restricts the gait</td></tr>
            <tr><td>Dual-clip</td><td>Front and back</td><td>Training now, a normal walk later — the same harness both ways</td><td>Costs more, and the second ring is often the weak point on cheap versions</td></tr>
            <tr><td>Step-in</td><td>On the back</td><td>Small dogs, seniors, and anything that dislikes having a harness pulled over its head</td><td>Less adjustable, so it fits fewer shapes; easy to back out of if loose</td></tr>
            <tr><td>Roman / H-style</td><td>On the back</td><td>Greyhounds, whippets, salukis — deep-chested dogs that back out of everything else</td><td>More straps to adjust, and it does nothing for pulling</td></tr>
            <tr><td>Head halter</td><td>Under the chin</td><td>Dogs strong enough to drag an adult, where a harness is not enough</td><td>Not a harness: needs its own conditioning, and most dogs resent it at first</td></tr>
          </tbody>
        </table>
        <div class="callout warn"><b>Watch for the seventh design.</b> Some harnesses sold as &ldquo;no-pull&rdquo; work by tightening across the chest when the dog pulls. That is a choke collar distributed over a wider area — it stops the pull by making pulling uncomfortable, which is the mechanism the rest of this page argues against.</div>

        <h2>Why front-clip wins — mechanically, not as a slogan</h2>
        <p>A back-clip harness puts the attachment point above the shoulders. When the dog leans forward, the lead pulls up and back against the shoulders, and the dog's strongest muscles — the hindquarters driving forward — win. That is why a back-clip harness on a determined puller does nothing except make the pulling more comfortable for the dog.</p>
        <p>A front clip puts the attachment point on the chest. Tension there turns the dog's front end sideways rather than stopping it. The dog's own forward momentum becomes the thing that redirects it, which is why the correction requires no force from the handler.</p>
        <p>The often-quoted downside — that front-clip harnesses alter gait — comes from studies on dogs wearing weighted or restrictive harnesses, and the results vary by design. A well-fitted, Y-shaped front-clip harness that leaves the shoulder free is a different product from a strap that crosses the shoulder joint. Fit matters more than the category.</p>

        <h2>What to look for</h2>
        <table>
          <thead><tr><th>Feature</th><th>Why it matters</th><th>What to avoid</th></tr></thead>
          <tbody>
            <tr><td>Front (chest) attachment</td><td>The whole mechanism of pull reduction</td><td>Chest strap that sits low on the sternum and cuts across the windpipe when tight</td></tr>
            <tr><td>Y-shaped front panel</td><td>Leaves the shoulder joint free to extend</td><td>A horizontal strap straight across the point of the shoulder</td></tr>
            <tr><td>Padded straps</td><td>Prevents armpit rub on long walks</td><td>Bare webbing on a short-coated dog</td></tr>
            <tr><td>Four-point adjustability</td><td>Neck and girth adjusted independently for a secure fit</td><td>Two-point adjust — rarely fits a dog that is not the sample shape</td></tr>
            <tr><td>Metal D-rings, stitched through webbing</td><td>The load path; this is where cheap harnesses fail</td><td>Plastic D-rings, or a ring attached only to a single line of stitching</td></tr>
            <tr><td>Back clip as an option</td><td>Useful for a long line or for a dog that already walks well</td><td>Front clip only, if you also want to use a long line</td></tr>
          </tbody>
        </table>
        <div class="callout good">Fit matters more than brand. Two fingers should slide under every strap, and no strap should cross the shoulder joint or press into the armpit. A loose harness lets a strong dog back straight out of it.</div>

        <h2>The parts that fail first</h2>
        <p>Harness failures are not random. They happen at four points, in roughly this order, and each one is visible before you buy if you know where to look. A harness that fails at speed with a pulling dog is not an inconvenience — it is a dog loose near a road.</p>
        <table>
          <thead><tr><th>Part</th><th>What goes wrong</th><th>What to look for</th></tr></thead>
          <tbody>
            <tr><td>Front D-ring</td><td>Pulls out of the webbing, or bends open under load; the single highest-load point on the harness</td><td>A welded metal ring attached through a box-X stitch, not a single line of stitching or a plastic ring</td></tr>
            <tr><td>Side-release buckles</td><td>Pop open when the dog hits the end of the lead, or when the chest strap is under tension</td><td>Buckles sized to the webbing, with a metal or heavy-duty acetal body; check them at the girth, which takes the most load</td></tr>
            <tr><td>Chest-plate stitching</td><td>The seam that joins the front panel to the girth strap lets go first, usually after months of washing</td><td>Bar-tacked or box-X at every junction, and webbing that continues past the seam rather than ending at it</td></tr>
            <tr><td>Padding and edges</td><td>Padded panels that are only padded in the middle; bare webbing edges rub the armpit raw</td><td>Padding that wraps the edge as well as the face, and a rolled or bound edge on any strap that touches skin</td></tr>
            <tr><td>Adjustment sliders</td><td>Slip under tension, so the harness loosens itself walk by walk until the dog can back out</td><td>Sliders with a locking bar or a double pass of webbing; test by pulling hard on each strap before the first walk</td></tr>
          </tbody>
        </table>
        <p>None of this is visible in a product photo, which is why the fit checks below matter more than the review section on any retail page. The one hardware detail worth paying for is the front ring: it is the part that carries the entire load of a dog that lunges, and it is the part cheapest harnesses save money on.</p>

        <h2>Price bands: what the money actually buys</h2>
        <p>Harnesses sell from about $15 to over $120, and the curve is not linear. Below a certain price you are buying webbing and hope; above a certain price you are buying colourways and a brand. Typical retail bands, roughly, and what changes as you move up:</p>
        <table>
          <thead><tr><th>Band</th><th>What you typically get</th><th>What is usually missing</th><th>Who it suits</th></tr></thead>
          <tbody>
            <tr><td>Under $25</td><td>Front and back rings on paper, thin webbing, plastic hardware</td><td>Load-rated front ring, real padding at the armpit, stable sliders</td><td>A calm small dog that already walks on a loose lead — not a puller</td></tr>
            <tr><td>$25–50</td><td>The working range: metal front ring, four-point adjustment, padded chest plate</td><td>Sometimes the fifth adjustment point, and often a narrow chest plate on broad dogs</td><td>Most dogs, including most pullers, if the fit is right</td></tr>
            <tr><td>$50–90</td><td>Better webbing, five-point adjustment, a handle, reflective trim, replacement parts</td><td>Nothing functional for most owners — this is where you pay for durability and finish</td><td>Daily walkers, strong dogs, dogs that destroy cheap gear</td></tr>
            <tr><td>Over $90</td><td>Modular or custom-fit systems, premium hardware, sometimes a gait-friendly design</td><td>Proportionally little; the returns flatten here</td><td>Hard-to-fit shapes, working dogs, and owners who want one harness for a decade</td></tr>
          </tbody>
        </table>
        <div class="callout"><b>The honest spending rule.</b> Spend in the $25–50 band first. If the harness fits and the front ring holds, more money buys longevity, not better pull control. If it does not fit, no amount of money fixes it — a $120 harness on the wrong chest girth is a worse tool than a $30 one that fits.</div>

        <h2>Models that keep coming up — what they are, and what to verify</h2>
        <p>Named examples only, since this page takes no affiliate money and endorses nobody: these are widely stocked designs whose construction illustrates each category. Verify current specifications with the maker before buying — models get revised, and the same name is sometimes sold in two builds.</p>
        <table>
          <thead><tr><th>Model</th><th>Category</th><th>Why it comes up</th><th>Verify first</th></tr></thead>
          <tbody>
            <tr><td>Ruffwear Front Range</td><td>Front and back clip, padded</td><td>Y-shaped front panel with a metal front ring, four points of adjustment, padded chest and belly straps — the usual reference point for a padded everyday no-pull harness</td><td>Your size against the maker's girth chart, not the weight chart; the front ring's attachment style on the current build</td></tr>
            <tr><td>Blue-9 Balance Harness</td><td>Front and back clip, five-point adjustment</td><td>Five adjustment points rather than four, which is what makes it fit deep-chested or narrow dogs that standard sizes miss</td><td>Whether the size you need is in stock in the colour you want; the front ring position on your dog's chest</td></tr>
            <tr><td>Perfect Fit</td><td>Modular, three-piece</td><td>Sold as separate nose, girth and chest pieces, so a deep-chested dog gets a combination no single-size harness offers</td><td>That you are ordering all three pieces; the return policy, since modular sizing is easy to get wrong the first time</td></tr>
            <tr><td>Julius-K9 IDC Power<wbr>harness</td><td>Back clip only</td><td>Very widely used, heavy-duty build, a handle over the shoulders — a good everyday harness for a dog that no longer pulls</td><td>That it has no front attachment: this is not a training harness for a puller</td></tr>
            <tr><td>PetSafe Easy Walk</td><td>Front clip with a martingale loop</td><td>The classic front-clip design; the loop gives a little chest pressure as the dog pulls, which is why trainers have used it for decades</td><td>Whether you want that tightening action at all — see the note below</td></tr>
            <tr><td>2 Hounds Freedom No-Pull</td><td>Front clip with a martingale loop, plus back clip</td><td>Same logic as the Easy Walk with a second attachment point; the double-ended lead it is often sold with is genuinely useful for training</td><td>The loop's action on your dog, and the velcro strap some versions use</td></tr>
            <tr><td>Halti Harness</td><td>Front clip, Y-front</td><td>From the makers of the Halti head collar; a lighter front-clip option, often the first one that fits a small dog properly</td><td>Which Halti harness you are looking at — the range includes designs with and without a front ring</td></tr>
          </tbody>
        </table>
        <p>One line runs through that table and it is worth stating plainly. The <strong>martingale-loop designs</strong> — Easy Walk, Freedom — tighten slightly across the chest as the dog pulls. They work, and they are not in the same category as a prong collar, but they do use a small amount of pressure as feedback. If you want pull reduction with no tightening at all, choose a fixed Y-front like the Front Range or the Balance; if you want the extra signal, the loop designs give it. Neither is cruelty; the choice is a preference about how much pressure you are willing to put on a dog's chest.</p>

        <h2>Sizing: measure the chest, not the dog</h2>
        <p>Harness sizes are not standardised. A medium from one maker overlaps a small from another, and the letter on the packet tells you nothing you can check. The only number that transfers between brands is the chest girth in centimetres, so measure it yourself and compare that to the maker's own chart.</p>
        <table>
          <thead><tr><th>Measurement</th><th>How to take it</th><th>Why it is the one that matters</th></tr></thead>
          <tbody>
            <tr><td>Chest girth</td><td>Standing dog, tape around the widest part of the ribcage, just behind the front legs. Snug against the coat, not tight</td><td>This is the size the harness is built around. Everything else adjusts to it</td></tr>
            <tr><td>Neck</td><td>Where a collar would sit, then add two fingers of room</td><td>Decides whether the harness goes over the head or steps in. Too tight here is what makes dogs refuse to be harnessed</td></tr>
            <tr><td>Back length</td><td>Base of the neck to base of the tail</td><td>Only needed for step-in harnesses and for coats worn under one</td></tr>
          </tbody>
        </table>
        <p>Weight is the input most sizing charts lead with, and it is the one that misleads. A 20 kg whippet and a 20 kg bulldog do not take the same harness — the whippet's chest is deep and narrow, the bulldog's is broad and shallow, and the difference in girth runs to double figures in centimetres. Two dogs of the same breed at the same weight can differ by a whole size depending on condition and coat.</p>
        <div class="callout"><b>Three rules that save a return.</b> Measure a standing dog after a walk, not a sitting one — the tape reads smaller when the dog is folded up. Buy with 4&ndash;6 cm of adjustment left at the girth, because a winter coat adds girth without adding weight. And remeasure a puppy monthly: a harness bought at four months is a different size by seven.</div>

        <h2>The fitting check — five points</h2>
        <p>Put the harness on, then check each of these before the first walk:</p>
        <p><strong>1. Two-finger rule at every strap.</strong> Snug, not loose. A harness you can pull over the head without unbuckling is too big.</p>
        <p><strong>2. Shoulder clearance.</strong> Slide a finger under the front panel where it crosses the shoulder. It should move freely. If the strap sits on the point of the shoulder, the dog cannot extend the leg properly.</p>
        <p><strong>3. Armpit check.</strong> Walk the dog for two minutes, then look at the skin behind the front legs. Redness now means a rub that becomes a sore within a week.</p>
        <p><strong>4. Escape test.</strong> With the dog on a lead in a safe enclosed space, apply gentle backward pressure. A dog that can reverse out of the harness will do it at the worst possible moment, usually near traffic.</p>
        <p><strong>5. Lead attachment.</strong> Clip to the front ring for training, and check the ring is not pulling the chest strap sideways into the armpit when tension is applied.</p>

        <h2>Our picks by need</h2>
        <p><strong>For a strong puller:</strong> a Y-front harness with a front clip and a back clip, padded at the chest plate. Use the front clip while training and switch to the back clip once the dog walks on a loose lead.</p>
        <p><strong>For a small dog or a puppy:</strong> the lightest front-clip harness available with four-point adjustment. Weight matters proportionally — a 300 g harness on a 4 kg dog is like a 5 kg backpack on an adult.</p>
        <p><strong>For a dog that slips harnesses:</strong> look for a harness with a third belly strap or a design that narrows behind the ribcage. These are harder to back out of, and they are the ones to choose for an escape artist.</p>
        <p><strong>For a short-coated or sensitive-skin dog:</strong> padded, smooth-edged webbing. Hairless and thin-coated breeds rub raw quickly on bare nylon.</p>

        <h2>What we avoid</h2>
        <p><strong>Choke chains, prong collars and shock collars.</strong> This is not a style preference. Studies find higher rates of stress signals and increased aggression in dogs trained with aversive methods, and the suppression they produce often resurfaces later as reactivity toward the thing that predicted the correction. On a pulling dog, a prong collar teaches that other dogs predict neck pain.</p>
        <p><strong>No-pull harnesses that cinch the ribcage shut.</strong> A light martingale loop (the Easy Walk style) is a pressure cue; a design whose whole mechanism is closing a strap around the ribcage is a choke collar with wider distribution. The test is visual: if a strap visibly shortens on the dog's chest as it pulls, leave it on the shelf. A fixed Y-front does the same job without asking the dog to work against pressure.</p>
        <p><strong>Retractable leads for training.</strong> Constant tension teaches pulling, and the thin cord has caused severe injuries — including amputations — when it wraps around a limb or a person.</p>

        <h2>The gear is half the job</h2>
        <p>A front-clip harness makes pulling physically harder. It does not teach the dog what to do instead. The training that goes with it:</p>
        <p><strong>Stop the moment the lead goes taut.</strong> Not after ten metres — the instant tension appears. Wait for the dog to look back, then reward at your leg.</p>
        <p><strong>Reward the position, not the return.</strong> Treat low, at leg height, while you are moving. Treating in front of your body teaches the dog to walk ahead and look back.</p>
        <p><strong>Practise in three-minute sessions indoors.</strong> Real walks are the exam; the lesson happens in the kitchen. Full method: <a href="/dog-training/how-to-leash-train-a-dog/">how to leash train a dog</a>.</p>

        <h2>Bottom line</h2>
        <p>Pair a well-fitted, Y-front, padded front-clip harness with the stop-and-turn method. The gear buys you physical control while the training takes effect — usually four to six weeks of short daily sessions. Expect the harness to be a training aid you phase out of, not a permanent solution to a dog that has never been taught to walk on a loose lead.</p>
        <p>Two companion pages make the rest of the job smaller. The <a href="/dog-training/how-to-leash-train-a-dog/">leash training method</a> is what actually stops the pulling, and if the harness is one of several purchases you are making at once, the <a href="/best/dog-crate/">crate guide</a> uses the same construction-first approach to buying gear — what fails, what it costs, what to verify — rather than a brand ranking.</p>
        """,
        "faq": [
            ("What type of harness stops pulling?", "A front-clip (chest-clip) harness. It turns the dog sideways when they pull, so forward momentum redirects instead of being rewarded. A back-clip harness lets a strong dog pull like a sled dog."),
            ("Are no-pull harnesses bad for dogs?", "Good padded Y-front front-clip harnesses are safe. Avoid designs that tighten and constrict the chest, which are aversive tools with the same problems as a choke collar."),
            ("Should I use a collar or harness?", "For a puller, a front-clip harness protects the neck. Keep ID tags on a flat collar underneath — a harness is easy to slip if the dog gets loose."),
            ("Do front-clip harnesses change a dog's gait?", "Studies on restrictive and weighted harnesses show gait changes; well-fitted Y-front designs that leave the shoulder free are a different product. Fit matters more than the category."),
            ("How tight should a dog harness be?", "Two fingers should slide under every strap, and the front panel should not sit on the point of the shoulder. If you can pull it over the head without unbuckling, it is too big."),
            ("Why does my dog keep slipping out of the harness?", "Usually too loose, or a design without a third belly strap. Check the escape test in a safe enclosed space — dogs that can reverse out will do it near traffic."),
            ("How do I measure my dog for a harness?", "Measure the chest girth: a tape around the widest part of the ribcage, just behind the front legs, on a standing dog. Compare that number in centimetres to the maker's chart rather than buying by weight or by the letter on the packet, because S/M/L are not standardised between brands."),
            ("What is the difference between a front-clip and a back-clip harness?", "A back-clip attaches the lead above the shoulders, which suits a dog that already walks well and does nothing about pulling. A front-clip attaches on the chest, so tension turns the dog sideways instead of letting it lean into the lead."),
            ("Can I leave a harness on all day?", "It is better not to. Long-term wear causes rubbing at the armpits and pressure points. Put it on for walks and take it off indoors."),
            ("How much should I spend on a no-pull harness?", "Plan for $25–50. That band buys the two things that matter: a metal front ring stitched through webbing, and four points of adjustment. Under $25 the front ring is usually plastic or single-stitched, which is the part that fails when a dog lunges. Above $50 you are mostly paying for durability and finish, not better pull control."),
            ("Do front-clip harnesses hurt a dog's shoulders?", "Not a well-fitted Y-front one. The gait concerns in the literature come from restrictive or weighted harnesses, and from front panels that cross the point of the shoulder. A Y-shaped panel that leaves the shoulder free is a different product — check by sliding a finger under the front strap where it passes the shoulder; if it sits on the joint, the harness is the wrong shape for that dog."),
            ("Do you earn a commission from these picks?", "No. There are no affiliate links on this page and we earn nothing from it. The picks are based on strap geometry, fit problems and hardware failure points."),
        ],
        "related": ["how-to-leash-train-a-dog", "best-dog-crate", "how-to-trim-dog-nails"],
        "sources": [
            ("American Veterinary Society of Animal Behavior — Position Statements",
             "https://avsab.org/resources/position-statements/"),
            ("ASPCA — Common Dog Behavior Issues",
             "https://www.aspca.org/pet-care/dog-care/common-dog-behavior-issues"),
            ("Merck Veterinary Manual — Behavior of Dogs",
             "https://www.merckvetmanual.com/dog-owners/behavior-of-dogs"),
        ],
        "disclaimer": "We have no affiliate links on this page and earn nothing from these picks. Recommendations are based on strap design, fit and known hardware failure points, not laboratory testing.",
    },

    # ---------------- Dog nutrition: "can dogs eat X" cluster ----------------
    {
        "slug": "can-dogs-eat-apples",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Apples? Yes — Skip the Core and Seeds",
        "url": "/dog-nutrition/can-dogs-eat-apples/",
        "description": "Apples are a safe, crunchy, low-calorie dog treat. Why the core and seeds should be removed, how many slices a dog can have, and what apple products to avoid.",
        "lede": "Apples are a safe, crunchy, low-calorie treat for dogs — as long as you remove the core and seeds and keep the portion small.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Can dogs eat apples? Yes, with two cuts</h2>
        <p>Apple flesh is safe, cheap, and genuinely useful as a treat: about 50 calories per 100 g, high water content, a decent amount of fiber and vitamin C, and a crunch that takes a dog longer to eat than a biscuit. For a dog on a weight-loss plan, apple is one of the best swaps available.</p>
        <p>Two things come off before the apple goes in the bowl: the <strong>core</strong> and the <strong>seeds</strong>. The reasons are real, even though the risk is smaller than the internet suggests.</p>

        <h2>Why the seeds matter — and how much</h2>
        <p>Apple seeds contain amygdalin, a cyanogenic glycoside. When the seed is crushed or chewed, an enzyme releases cyanide. That is the mechanism, and it is genuine. What is usually missing from the warning is the arithmetic.</p>
        <p>A single apple seed contains only a few milligrams of amygdalin, and the seed coat is tough enough that intact seeds pass through a dog largely unchanged. A dog would have to thoroughly chew a substantial number of seeds — estimates in the veterinary literature put the dangerous range far above what one apple contains — before cyanide exposure approached a clinical dose. In practice, apple seed poisoning in dogs is rare, and the cases that exist involve large quantities of seeds, not one apple core.</p>
        <div class="callout">Rare is not the same as safe to ignore. Remove the core out of habit, not out of fear. A dog that eats an accidental core once is almost certainly fine; a dog that eats cores daily for months is a different calculation.</div>
        <p>Signs of cyanide exposure, if you ever suspect a real dose: dilated pupils, difficulty breathing, bright red gums, collapse. That is an emergency call, not a wait-and-see.</p>

        <h2>How much apple can a dog have?</h2>
        <table>
          <thead><tr><th>Dog size</th><th>Weight</th><th>Serving</th><th>Calories</th></tr></thead>
          <tbody>
            <tr><td>Toy</td><td>under 5 kg</td><td>2–3 thin slices</td><td>~10</td></tr>
            <tr><td>Small</td><td>5–10 kg</td><td>3–4 slices (about a quarter apple)</td><td>~18</td></tr>
            <tr><td>Medium</td><td>10–25 kg</td><td>Half a small apple</td><td>~30</td></tr>
            <tr><td>Large</td><td>25–40 kg</td><td>1 small apple</td><td>~50</td></tr>
            <tr><td>Giant</td><td>over 40 kg</td><td>1–2 small apples</td><td>~70</td></tr>
          </tbody>
        </table>
        <p>Apple counts toward the 10% treat rule. It is low-calorie but it is not calorie-free, and a large dog that eats two apples a day is eating a fifth of its daily energy in fruit.</p>

        <h2>How to prepare it</h2>
        <ul>
          <li><strong>Wash it.</strong> Apples are on the Environmental Working Group's dirty dozen list for pesticide residue. A proper rinse matters more than people assume.</li>
          <li><strong>Core it, seed it, stem it.</strong> The stem is a choking item more than a toxic one.</li>
          <li><strong>Cut into wedges or slices.</strong> Not chunks. A wedge is too big to swallow whole and too small to lodge — that is the shape you want.</li>
          <li><strong>Leave the skin on.</strong> Most of the fiber and a good share of the polyphenols are in the skin. Unless your dog has a sensitive stomach, there is no reason to peel it.</li>
        </ul>

        <h2>Do the seeds in one apple actually threaten a dog?</h2>
        <p>No, for almost every dog, and it is worth saying plainly because the opposite claim is repeated everywhere. A dog would have to chew a very large number of seeds to reach a clinical cyanide dose, and the seeds have to be crushed to release anything.</p>
        <p>The rule to keep is about habit rather than one-off events. Core the apple because it takes two seconds, not because a single core is a crisis. If your dog has eaten a whole apple including the core, watch it and call the vet if anything looks wrong — but do not induce vomiting over it.</p>

        <h2>Apples and blood sugar</h2>
        <p>An apple has a moderate glycemic index but a low glycemic load in the serving sizes above, because most of its bulk is water and fiber. For a diabetic dog, apple slices are generally acceptable as a treat if they are counted within the carbohydrate allowance the vet has set.</p>
        <p>What changes the calculation is processing. Apple juice removes the fiber and concentrates the sugar — it is closer to a soft drink than to fruit. Apple sauce is somewhere in between, and commercial apple sauce usually has added sugar. A diabetic dog should get neither.</p>

        <h2>Apple products to avoid completely</h2>
        <table>
          <thead><tr><th>Product</th><th>Why not</th></tr></thead>
          <tbody>
            <tr><td>Apple pie / crumble</td><td>Pastry fat, sugar, sometimes raisins — and raisins are a genuine emergency</td></tr>
            <tr><td>Apple juice</td><td>Concentrated sugar, no fiber, no satiety</td></tr>
            <tr><td>Sweetened apple sauce</td><td>Added sugar; some brands add xylitol-adjacent sweeteners</td></tr>
            <tr><td>Baked apples with honey</td><td>Honey is high-sugar and often carries botulism spores — never for puppies</td></tr>
            <tr><td>"Apple flavour" dog chews</td><td>Usually sugar, glycerin and flavourings with no apple at all</td></tr>
          </tbody>
        </table>
        <p>Raisins deserve their own line because they look like an innocent dried fruit and are not. Even small numbers of raisins have caused acute kidney injury in dogs, and there is no established safe dose. A fruit cake or mince pie left on a counter is a far greater danger than any apple core. See <a href="/dog-nutrition/foods-toxic-to-dogs/">the toxic foods list</a>.</p>

        <h2>When to skip apples</h2>
        <ul>
          <li><strong>Dogs with a sensitive gut.</strong> Apple fiber is fine for most, but a dog with chronic loose stool may do better on a lower-fiber treat.</li>
          <li><strong>Dogs with few teeth or dental pain.</strong> Grate the apple or steam it soft.</li>
          <li><strong>Dogs that gulp.</strong> Slices are safer than chunks, and watch the first few times.</li>
          <li><strong>Any dog mid-elimination diet.</strong> Apple is not a protein, but a trial should not have new items added mid-way.</li>
        </ul>

        <h2>Other uses for apple in a dog's day</h2>
        <p><strong>Frozen apple slices</strong> work like a chew for teething puppies and dogs that need occupying in hot weather — the cold numbs sore gums, and the slice takes minutes to work through.</p>
        <p><strong>Apple in a food toy</strong> — a few slices jammed into a rubber toy with a spoon of plain yoghurt turn a two-minute snack into fifteen minutes of work.</p>
        <p><strong>Apple as a training reward.</strong> Cut into 5 mm cubes; most dogs find apple high-value enough for indoor training, though not usually for recall outdoors.</p>
        <p><strong>Apple in a bland diet.</strong> A spoon of steamed, unsweetened apple sauce can firm up loose stool thanks to its pectin content — the same principle as the canned pumpkin trick, in a smaller dose.</p>
        """,
        "faq": [
            ("Can dogs eat apples?", "Yes. Apple flesh is safe, low in calories and high in fiber. Remove the core, seeds and stem, and cut it into wedges rather than chunks."),
            ("Are apple seeds dangerous for dogs?", "They contain amygdalin, which releases cyanide when crushed — but an individual seed contains very little, and intact seeds pass through. A single core is not a crisis; daily cores are a bad habit worth breaking."),
            ("How much apple can a dog eat?", "About half a small apple for a medium dog, 2–3 slices for a toy breed, one small apple for a large dog, keeping all treats under 10% of daily calories."),
            ("Should I peel apples for my dog?", "No need. The skin holds most of the fiber and polyphenols. Peel only if your dog has a sensitive stomach or dental problems."),
            ("Can dogs eat apple skin?", "Yes, after washing. Apples are on the dirty dozen list for pesticide residue, so rinse properly before serving."),
            ("Can diabetic dogs eat apples?", "In small amounts, counted within the daily carbohydrate allowance. Avoid apple juice and sweetened apple sauce entirely — the fiber is gone and the sugar is concentrated."),
            ("Can dogs eat apple cores?", "They should not, as a habit. The core carries the seeds and the stem, and its shape is a choking risk. An accidental core once is very unlikely to cause harm."),
            ("Can puppies eat apples?", "Yes, in small pieces with the core and seeds removed. Grate or steam them for very young puppies, and introduce one new food at a time."),
        ],
        "related": ["can-dogs-eat-carrots", "can-dogs-eat-bananas", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "can-dogs-eat-watermelon",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Watermelon? Yes — Rind and Seeds Off",
        "url": "/dog-nutrition/can-dogs-eat-watermelon/",
        "description": "Seedless watermelon flesh is a hydrating, low-calorie summer treat most dogs love. Why to skip the rind and seeds, and exactly how much is actually safe.",
        "lede": "Yes, watermelon is safe for dogs — the red flesh only. Leave out the rind and the seeds, which can upset the stomach or cause a blockage.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is watermelon good for dogs?</h2>
        <p>The flesh is about 92% water, so it is one of the best ways to add hydration on a hot day. A cup of diced watermelon (about 150 g) has roughly 45 calories, a good hit of vitamin A and vitamin C, a little potassium, and almost no fat or sodium. For a dog that turns its nose up at plain water, a few chilled cubes can nudge fluid intake up — useful when you are watching for dehydration during summer walks.</p>

        <h2>Which part of the watermelon can a dog eat?</h2>
        <p>Only the red flesh. The rest of the fruit is where the risk lives:</p>
        <ul>
          <li><b>Rind:</b> tough, fibrous, and hard to digest. It is a known cause of intestinal blockage, especially in smaller dogs that swallow a chunk of it.</li>
          <li><b>Seeds:</b> a few swallowed seeds may only cause mild stomach upset, but in larger amounts they can lodge and obstruct. Seedless watermelon removes the worry entirely.</li>
          <li><b>Flesh:</b> the safe, hydrating part — cut into small cubes.</li>
        </ul>
        <div class="callout">The rind is a bigger hazard than people expect. Even a small piece can cause a blockage, so trim it completely rather than leaving a green rim "for crunch."</div>

        <h2>How much watermelon is safe?</h2>
        <p>Watermelon is a treat, not a meal. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe treat amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>2–3 small cubes (about 1 tbsp diced)</td></tr>
          <tr><td>5–15 kg</td><td>A small handful of cubes (2–3 tbsp)</td></tr>
          <tr><td>15–30 kg</td><td>A handful (up to 1/4 cup diced)</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2 cup diced, occasionally</td></tr>
        </table>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. The rest should come from a complete dog food.</p>

        <h2>How to serve it</h2>
        <ul>
          <li>Use seedless watermelon, or pick out the seeds by hand.</li>
          <li>Cut the flesh into small cubes and remove the green rind entirely.</li>
          <li>For a cooling chew, freeze cubes, or blend flesh with a little water and freeze in an ice tray.</li>
          <li>Wash the outside first — dogs lick the cut surface, so rind dirt matters even though they do not eat it.</li>
        </ul>

        <h2>Can puppies eat watermelon?</h2>
        <p>Yes, in tiny amounts once they are weaned and eating solid food. Puppies have smaller digestive systems, so keep it to a cube or two and watch for loose stools. The same rules apply: flesh only, no rind, no seeds.</p>

        <h2>What if my dog ate too much?</h2>
        <p>A dog that raids a whole watermelon mostly risks a belly ache — bloating, gas, and diarrhea from the sugar and water load. Mild cases pass on their own with water and a bland next meal. Call a vet if there is repeated vomiting, lethargy, a swollen painful belly, or if the dog got into the rind or seeds and may have a blockage. Diabetic dogs should avoid the natural sugar altogether.</p>
        <div class="callout warn">If the dog ate the <b>rind</b> or a lot of <b>seeds</b>, watch closely for blockage signs (straining, repeated vomiting, no stool) and call a vet — that is more urgent than a simple sugar overload.</div>

        <h2>Watermelon vs other fruit treats</h2>
        <p>Watermelon is a strong low-calorie choice, but it is not the only safe one. <a href="/dog-nutrition/can-dogs-eat-bananas/">Banana</a> and <a href="/dog-nutrition/can-dogs-eat-strawberries/">strawberries</a> are also safe in moderation, while <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes and raisins</a> must never be given because they are toxic. For the full rundown of what to avoid, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods list</a>.</p>
        """,
        "faq": [
            ("Can dogs eat watermelon rind?", "No — the rind is tough to digest and can cause a blockage. Feed only the red flesh."),
            ("Can dogs eat watermelon seeds?", "Seedless is best. Swallowed seeds can cause stomach upset or, in large amounts, an obstruction."),
            ("Is watermelon good for overweight dogs?", "Yes — it is very low in calories, so it is a good treat for dogs on a diet, in small amounts."),
            ("Can puppies eat watermelon?", "Yes, a cube or two once weaned and on solid food — flesh only, no rind or seeds, and watch for loose stools."),
            ("How much watermelon can a dog eat?", "Treats should stay under about 10% of daily calories: a few cubes for a small dog, up to half a cup diced for a large one, and only occasionally."),
            ("Can dogs eat frozen watermelon?", "Yes — plain frozen flesh cubes, or a blended ice treat, are a safe cooling summer snack. Never add sugar or syrup."),
            ("Is watermelon safe for diabetic dogs?", "It is best avoided because of the natural sugar; check with your vet before offering any sweet fruit."),
            ("What happens if my dog eats too much watermelon?", "Usually just a sugar-and-water belly ache — bloating, gas, diarrhea — that passes. Call a vet for vomiting, lethargy, a swollen belly, or if the dog ate rind or seeds and may have a blockage."),
        ],
        "related": ["can-dogs-eat-bananas", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("AKC — Fruits and Vegetables Dogs Can and Can't Eat",
             "https://www.akc.org/expert-advice/nutrition/fruits-vegetables-dogs-can-and-cant-eat/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
            "The veterinarians of the ASPCA Animal Poison Control Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-cheese",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Cheese? Small Amounts, Right Kinds",
        "url": "/dog-nutrition/can-dogs-eat-cheese/",
        "description": "Most dogs can eat a small piece of plain cheese, but lactose, fat and mould-ripened varieties are real risks. Which cheeses are safe and how much is too much.",
        "lede": "Most dogs can eat a small piece of plain hard cheese, but it is a high-fat, high-salt, lactose-containing food — a treat, not a staple.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Can dogs eat cheese? Yes, but it is not a health food</h2>
        <p>Cheese is safe for most dogs in small amounts, and it is the most reliable pill-delivery vehicle there is. It is also roughly 30–40% fat, high in sodium, and contains lactose that a good share of adult dogs cannot fully digest.</p>
        <p>So the honest answer is: fine as an occasional treat, wrong as a regular food, and there are a few varieties that should never go near a dog at all.</p>

        <h2>The three real risks</h2>
        <p><strong>Fat.</strong> This is the one that causes actual illness. A dog's pancreas does not handle a sudden fat load well, and repeated high-fat extras are one of the more common triggers for pancreatitis — a painful condition that costs far more to treat than the cheese cost to buy. A dog that has had pancreatitis once should not be given cheese at all.</p>
        <p><strong>Lactose.</strong> Adult dogs produce less lactase than puppies. Some handle cheese easily because hard cheeses are low in lactose; others get gas, loose stool or vomiting from a piece the size of a thumbnail. You find out which kind you have by trying a small piece once.</p>
        <p><strong>Salt.</strong> Cheese is a significant sodium source. A 30 g piece of cheddar carries roughly 180 mg of sodium. Dogs need very little sodium, and while that will not poison a medium dog, it matters for any dog with heart or kidney disease.</p>

        <h2>Which cheeses are safest</h2>
        <table>
          <thead><tr><th>Cheese</th><th>Verdict</th><th>Reason</th></tr></thead>
          <tbody>
            <tr><td>Cottage cheese</td><td>Good, in moderation</td><td>Low fat (if you choose low-fat), high protein, low lactose</td></tr>
            <tr><td>Plain mozzarella</td><td>Good, small amounts</td><td>Lower sodium than hard aged cheeses</td></tr>
            <tr><td>Cheddar, Swiss, Parmesan</td><td>Occasional, small</td><td>Low lactose but high fat and salt</td></tr>
            <tr><td>Cream cheese</td><td>Avoid, or a scrape</td><td>Very high fat, almost no nutritional value</td></tr>
            <tr><td>Brie, Camembert</td><td>Avoid</td><td>High fat, mould rind, soft cheese carries listeria risk</td></tr>
            <tr><td><strong>Blue cheese (Roquefort, Stilton, Gorgonzola)</strong></td><td><strong>Never</strong></td><td>Mould produces mycotoxins that cause tremors and seizures in dogs</td></tr>
          </tbody>
        </table>

        <h2>Why blue cheese is genuinely dangerous</h2>
        <p>Blue cheeses are ripened with <em>Penicillium roqueforti</em>, which produces roquefortine C and related mycotoxins. Dogs are unusually sensitive to these. Ingesting a modest amount of blue cheese can produce within minutes to a couple of hours: restlessness, head pressing, muscle tremors, unsteadiness, and in serious cases seizures and high body temperature.</p>
        <div class="callout">This is not a "small piece is fine" situation. The toxin is in the cheese itself, not in the rind alone, and the reaction is dose-related with a narrow margin. Blue cheese is on the never list alongside chocolate and grapes.</div>
        <p>The same applies to any cheese with visible mould that has gone off, and to cheeses sold as "mould-ripened" more generally — treat the whole family as off-limits.</p>

        <h2>How much cheese is too much</h2>
        <table>
          <thead><tr><th>Dog size</th><th>Weight</th><th>Occasional serving</th></tr></thead>
          <tbody>
            <tr><td>Toy</td><td>under 5 kg</td><td>A piece the size of a pea</td></tr>
            <tr><td>Small</td><td>5–10 kg</td><td>A piece the size of a fingernail</td></tr>
            <tr><td>Medium</td><td>10–25 kg</td><td>A 1 cm cube</td></tr>
            <tr><td>Large</td><td>25–40 kg</td><td>Two 1 cm cubes</td></tr>
            <tr><td>Giant</td><td>over 40 kg</td><td>Three 1 cm cubes</td></tr>
          </tbody>
        </table>
        <p>"Occasional" means a few times a week at most, not daily. Cheese sits inside the 10% treat budget like everything else, and it fills that budget fast because of the calorie density.</p>

        <h2>Cheese as a pill delivery tool</h2>
        <p>This is where cheese earns its place. A small cube of something soft and smelly will carry almost any tablet, and the smell covers the drug taste better than peanut butter does for many dogs. Two practical notes:</p>
        <p>Use the smallest piece that will hold the tablet, not the largest — the point is delivery, not reward. And if your dog is on a long course of medication, rotate the vehicle (cheese, boiled egg, plain chicken) so the fat and sodium do not accumulate over weeks.</p>
        <p>Check the tablet is not one that must be given on an empty stomach, and never crush a modified-release tablet into cheese without asking the vet.</p>

        <h2>Cottage cheese and the bland diet</h2>
        <p>Low-fat cottage cheese is a legitimate protein source in a short-term bland diet, often paired with rice for a dog with a mild upset stomach. It is lower in fat than hard cheese and usually better tolerated.</p>
        <p>Two cautions: it is not a complete diet, so a bland diet should run for a few days at most and under veterinary direction; and check the label for added salt or cream, which some brands include.</p>

        <h2>Cheese for dogs with health conditions</h2>
        <ul>
          <li><strong>Pancreatitis history</strong> — no cheese. The fat load is exactly what you are trying to avoid.</li>
          <li><strong>Kidney disease</strong> — avoid. Sodium and phosphorus both need restricting.</li>
          <li><strong>Heart disease</strong> — avoid or strictly limit, because of sodium.</li>
          <li><strong>Lactose intolerance</strong> — hard aged cheeses are usually tolerated; soft cheeses are not. Or skip it.</li>
          <li><strong>Overweight dogs</strong> — cheese is one of the first treats to cut. A 1 cm cube of cheddar is about 20 calories, which is small; the problem is that nobody gives just one.</li>
        </ul>

        <h2>Cheese products that are not cheese</h2>
        <p>Processed cheese slices, cheese spread, and "cheese flavour" dog treats are usually the worst option: higher sodium, added sugar or maltodextrin, emulsifiers, and often very little actual cheese. If the ingredient list has more than five items, it is not a treat — it is a snack product formulated for palatability.</p>
        <p>Also avoid anything with herbs, garlic or onion in it. Garlic and onion are both toxic to dogs at sufficient dose, and they turn up in cheese spreads and seasoned cheeses routinely. See <a href="/dog-nutrition/foods-toxic-to-dogs/">the full toxic foods list</a>.</p>
        """,
        "faq": [
            ("Can dogs eat cheese?", "Most dogs can eat a small piece of plain hard cheese occasionally. It is high in fat and salt and contains lactose, so it is a treat, not a food."),
            ("Is blue cheese safe for dogs?", "No. Blue cheeses contain mycotoxins from the mould used to ripen them, which can cause tremors, unsteadiness and seizures in dogs. Never feed it."),
            ("What is the safest cheese for dogs?", "Low-fat cottage cheese and plain mozzarella are the best choices — lower in fat and sodium than aged hard cheeses. Keep portions tiny."),
            ("Can dogs eat cheddar?", "Yes, in small amounts. Cheddar is low in lactose but high in fat and salt, so a 1 cm cube occasionally is the limit for a medium dog."),
            ("Does cheese make dogs constipated?", "It is more likely to cause the opposite. Lactose and fat in cheese commonly produce gas and loose stool in dogs that do not tolerate it well."),
            ("Can I hide a pill in cheese?", "Yes, and it works well — use the smallest piece that holds the tablet and rotate the food vehicle if the course lasts more than a few days."),
            ("Can dogs with pancreatitis eat cheese?", "No. The fat content is exactly what triggers pancreatitis. Keep cheese away from any dog with a pancreatitis history."),
            ("Is cottage cheese good for dogs?", "Low-fat cottage cheese is a reasonable short-term protein source in a bland diet, and is usually better tolerated than hard cheese. It is not a complete diet."),
        ],
        "related": ["can-dogs-eat-eggs", "can-dogs-eat-chicken", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "can-dogs-eat-peanut-butter",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Peanut Butter? Yes — Read the Label First",
        "url": "/dog-nutrition/can-dogs-eat-peanut-butter/",
        "description": "Peanut butter is a favorite dog treat, but xylitol in some brands is deadly. How to read the label, choose a safe jar, and how much of it is safe to give.",
        "lede": "Yes, plain peanut butter is safe for dogs \u2014 the risk is xylitol in the jar, not the peanut. The ceiling is lower than most owners think: 94 kcal and 8 g of fat per tablespoon.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <div class="callout warn"><b>If the jar lists xylitol and your dog has eaten any of it, phone the vet now.</b> Blood sugar can crash within 30 minutes — before any symptom is visible — and liver injury can follow over the next two to three days. Do not wait to see how it goes, do not induce vomiting unless a vet tells you to, and take the jar with you so the vet can read the xylitol figure off the label. The dose thresholds are below.</div>

        <h2>How this page was put together — and what it is not</h2>
        <p>No jar of peanut butter was tested for this page, and nobody on the team is a veterinarian. What it rests on: published composition figures (USDA FoodData Central) and the veterinary toxicology references listed at the end, especially the xylitol guidance from Pet Poison Helpline and the ASPCA. That is a real basis for a safe-feeding guide, but it is not a substitute for a vet who knows your dog, and it is not individually reviewed by a veterinarian.</p>
        <p>If your dog has a health condition &mdash; pancreatitis, obesity, a known allergy &mdash; treat this as background, not instructions.</p>

        <h2>Is peanut butter safe for dogs?</h2>
        <p>Plain peanut butter — peanuts, maybe a little salt — is safe for dogs and almost universally loved. It is high in fat and calories, so it belongs in the treat column, not the food bowl: a couple of teaspoons a day is plenty for most dogs.</p>
        <p>The complication is not the peanut. It is what else ends up in the jar. A growing number of peanut butter products, especially the ones marketed as healthier for people, are sweetened with xylitol — a sugar alcohol that is safe for humans and devastating for dogs. <b>That single ingredient is the reason this page exists.</b></p>

        <h2>The one ingredient that makes peanut butter deadly: xylitol</h2>
        <p>Xylitol is a sugar substitute found in sugar-free gum, some mints, certain baked goods, and an increasing number of nut butters. In people it barely moves blood sugar. In dogs it triggers a rapid insulin release that can crash their blood glucose within 30 minutes, and at higher doses it causes liver failure.</p>
        <p>The dose thresholds vets work with: <b>about 0.1 g of xylitol per kg of body weight</b> is enough to cause dangerous hypoglycaemia, and roughly <b>0.5 g per kg</b> is where liver injury becomes a real risk. For a 10 kg dog, 0.1 g per kg is one gram of xylitol — less than the amount in a single stick of sugar-free gum. Some peanut butter products contain several grams per serving.</p>
        <div class="callout warn"><b>There is no safe amount to "test".</b> If a jar lists xylitol, it does not become safe by giving a smaller spoon. A dog that has eaten any of it needs a vet call, not a smaller portion.</div>

        <h2>How to read a peanut butter label in 30 seconds</h2>
        <p>You do not need to understand the whole ingredient list. You need to scan for one family of words and stop if you see any of them. Xylitol is allowed to appear under several names, and manufacturers are not required to put it in bold.</p>
        <table>
          <tr><th style="text-align:left">Stop — do not feed</th><th style="text-align:left">Fine for most dogs</th><th style="text-align:left">Fine, but count the calories</th></tr>
          <tr><td>xylitol</td><td>peanuts</td><td>sugar</td></tr>
          <tr><td>birch sugar</td><td>salt</td><td>molasses</td></tr>
          <tr><td>birch bark sugar</td><td>peanut oil</td><td>palm oil</td></tr>
          <tr><td>wood sugar</td><td>—</td><td>hydrogenated vegetable oil</td></tr>
          <tr><td>xylite</td><td>—</td><td>honey</td></tr>
        </table>
        <p>If the label says "sugar alcohol" without naming which one, treat it as a no. If the packaging advertises "no sugar added" but the ingredient list includes anything ending in <i>-ol</i>, that is the xylitol hiding in plain sight.</p>

        <h2>Why "no sugar added" and "low fat" jars are the riskiest</h2>
        <p>This is the part that catches people out. The plain, cheap, own-brand jar is usually the safest one on the shelf, because it is just peanuts and salt. The premium products — reduced-fat, no-added-sugar, "natural sweetness" — are exactly the ones where a manufacturer needs to replace sweetness and bulk, and xylitol is a cheap way to do both.</p>
        <p>Powdered peanut butter is a separate case. It is lower in fat and calories because the oil has been pressed out, but the ingredient list still has to be read the same way, and some brands add sweeteners to compensate for the missing fat. Crunchy versus smooth makes no difference to safety — it is the same product with pieces left in.</p>

        <h2>How much peanut butter can a dog have?</h2>
        <p>The standard veterinary rule is that treats should stay under <b>10% of a dog's daily calorie intake</b>. Peanut butter runs about 588 kcal per 100 g, or roughly 32 kcal per level teaspoon, so the ceiling arrives faster than most owners expect — a large dog's whole treat budget can disappear into three or four spoons.</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Approx. daily calories</th><th style="text-align:left">Treat budget (10%)</th><th style="text-align:left">Peanut butter ceiling per day</th></tr>
          <tr><td>5 kg</td><td>370 kcal</td><td>37 kcal</td><td>1 teaspoon (about 6 g)</td></tr>
          <tr><td>10 kg</td><td>630 kcal</td><td>63 kcal</td><td>2 teaspoons (about 11 g)</td></tr>
          <tr><td>20 kg</td><td>1,060 kcal</td><td>106 kcal</td><td>3.5 teaspoons (about 18 g)</td></tr>
          <tr><td>30 kg</td><td>1,440 kcal</td><td>144 kcal</td><td>5 teaspoons (about 25 g)</td></tr>
          <tr><td>40 kg</td><td>1,780 kcal</td><td>178 kcal</td><td>6 teaspoons (about 30 g)</td></tr>
        </table>
        <p>These are maintenance estimates for a healthy, neutered adult dog at ideal weight. Puppies, working dogs and intact dogs need more; a dog on a weight-loss plan needs less, and for those dogs peanut butter should be measured rather than spooned.</p>

        <h2>Jar, "natural", or powdered: which one for a dog</h2>
        <p>Peanut butter is sold in three forms, and the marketing around them is aimed at people, not dogs. The numbers below are what decides which one suits a particular dog.</p>
        <table>
          <tr><th style="text-align:left">Per 100 g</th><th style="text-align:left">Regular jar</th><th style="text-align:left">Powdered (defatted)</th></tr>
          <tr><td>Energy</td><td>588 kcal</td><td>400 kcal</td></tr>
          <tr><td>Fat</td><td>50 g</td><td>13 g</td></tr>
          <tr><td>Protein</td><td>25 g</td><td>52 g</td></tr>
          <tr><td>Energy from fat</td><td><strong>77%</strong></td><td><strong>29%</strong></td></tr>
          <tr><td>One level tablespoon</td><td>16 g = 94 kcal</td><td>6 g = 25 kcal</td></tr>
        </table>
        <p>Look at the row that matters and ignore the calories. The defatting process removes oil, so a level spoon of powder carries about a quarter of the energy of a spoon of jar at the same volume, or about two-thirds at the same weight &mdash; but that is not why it is useful. It is useful because the <strong>share of energy coming from fat drops from 77% to 29%</strong>, and fat load, not calorie count, is what a dog with pancreatitis or high blood triglycerides cannot handle.</p>
        <p>For a healthy dog the jar is the better choice: it is a treat, it has a texture a dog will work at in a frozen toy, and 94 kcal is manageable within the table above. For a dog that has had pancreatitis, or one on a strict weight plan, powdered is the version that lets you keep the ritual without the fat &mdash; mixed with water to a paste, it behaves like peanut butter in a toy.</p>
        <p>Two warnings on the powder. It is still a manufactured product, so the xylitol rule applies exactly as it does to the jar &mdash; and defatted products are <em>more</em> likely to carry added sweeteners, because removing the fat removes flavour along with it. And "lower calorie" is a claim about the powder, not about the spoon: a heaped spoon of powder mixed thick delivers about the same as a level spoon of jar, which is how the advantage quietly disappears.</p>
        <div class="callout">Crunchy and smooth are identical for safety &mdash; the only difference is whether the peanut pieces were ground in. "Natural" means the oil separates and needs stirring; it says nothing about xylitol either way.</div>

        <h2>Salt, sugar and palm oil: what actually matters</h2>
        <p><b>Salt.</b> A salted peanut butter is fine for a healthy dog at treat-sized amounts. It matters for dogs with heart disease, kidney disease or hypertension, where total sodium is being managed — for those dogs, buy unsalted.</p>
        <p><b>Sugar and palm oil.</b> Neither is toxic. Both add calories a dog does not need, and a high-fat meal is one of the recognised triggers for pancreatitis. A dog with a history of pancreatitis, or one that has had a high-fat treat followed by vomiting and a hunched posture, should not be given peanut butter at all without asking the vet first.</p>
        <p><b>Hydrogenated vegetable oil.</b> Common in cheaper brands to stop separation. Not poisonous, but it is the ingredient that pushes the fat content up, so check the number rather than the name.</p>

        <h2>Five ways to use peanut butter that actually help</h2>
        <p>Peanut butter earns its place less as a treat and more as a delivery mechanism. These are the uses that hold up:</p>
        <p><b>1. Frozen in a rubber toy.</b> Fill, freeze overnight, hand it over. A frozen stuffed toy lasts 20 to 40 minutes instead of three, which is the difference between a distraction and a snack.</p>
        <p><b>2. Pill delivery.</b> A teaspoon hides most tablets and the smell covers the taste. Ask the vet first if the medication is time-critical — a dog that licks the peanut butter off and leaves the pill has not been medicated.</p>
        <p><b>3. Nail trims and vet visits.</b> A silicone lick mat smeared with peanut butter and stuck to the wall keeps a dog's head occupied while the nails are done. This works better than a bowl because the dog cannot walk away with it.</p>
        <p><b>4. Counter-conditioning.</b> A small amount given at the exact moment a dog hears the doorbell or the hoover changes the association. Keep the portion tiny — this is repetition work, not feeding.</p>
        <p><b>5. Senior dogs with low appetite.</b> A little warm peanut butter stirred into food can restart interest in a dog that has gone off its bowl. If a dog stops eating for more than 24 hours, that is a vet question rather than a palatability question.</p>

        <h2>When peanut butter is the wrong choice</h2>
        <p>Skip it, or ask the vet first, if the dog has a history of pancreatitis or high blood fat, is overweight and on a measured diet, has kidney or heart disease where sodium is restricted, or is scheduled for surgery (fat delays gastric emptying, which matters for anaesthesia).</p>
        <p>Peanut allergy in dogs is rare but real. Signs are itching, hives, facial swelling and, in severe cases, breathing difficulty, usually within minutes to a couple of hours of eating. A dog that reacts to peanuts should also avoid other peanut products, and the reaction should be noted in its records.</p>

        <h2>If your dog ate peanut butter with xylitol</h2>
        <p>Do not wait for symptoms. Xylitol acts fast, and a dog that looks fine at 15 minutes can be seizing at 45. Call your vet or a pet poison service immediately and have the jar in your hand — the amount eaten, the dog's weight and the xylitol content per serving are the three numbers they will ask for.</p>
        <table>
          <tr><th style="text-align:left">Time after eating</th><th style="text-align:left">What can happen</th><th style="text-align:left">What to do</th></tr>
          <tr><td>0–30 minutes</td><td>Often nothing visible yet</td><td>Call the vet or poison service now; do not wait for signs</td></tr>
          <tr><td>30–60 minutes</td><td>Vomiting, weakness, wobbling, collapse</td><td>Emergency visit; blood glucose checked</td></tr>
          <tr><td>1–12 hours</td><td>Severe hypoglycaemia, seizures</td><td>IV glucose and monitoring</td></tr>
          <tr><td>12–72 hours</td><td>Liver enzyme rise at higher doses</td><td>Liver values rechecked; supportive care</td></tr>
        </table>
        <p>Never induce vomiting unless a vet tells you to. With xylitol the risk of aspiration is real, and the treatment that matters is blood glucose, not an empty stomach.</p>
        <p>If the jar did contain xylitol, the dose thresholds and the timings that matter are set out in our <a href="/dog-nutrition/can-dogs-eat-xylitol/">guide to xylitol poisoning</a>. For the wider list of what a dog should never be given, start with the <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods list</a>.</p>

        <h2>If your dog ate peanut butter from a jar — what to check</h2>
        <p>Most peanut butter incidents are about the label, not the peanuts. Use this timeline:</p>
        <table>
          <thead><tr><th>Step</th><th>What to do</th><th>Why</th></tr></thead>
          <tbody>
            <tr><td>1. Read the label now</td><td>Look for xylitol, birch sugar, or any &ldquo;-itol&rdquo; sweetener in the ingredients</td><td>Xylitol is the one additive that turns a treat into an emergency; sugar and salt are not</td></tr>
            <tr><td>2. Xylitol present</td><td>Call a vet or pet poison service immediately, even if the dog seems normal</td><td>Hypoglycaemia can start within 30 minutes; roughly 0.1 g per kg of body weight is enough to cause it</td></tr>
            <tr><td>3. Plain only</td><td>Note how much was eaten; a smear or a teaspoon is a non-event for most dogs</td><td>The risk is calories and fat, not toxicity, at normal amounts</td></tr>
            <tr><td>4. Watch 24 hours</td><td>Loose stool or a mild tummy upset can follow a large amount; persistent vomiting or lethargy means a vet call</td><td>Fat and oil are what cause the delayed gut signs</td></tr>
          </tbody>
        </table>
        <p>The single action that changes the outcome is reading the label before you panic. A jar with no xylitol and a dog that ate a spoonful needs water and observation, not a rushed drive &mdash; but a jar with xylitol and the same spoonful needs a phone call within the hour.</p>

        """,
        "faq": [
            ("How much peanut butter is too much for a dog?", "For a healthy 10 kg dog, about two level teaspoons a day is the ceiling — treats should stay under 10% of daily calories, and peanut butter is roughly 32 kcal per teaspoon. Anything beyond that is weight gain with no nutritional benefit."),
            ("Can dogs eat peanut butter every day?", "Yes, in small measured amounts, as long as the jar contains no xylitol. Daily use is fine for most healthy dogs but adds up fast, so weigh it into the treat budget rather than adding it on top."),
            ("Is crunchy peanut butter safe for dogs?", "Yes. Crunchy and smooth are the same product with peanut pieces left in. Read the ingredient list the same way — the risk is xylitol and other sweeteners, not the texture."),
            ("What if my dog ate peanut butter with xylitol?", "Call your vet or a pet poison service immediately, even if the dog seems normal. Hypoglycaemia can start within 30 minutes, and roughly 0.1 g of xylitol per kg of body weight is enough to cause it."),
            ("Can puppies have peanut butter?", "In tiny amounts, yes, provided it is plain and xylitol-free. Puppies need proportionally more calories but very little fat, so keep it to a smear rather than a spoon and count it in their daily food."),
            ("Is peanut butter good for hiding pills?", "It is one of the better options — thick enough to coat a tablet and strong enough in smell to mask it. Confirm with your vet that the drug can be given with food, and watch that the pill actually goes down."),
            ("Can dogs be allergic to peanut butter?", "Rarely, yes. Signs include itching, hives, facial swelling and breathing difficulty, usually within minutes to two hours. Stop feeding it and have the reaction recorded by your vet."),
            ("Does peanut butter help a dog's dry skin?", "Not really. The fat in peanut butter is mostly omega-6, which can push inflammation the wrong way when fed in excess. Skin and coat support comes from omega-3s and a balanced diet, not from peanut butter."),
            ("Is powdered peanut butter safe for dogs?", "Yes, if the only ingredient is peanuts. Defatting drops the fat from about 50 g to 13 g per 100 g, so the share of energy from fat falls from 77% to 29% \u2014 which is the real reason to use it for a dog with pancreatitis or high blood fats, not the calorie count. Read the label first: defatted products more often carry added sweeteners."),
            ("Can dogs eat peanuts on their own?", "Yes \u2014 plain, unsalted, shelled peanuts are safe in small numbers and carry no xylitol risk, because nothing has been added. The catch is calories: they are the same 588 kcal per 100 g as peanut butter, and whole peanuts are a choking shape for a small dog. Shells and salted bar snacks are not."),
        ],
        "related": ["can-dogs-eat-xylitol", "can-dogs-eat-bread", "can-dogs-eat-bananas"],
        "sources": [
            ("Pet Poison Helpline — Xylitol",
             "https://www.petpoisonhelpline.com/poison/xylitol/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The Veterinary Toxicology team at Pet Poison Helpline",
            "The veterinarians of the ASPCA Animal Poison Control Center",
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "can-dogs-eat-carrots",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Carrots? Yes — A Near-Perfect Treat",
        "url": "/dog-nutrition/can-dogs-eat-carrots/",
        "description": "Carrots are one of the healthiest dog snacks around — raw or cooked, low in calories, and good for teeth. How to serve them and just how much is too much.",
        "lede": "Yes, carrots are one of the best treats you can give a dog: low in calories, high in fiber and vitamin A, and a crunchy chew many dogs enjoy.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Can dogs eat carrots? The short answer</h2>
        <p>Yes. Carrots are safe for dogs of every age, raw or cooked, and they sit near the top of the list of treats a vet will not sigh about. A medium carrot is roughly 25 calories — about half a commercial biscuit — and it takes a dog several minutes to eat, which is the part most treats get wrong.</p>
        <p>The two things that actually matter are size and quantity. Size because a whole carrot can lodge in the throat of a dog that bolts food, and quantity because "healthy" is not the same as "free". Everything below is about getting those two right.</p>

        <h2>Why carrots suit dogs so well</h2>
        <p>Carrots are around 88% water, low in fat, and provide fiber, potassium and beta-carotene. That last one is the headline nutrient, and it is worth understanding properly — see <a href="#vitamin-a">the vitamin A section</a> below, because the common warning about carrots and vitamin A is largely backwards.</p>
        <p>The chewing action is a genuine side benefit. A raw carrot gives a dog something to work at, which is useful for the dog that finishes a biscuit in four seconds and then looks for furniture.</p>

        <h2>How much carrot can a dog have?</h2>
        <p>The rule that keeps this simple: treats of any kind should stay under 10% of a dog's daily calories. For carrot specifically, that works out roughly like this.</p>
        <table>
          <thead><tr><th>Dog size</th><th>Approx. weight</th><th>Daily carrot ceiling</th><th>Calories</th></tr></thead>
          <tbody>
            <tr><td>Toy</td><td>under 5 kg</td><td>2–3 thin slices or 1 baby carrot</td><td>~8</td></tr>
            <tr><td>Small</td><td>5–10 kg</td><td>Half a medium carrot</td><td>~12</td></tr>
            <tr><td>Medium</td><td>10–25 kg</td><td>1 medium carrot</td><td>~25</td></tr>
            <tr><td>Large</td><td>25–40 kg</td><td>1–2 medium carrots</td><td>~40</td></tr>
            <tr><td>Giant</td><td>over 40 kg</td><td>2 medium carrots</td><td>~50</td></tr>
          </tbody>
        </table>
        <p>These are ceilings, not targets. A dog that gets carrot every day and also gets cheese, chicken and a dental stick is not eating a balanced diet — it is eating a diet with a vegetable garnish. Rotate the treats.</p>

        <h2>Raw, cooked, frozen or puréed?</h2>
        <table>
          <thead><tr><th>Form</th><th>Best for</th><th>Watch out for</th></tr></thead>
          <tbody>
            <tr><td>Raw sticks</td><td>Teeth, boredom, dogs who eat slowly</td><td>Cut lengthwise into batons, not coins</td></tr>
            <tr><td>Steamed or boiled</td><td>Puppies, senior dogs, dogs with bad teeth</td><td>No salt, no butter, no stock</td></tr>
            <tr><td>Frozen whole</td><td>Heavy chewers, hot weather</td><td>Only for dogs that chew rather than swallow</td></tr>
            <tr><td>Purée</td><td>Mixing into kibble, pill hiding</td><td>Check nothing sweetened was added</td></tr>
          </tbody>
        </table>

        <h2>Sizing: the choking risk most guides skip</h2>
        <p>The safest cut is a baton longer than the dog's muzzle is wide. A piece that is too long to swallow in one motion gets chewed; a piece that is exactly mouth-sized gets inhaled. This is why round coins cut from a fat carrot are the worst option — the diameter matches the airway almost perfectly, and a determined dog does not chew them.</p>
        <div class="callout">If your dog has ever swallowed a treat whole without chewing, grate the carrot or steam it soft. A baby carrot is not automatically a safe size — it is a safe size for some dogs.</div>
        <p>Supervise the first few times regardless of size, and know what a choking dog looks like: paws at the mouth, wide eyes, no sound. A dog that is coughing is moving air; a dog that is silent is not.</p>

        <h2>Can dogs eat carrot tops?</h2>
        <p>Yes, the leafy green tops are edible in small amounts — a small handful chopped into food. They carry vitamin K and some fiber. Two cautions: wash them properly if they came from a garden, and do not make them a daily habit in quantity, because a sudden large serving of any new green tends to produce loose stool rather than any benefit. Carrot tops are also mildly diuretic in folk use; there is no strong evidence either way, so keep it occasional.</p>

        <h2>Do carrots actually clean teeth?</h2>
        <p>Partly, and it is worth being precise about which part. The crunch produces mechanical friction against the outer surfaces of the premolars, which can reduce soft plaque on those surfaces. What it does not do is reach the gum line or the gaps between teeth, which is where periodontal disease actually starts.</p>
        <p>So carrots are an adjunct, not a substitute. The things with real evidence behind them are daily brushing with a dog-specific paste, and veterinary dental checks. If you are relying on carrots instead of brushing, you are treating a marketing claim as a dental plan.</p>

        <h2 id="vitamin-a">Vitamin A: why carrots are safer than the warning suggests</h2>
        <p>Carrots contain beta-carotene, which is a <em>provitamin</em> — the body converts it to vitamin A only as needed, and the conversion in dogs is inefficient to begin with. That regulatory step is the reason carrot intake does not cause vitamin A toxicity in dogs.</p>
        <p>Preformed vitamin A is a different matter. It is already the active form, absorption is not rate-limited, and it accumulates in the liver. The food that causes real vitamin A poisoning in dogs is not carrot — it is <strong>liver</strong>, fed in large amounts regularly, and some complete diets that oversupply it. If you are worried about vitamin A, look at the organ meat in the bowl, not the vegetable.</p>

        <h2>Sugar, diabetes and weight</h2>
        <p>Carrots are sweeter than most vegetables and their glycemic index is moderate — higher cooked than raw. In the portion sizes above, the glycemic load is small enough that most diabetic dogs can have carrots as a treat, provided they are counted within the day's carbohydrate allowance set by the vet.</p>
        <p>What is not fine: carrot juice (concentrated sugar, no fiber), carrot cake (sugar, raisins, possibly xylitol — <a href="/dog-nutrition/foods-toxic-to-dogs/">check the toxic foods list</a>), and "carrot" treats that list sugar or honey in the first three ingredients. Read the label on anything shaped like a carrot before handing it over.</p>

        <h2>When to skip carrots</h2>
        <ul>
          <li><strong>Pancreatitis history</strong> — the carrot is not the problem, but carrots are often cooked in fat or served with drippings. Plain and steamed only.</li>
          <li><strong>Dogs that bolt food</strong> — grate or purée until the habit is addressed.</li>
          <li><strong>Puppies in the teething window</strong> — frozen carrot is genuinely useful for sore gums, but supervise, because a puppy working through a frozen chunk can break a piece off.</li>
          <li><strong>Any dog with a new GI upset</strong> — fiber is helpful in a stable gut and unhelpful in an inflamed one. Wait until things settle.</li>
        </ul>

        <h2>Four everyday ways to use them</h2>
        <p><strong>Replace the biscuit.</strong> A medium carrot is about half the calories of a typical dog biscuit and takes twenty times longer to eat. For a dog on a weight-loss plan, this swap alone is worth several hundred calories a week.</p>
        <p><strong>Freeze it.</strong> Whole or in batons, in summer, for dogs that chew. It also buys you ten quiet minutes.</p>
        <p><strong>Purée and freeze in a mould</strong> with plain unsweetened yoghurt — after checking the yoghurt contains no xylitol, which is the one additive that turns a healthy treat into an emergency.</p>
        <p><strong>Use it as a training reward.</strong> Cut into 5 mm cubes. Small and frequent beats large and rare when you are reinforcing a recall.</p>
        """,
        "faq": [
            ("Are raw carrots okay for dogs?", "Yes — raw carrots are safe and the crunch can help clean teeth. Cut them into batons longer than your dog's muzzle is wide rather than round coins, which can lodge in the throat."),
            ("Do carrots help dog teeth?", "Partly. The crunch reduces soft plaque on the outer surfaces of the premolars, but it does not reach the gum line, which is where dental disease starts. Brushing is still the only proven daily measure."),
            ("Can diabetic dogs eat carrots?", "Usually yes, in small amounts. Carrots have a moderate glycemic index but a low glycemic load in treat-sized portions. Count them within the daily carbohydrate allowance your vet has set."),
            ("How many carrots can a dog eat a day?", "Roughly one medium carrot for a 10–25 kg dog, half for a small dog, two for a giant breed — with all treats kept under 10% of daily calories. These are ceilings, not daily targets."),
            ("Can dogs eat cooked carrots?", "Yes. Steam or boil them plain, with no salt, butter or stock. Cooked carrots are softer and a better choice for puppies, senior dogs, and dogs with dental problems."),
            ("Can dogs eat carrot tops?", "Yes, in small amounts. The leafy tops are edible but should be washed well and given occasionally — a large sudden serving of any new green tends to cause loose stool."),
            ("Is it true carrots cause vitamin A poisoning in dogs?", "No. Carrots supply beta-carotene, a provitamin the dog converts only as needed, so toxicity is not a realistic risk. Real vitamin A poisoning comes from large regular servings of liver, which supplies preformed vitamin A."),
            ("Can dogs eat frozen carrots?", "Yes, and they are useful for teething puppies and heavy chewers in hot weather. Supervise: a frozen chunk can break and be swallowed whole by a dog that does not chew properly."),
        ],
        "related": ["can-dogs-eat-bananas", "can-dogs-eat-apples", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("AKC — Fruits and Vegetables Dogs Can and Can't Eat",
             "https://www.akc.org/expert-advice/nutrition/fruits-vegetables-dogs-can-and-cant-eat/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "can-dogs-eat-eggs",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Eggs? Cooked, Plain, and Moderate",
        "url": "/dog-nutrition/can-dogs-eat-eggs/",
        "description": "Cooked eggs are a nutritious, protein-rich food topper for dogs. Why raw eggs are a poor choice, how many a dog can eat per week, and how to serve them.",
        "lede": "Yes, cooked eggs are a healthy, protein-rich addition to a dog's diet. Raw eggs are best avoided because of salmonella risk and a biotin concern.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Can dogs eat eggs? Yes — cooked, plain, in moderation</h2>
        <p>Eggs are one of the most complete protein sources available, and a dog can digest a cooked egg almost entirely. They are also cheap, which makes them the most practical food topper for a dog that has gone off its kibble.</p>
        <p>The three conditions that keep it safe: <strong>cooked</strong>, <strong>plain</strong>, and <strong>counted</strong>. Each one has a real reason behind it, covered below.</p>

        <h2>What an egg actually gives a dog</h2>
        <p>A large egg is about 70 calories, 6 g of protein and 5 g of fat, plus choline, selenium, riboflavin, vitamin B12 and folate. The amino acid profile is close to ideal, which is why egg is used as the reference protein in nutrition science.</p>
        <p>For a dog recovering from illness, a fussy senior, or a dog that needs to gain weight slowly, a cooked egg stirred into the bowl does more than most supplements costing ten times as much.</p>

        <h2>How many eggs can a dog eat?</h2>
        <table>
          <thead><tr><th>Dog size</th><th>Weight</th><th>Sensible weekly ceiling</th><th>Notes</th></tr></thead>
          <tbody>
            <tr><td>Toy</td><td>under 5 kg</td><td>1–2 eggs, spread over the week</td><td>Half an egg per serving</td></tr>
            <tr><td>Small</td><td>5–10 kg</td><td>2–3 eggs</td><td>Half to one per serving</td></tr>
            <tr><td>Medium</td><td>10–25 kg</td><td>3–4 eggs</td><td>One per serving</td></tr>
            <tr><td>Large</td><td>25–40 kg</td><td>4–6 eggs</td><td>One to two per serving</td></tr>
            <tr><td>Giant</td><td>over 40 kg</td><td>6–7 eggs</td><td>Two per serving</td></tr>
          </tbody>
        </table>
        <p>Eggs count as treats, so the 10% rule applies: everything outside the complete diet should total under a tenth of daily calories. A medium dog eating four eggs a week is already at roughly 280 calories of extras — that is most of the treat budget gone.</p>

        <h2>Why raw eggs are a poor choice</h2>
        <p>Two separate problems, often bundled together as one.</p>
        <p><strong>Salmonella and Campylobacter.</strong> Raw eggs can carry both. Dogs are more resistant to salmonella than people are, but not immune — and a dog that licks a raw egg off the floor then licks a child's face is a transmission route that has nothing to do with the dog getting sick.</p>
        <p><strong>Avidin.</strong> Raw egg white contains avidin, a protein that binds biotin (vitamin B7) tightly enough that it cannot be absorbed. One raw white occasionally is trivial. Feeding raw whites daily over weeks is the pattern that causes a deficiency, and the classic sign is dull, brittle coat and skin problems. Cooking denatures avidin, which is why a cooked egg carries none of this risk.</p>
        <div class="callout">The raw-feeding argument that "wolves eat eggs" skips a detail: wild canids eat eggs rarely and inconsistently. Daily raw whites are a modern feeding pattern, not an ancestral one.</div>

        <h2>How to cook them for a dog</h2>
        <ul>
          <li><strong>Boiled.</strong> The simplest option. Eight to ten minutes, cool, peel. No fat added, nothing to burn.</li>
          <li><strong>Scrambled.</strong> Plain, in a non-stick pan with no oil or butter, no salt, no milk. Stir constantly and cook through — runny scrambled egg is undercooked egg.</li>
          <li><strong>Poached.</strong> Fine, but the white must be fully set, not translucent.</li>
          <li><strong>Never fried in oil.</strong> A fried egg is a fat bomb, and repeated high-fat extras are how a dog ends up with pancreatitis.</li>
        </ul>
        <p>No seasoning of any kind. Salt is a genuine toxicity risk at sufficient dose, and onion and garlic powder — both common in egg dishes — are worse. A plain egg tastes fine to a dog; the seasoning is entirely for you.</p>

        <h2>Eggshells: the calcium question</h2>
        <p>Ground eggshell is roughly 95% calcium carbonate and is a legitimate calcium source in home-prepared diets. But it is only appropriate when a vet or a board-certified nutritionist has formulated the diet and calculated how much calcium the bowl actually needs. Sprinkling shell on top of a complete commercial food adds calcium that is already balanced, which pushes the calcium-to-phosphorus ratio out of range.</p>
        <p>If you feed a complete diet — and most people do — skip the shells. If you home-cook, the shell goes in only as part of a formulated recipe.</p>

        <h2>Eggs and pancreatitis</h2>
        <p>An egg is not a high-fat food on its own at 5 g of fat. The problem is what eggs are usually cooked in and served with: butter, oil, cheese, bacon. A dog with a history of pancreatitis can usually have a plain boiled egg; it should never have the Sunday breakfast plate.</p>
        <p>If your dog has had pancreatitis, ask the vet before adding eggs at all, and never introduce them during a flare.</p>

        <h2>Egg allergy in dogs</h2>
        <p>Genuine egg allergy exists but is uncommon, and it is usually a reaction to a specific protein in the white. Signs are itching, ear inflammation, or digestive upset appearing within hours to a couple of days of eating egg. If you suspect it, stop the egg for three weeks and reintroduce deliberately — that is more informative than any test sold online.</p>

        <h2>When to skip eggs</h2>
        <ul>
          <li>Known egg sensitivity or a confirmed food allergy trial that excluded egg.</li>
          <li>Active pancreatitis, or a pancreatitis history without vet clearance.</li>
          <li>Any dog mid-elimination-diet — adding a new protein mid-trial ruins the trial.</li>
          <li>Raw eggs, for any dog, when there are young children or immunocompromised people in the house.</li>
        </ul>

        <h2>Practical ways to use eggs</h2>
        <p><strong>The bland diet.</strong> Plain boiled chicken and rice is the traditional post-upset stomach meal; a boiled egg chopped through it adds protein without adding fat.</p>
        <p><strong>Pill delivery.</strong> A quarter of a hard-boiled egg holds most tablets better than cheese does, with far less salt and fat.</p>
        <p><strong>Fussy eaters.</strong> A warm boiled egg mashed into kibble releases aroma, which is what actually drives a dog's appetite. Warm, not hot.</p>
        <p><strong>Freezer treats.</strong> Whisked egg, cooked in a mug in the microwave until set, cubed and frozen — a two-ingredient treat with no additives.</p>
        """,
        "faq": [
            ("Can dogs eat scrambled eggs?", "Yes, if they are plain — no butter, oil, salt, milk or cheese — and cooked fully through. Runny scrambled egg is undercooked."),
            ("Why not raw eggs for dogs?", "Raw egg white contains avidin, which blocks biotin absorption, and raw eggs can carry salmonella and campylobacter. Cooking removes both problems."),
            ("How many eggs can a dog eat?", "Roughly 3–4 eggs a week for a medium dog, 1–2 for a toy breed, up to 6–7 for a giant breed. Eggs count toward the 10% treat budget."),
            ("Can dogs eat eggshells?", "Ground eggshell is a usable calcium source, but only in a home-prepared diet formulated by a vet or nutritionist. On top of a complete commercial food it unbalances the calcium-to-phosphorus ratio."),
            ("Can dogs eat boiled eggs?", "Yes — boiled is the safest form. Cool it and peel it, and give it plain with no salt."),
            ("Are eggs good for a dog's coat?", "Cooked eggs supply protein, biotin and fatty acids that support coat condition — but only as part of an adequate diet. Raw whites do the opposite over time by blocking biotin."),
            ("Can dogs with pancreatitis eat eggs?", "A plain boiled egg is usually acceptable, because the fat is in what eggs are cooked in, not the egg. Ask the vet first if there is a pancreatitis history."),
            ("Can puppies eat eggs?", "Yes, cooked and in small amounts — a quarter to half an egg for a young puppy. Introduce one new food at a time so you can tell what caused any upset."),
        ],
        "related": ["can-dogs-eat-chicken", "can-dogs-eat-cheese", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "can-dogs-eat-chicken",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Chicken? Yes — Plain, Boneless, Cooked",
        "url": "/dog-nutrition/can-dogs-eat-chicken/",
        "description": "Plain cooked chicken is one of the best foods for a dog, and the base of the classic bland diet. Why bones and seasoning are the real risks, and how much to give.",
        "lede": "Yes — plain, boneless, cooked chicken is one of the safest and most useful foods a dog can eat. The risks come from the bones and the seasoning, not the meat.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Can dogs eat chicken? Yes, and it is the default answer food</h2>
        <p>Ask a vet what to feed a dog with an upset stomach and the reply is usually boiled chicken and rice. That is not folk wisdom — plain chicken is lean, highly digestible, and one of the least allergenic meats, which is why it is also the standard starting protein in elimination diets.</p>
        <p>The meat is not the problem. The two things that send dogs to the clinic after a chicken dinner are <strong>bones</strong> and <strong>seasoning</strong>, and both are entirely avoidable.</p>

        <h2>Why cooked bones are dangerous and raw bones are debated</h2>
        <p><strong>Cooked bones splinter.</strong> Heat changes the collagen structure and makes bone brittle. A cooked chicken bone can break into sharp fragments that perforate the mouth, oesophagus or intestine — a surgical emergency with a real mortality rate. This is the single most common serious chicken-related injury in dogs, and it is entirely predictable.</p>
        <p><strong>Raw bones are a different argument.</strong> Raw poultry bones bend rather than shatter, and raw feeders give them routinely. But raw chicken is also the leading source of <em>Salmonella</em> and <em>Campylobacter</em> contamination in domestic kitchens, and the risk is not only to the dog — it is to every surface, hand and child the dog contacts afterwards. Many veterinary bodies advise against raw poultry for that reason.</p>
        <div class="callout">Whatever position you take on raw feeding, the rule for cooked chicken is absolute: no bones, ever, of any size. A "small soft one" is still a splinter risk.</div>

        <h2>How much chicken to give</h2>
        <table>
          <thead><tr><th>Dog size</th><th>Weight</th><th>Chicken as a topper</th><th>Chicken as a treat</th></tr></thead>
          <tbody>
            <tr><td>Toy</td><td>under 5 kg</td><td>1–2 tablespoons, shredded</td><td>Pea-sized pieces</td></tr>
            <tr><td>Small</td><td>5–10 kg</td><td>30–40 g</td><td>Small cubes</td></tr>
            <tr><td>Medium</td><td>10–25 kg</td><td>60–80 g</td><td>1 cm cubes</td></tr>
            <tr><td>Large</td><td>25–40 kg</td><td>100–130 g</td><td>2 cm cubes</td></tr>
            <tr><td>Giant</td><td>over 40 kg</td><td>150–180 g</td><td>2–3 cm cubes</td></tr>
          </tbody>
        </table>
        <p>As a topper, chicken should replace part of the complete diet's calories, not add to them — otherwise a dog gains weight on "healthy" chicken. As a treat, it counts inside the 10% budget.</p>

        <h2>How to cook it for a dog</h2>
        <ul>
          <li><strong>Boil or poach.</strong> Skinless breast in plain water, simmered until cooked through. The cooking water makes a fat-free broth that is useful for tempting a sick dog to drink.</li>
          <li><strong>Bake plain.</strong> No oil, no salt, no marinade. Bake until the juices run clear.</li>
          <li><strong>Skin off.</strong> Chicken skin is where most of the fat sits. A dog with a sensitive gut or a pancreatitis history should never get skin.</li>
          <li><strong>Cool before serving.</strong> And shred or cube it — whole pieces encourage gulping.</li>
        </ul>
        <p>Absolutely no seasoning. Onion and garlic — including powder — are toxic to dogs and are the default seasoning for chicken in every cuisine. Salt is a genuine risk at dose. A plain boiled chicken breast smells strong enough to a dog that no seasoning is needed.</p>

        <h2>The bland diet, properly made</h2>
        <p>The classic recipe is one part plain boiled chicken to two or three parts cooked white rice, fed in small meals four times a day for a dog with diarrhoea or vomiting. It is deliberately low in fiber and fat so the gut has almost nothing to process.</p>
        <p>Three things people get wrong. It is <strong>not complete nutrition</strong> — it lacks calcium, and feeding it for more than a few days causes problems, so treat it as a 2–4 day bridge. It is <strong>not a treatment</strong> — a dog that is still vomiting after 24 hours, or that is lethargic, needs a vet, not more rice. And it is <strong>not for puppies</strong> without veterinary guidance, because a growing dog has no nutrient reserve to spare.</p>

        <h2>Chicken and food allergies</h2>
        <p>Chicken is one of the more common allergens in dogs — not because it is inherently bad, but because it is in almost every diet, so it is the protein dogs are most often exposed to. A chicken allergy shows as itching (especially ears, paws, face), recurrent ear infections, or chronic digestive upset.</p>
        <p>Diagnosing it requires a proper elimination trial: a novel protein diet for 6–8 weeks with nothing else — no chicken-flavoured treats, no table scraps, no chews. Blood and saliva "allergy tests" sold online are not reliable for food allergy; the trial is the test.</p>

        <h2>Chicken and pancreatitis</h2>
        <p>Skinless breast is one of the lowest-fat meats available, at around 3 g of fat per 100 g. That makes it a reasonable choice even for dogs with a pancreatitis history — but only boiled, skinless, and only after the vet clears it. Chicken skin, thigh meat, and anything fried are not in that category.</p>

        <h2>Chicken products to avoid</h2>
        <table>
          <thead><tr><th>Product</th><th>Why not</th></tr></thead>
          <tbody>
            <tr><td>Rotisserie chicken</td><td>Salt-rubbed, often seasoned with garlic or onion, and the skin is high fat</td></tr>
            <tr><td>Fried or breaded chicken</td><td>Fat, batter, salt — a pancreatitis trigger in one meal</td></tr>
            <tr><td>Deli chicken / sliced sandwich meat</td><td>Very high sodium, nitrates, often onion powder</td></tr>
            <tr><td>Chicken with gravy or stock cubes</td><td>Stock cubes are salt and onion concentrate</td></tr>
            <tr><td>Chicken jerky treats</td><td>Implicated in a documented cluster of kidney and Fanconi-like illness in dogs</td></tr>
          </tbody>
        </table>
        <p>That last row is worth taking seriously. Jerky-type treats, particularly those imported, were linked to a well-documented outbreak of acquired Fanconi syndrome in dogs — a kidney disorder — leading to multiple product withdrawals. Plain cooked chicken is not the same product and carries none of that risk.</p>
        """,
        "faq": [
            ("Can dogs eat chicken?", "Yes. Plain, boneless, skinless cooked chicken is one of the safest and most digestible foods for a dog, and the base of the standard bland diet."),
            ("Can dogs eat chicken bones?", "Never cooked bones — they splinter and can perforate the digestive tract. Raw bones are contested even among raw feeders; keep cooked chicken boneless."),
            ("Is boiled chicken good for dogs?", "Yes. Boiled skinless breast in plain water is the standard recovery food for a dog with an upset stomach, usually paired with white rice for a few days."),
            ("How much chicken should a dog eat?", "As a topper, roughly 60–80 g for a medium dog, scaled by size. It should replace part of the main diet's calories, not be added on top."),
            ("Can dogs eat chicken skin?", "It is not toxic, but it is where most of the fat sits. Avoid it for dogs with sensitive stomachs, weight problems or a pancreatitis history."),
            ("Can dogs eat raw chicken?", "It is a contested practice. Raw chicken is a leading source of salmonella and campylobacter, which poses a risk to people in the household as well as the dog."),
            ("Is chicken a common dog allergen?", "Yes — largely because it is in so many diets. A true diagnosis needs a 6–8 week elimination trial with a novel protein, not a blood test."),
            ("Can dogs eat rotisserie chicken?", "Only the plain inner meat, and only if it is not seasoned. Supermarket rotisserie chicken is salt-rubbed and often contains garlic or onion."),
        ],
        "related": ["can-dogs-eat-eggs", "can-dogs-eat-cheese", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("WSAVA Global Nutrition Guidelines",
             "https://wsava.org/global-guidelines/global-nutrition-guidelines/"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "can-dogs-eat-milk",
        "pillar": "dog-nutrition",
        "title": "Is Milk Good for Dogs? The Numbers Behind the Usual No",
        "dateModified": "2026-11-30",
        "url": "/dog-nutrition/can-dogs-eat-milk/",
        "description": "Is milk good for dogs? Dog milk is 146 kcal per 100 ml; cow's milk is 64 and carries 1.4x the lactose. What that means for puppies, and why lactose-free changes less than you think.",
        "lede": "Is milk good for dogs? No, not as a drink: most adult dogs are lactose intolerant, small amounts are usually harmless, and milk is not a necessity. Cow's milk carries just 44% of the energy of dog milk and 1.4 times its lactose.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>How this page was put together — and what it is not</h2>
        <p>No dog was dosed with milk for this page, and nobody on the team is a veterinarian. What it rests on: published milk-composition data (Hand et al., <em>Small Animal Clinical Nutrition</em>, 5th ed.; Zhang et al., <em>Foods</em> 2022) and the veterinary references listed at the end. That is a real basis for a feeding guide, but it is not a substitute for a vet who knows your dog, and it is not individually reviewed by a veterinarian.</p>
        <p>If your dog has a health condition &mdash; diabetes, pancreatitis, a known dairy reaction &mdash; treat this as background, not instructions. The numbers below tell you what is in the bowl; they do not tell you what your dog should eat.</p>

        <h2>Is milk good for dogs?</h2>
        <p>No, not as a drink. Milk is not toxic, and a lap of it will not poison a dog, but it is the wrong food for a species that stopped producing lactase at weaning. That is the whole answer, and the rest of this page is the arithmetic behind it &mdash; because "milk upsets dogs" is repeated everywhere and almost never quantified, which leaves owners guessing whether a splash in the bowl matters.</p>
        <p>The honest version: most adult dogs handle a small amount without symptoms, a minority react to any dairy at all, and nobody can tell you which dog yours is without trying it. What can be measured is how much lactose, protein and energy is actually in the bowl, and how far that is from what a dog is built to digest.</p>
        <h3>Should you give dogs milk?</h3>
        <p>Not as a drink or a daily addition. A tablespoon as a taste is fine for most adult dogs, but water is what they actually need. Milk brings no nutrient a complete diet is missing, so the only reason to offer it is that the dog seems to enjoy it.</p>

        <h3>Is cow's milk bad for dogs?</h3>
        <p>It is not poisonous, but it is the wrong composition: cow's milk carries less than half the energy of dog milk (64 vs 146 kcal per 100 ml) with 1.4 times the lactose. "Bad" overstates the danger for a healthy adult dog and understates the mismatch — a small amount is usually harmless, a bowl is a stomach upset waiting to happen.</p>

        <h3>Can I give my dog milk to drink?</h3>
        <p>If your dog has never shown a dairy reaction, a small splash is unlikely to hurt. If it has, skip it entirely. Either way it should be an occasional taste, not the drink in the bowl &mdash; there is nothing in milk a complete diet does not already provide.</p>

        <h3>Is milk good for dogs every day?</h3>
        <p>No. Daily milk adds lactose and calories with no nutritional gap to fill. Even a dog that tolerates a sip is better off with water; if you want to give dairy regularly, plain yogurt is the gentler option, and still a spoonful rather than a saucer.</p>

        <h3>Lactose intolerance in dogs</h3>
        <p>Most adult dogs lose the lactase enzyme after weaning, so lactose ferments in the gut instead of being digested. That is why "milk upsets dogs" is usual rather than universal: the amount of lactose, and the individual dog's remaining lactase, decide whether a sip or a bowl causes gas and loose stool.</p>

        <h2>What is actually in the bowl</h2>
        <p>Mother dog's milk is the reference point, because it is the only milk a dog's gut evolved to process. Set cow's milk and goat's milk beside it and the "just give them a little" advice starts to look like a compromise rather than a plan.</p>
        <table>
          <tr><th style="text-align:left">Per 100 ml</th><th style="text-align:left">Dog milk</th><th style="text-align:left">Cow's milk</th><th style="text-align:left">Goat's milk</th></tr>
          <tr><td>Energy</td><td><strong>146 kcal</strong></td><td>64 kcal</td><td>69 kcal</td></tr>
          <tr><td>Protein</td><td><strong>7.5 g</strong></td><td>3.3 g</td><td>3.6 g</td></tr>
          <tr><td>Fat</td><td><strong>9.5 g</strong></td><td>3.6 g</td><td>4.1 g</td></tr>
          <tr><td>Lactose</td><td><strong>3.3 g</strong></td><td>4.7 g</td><td>4.0 g</td></tr>
          <tr><td>Calcium</td><td><strong>240 mg</strong></td><td>119 mg</td><td>133 mg</td></tr>
        </table>
        <p style="font-size:13px;color:#6b6f66">Composition of canine, feline, bovine and caprine milk, adapted from <em>Small Animal Clinical Nutrition</em>, 5th ed. (Hand, Thatcher, Remillard, Roudebush, 2010). Canine lactose measured at 1.56&ndash;3.92% across breeds in Zhang et al., <em>Foods</em> 2022;11(3):472.</p>
        <p>Two numbers in that table do all the work. Cow's milk carries <strong>44% of the energy</strong> of dog milk (64 vs 146 kcal) while carrying <strong>1.4 times the lactose</strong> (4.7 vs 3.3 g). So a puppy fed cow's milk gets less than half the calories per millilitre and more of the one component it cannot digest. That is not a subtle imbalance. It is the mechanism behind "never use cow's milk for orphaned puppies", and it is why the failure shows up as diarrhea plus poor growth rather than one or the other.</p>

        <h2>Why does milk upset dogs?</h2>
        <p>Lactose is a disaccharide: one glucose molecule bonded to one galactose molecule. It cannot cross the gut wall in that form. Lactase, the enzyme that splits it, is abundant in nursing puppies and declines sharply after weaning &mdash; that decline is normal, not a defect, and it is the same thing that happens in most adult humans.</p>
        <p>Undigested lactose then does two things at once, and it is worth separating them because they explain different symptoms. Gut bacteria ferment it, producing gas and cramping. And the intact sugar stays in the intestine as an osmotically active particle, holding water with it &mdash; that is the loose stool. A dog that gets gas but normal stools is somewhere in the middle of the spectrum; a dog with sudden watery diarrhea after dairy is at the far end.</p>

        <h2>How much lactose is in a normal portion</h2>
        <p>Veterinary literature does not give a lactose threshold for dogs the way it does for people, because tolerance varies too much between individuals to name a number. What you can do is count grams, so you know whether you are offering a taste or a dose.</p>
        <table>
          <tr><th style="text-align:left">Portion</th><th style="text-align:left">Lactose</th><th style="text-align:left">Roughly equivalent to</th></tr>
          <tr><td>1 tablespoon of milk (15 ml)</td><td>0.7 g</td><td>a taste</td></tr>
          <tr><td>100 ml in the bowl</td><td>4.7 g</td><td>a small saucer</td></tr>
          <tr><td>1 cup (240 ml)</td><td>11.3 g</td><td>a full bowl</td></tr>
          <tr><td>30 g hard cheddar</td><td>under 0.5 g</td><td>a cube</td></tr>
          <tr><td>100 g plain yogurt</td><td>4&ndash;5 g, partly pre-digested</td><td>two spoonfuls</td></tr>
        </table>
        <p>That table explains the otherwise odd fact that cheese is usually fine and milk usually is not. Both are dairy; the difference is where the lactose goes. In hard cheese nearly all of it leaves with the whey, so per 100 g cheddar carries roughly 0.1&ndash;0.5 g against 4.7 g in milk &mdash; an order of magnitude, not a nuance. A 30 g cube therefore delivers less lactose than a single tablespoon of milk, while delivering more fat and salt than most owners expect.</p>

        <h2>How much milk can a dog have?</h2>
        <p>There is no amount that is good for a dog, so the practical rule is about symptoms rather than volume:</p>
        <ul>
          <li><b>Under 1 g of lactose</b> &mdash; a tablespoon or two &mdash; is tolerated by most dogs. This is the range where milk works as a taste, not a drink.</li>
          <li><b>Around 5 g</b> (100 ml) is where dogs with partial lactase production start producing gas. Many are fine; some are not.</li>
          <li><b>Above 10 g</b> (a full cup) produces loose stool in a large share of adult dogs, and reliably in dogs that have reacted before.</li>
          <li><b>Zero</b> is correct for any dog that has already had diarrhea or gas after dairy. There is nothing in milk a dog cannot get from a complete diet, so there is no reason to retry it.</li>
        </ul>
        <p>One caution about using this as a tolerance test: a dog's reaction is not a reliable allergy test. Lactose intolerance is a digestive limit and shows up as gut signs. A true milk allergy is an immune reaction to milk protein and shows up as itching, hives or facial swelling &mdash; and it can appear with a dose far smaller than the amounts above. If you see skin signs rather than stomach signs, stop and treat it as an allergy, not a tolerance question.</p>

        <h2>"Lactose-free" milk: what it fixes, and what it doesn't</h2>
        <p>This is the part almost every "can dogs drink milk" page gets wrong. Lactose-free milk is ordinary milk treated with lactase, so the lactose is already split into glucose and galactose before it reaches the bowl. It is not lower in sugar. A cup of it carries the same 11.3 g of sugars as a cup of regular milk; only the form has changed.</p>
        <p>That matters for dogs more than the label suggests, because of osmolarity. One lactose molecule is one particle. Split it, and you get two. Do the arithmetic on a cup: 11.3 g of lactose is about 33 millimoles of particles; the same 11.3 g broken into glucose and galactose is about 63 millimoles. <strong>The sugar load is identical and the particle count has nearly doubled</strong> &mdash; which is the side of the equation that pulls water into the gut.</p>
        <p>So lactose-free milk solves the enzyme problem and leaves the osmotic one. For a dog with almost no lactase it is genuinely the better of the two, because nothing has to be digested. For a dog that produces some lactase, a large bowl of it can still produce soft stool, and the owner concludes the dog "reacted to lactose-free milk" when what happened was volume. Small amounts, same as before.</p>
        <div class="callout">"Lactose-free" says nothing about what else is in the carton. Flavoured lactose-free milks &mdash; chocolate, strawberry, vanilla &mdash; are the ones to watch: chocolate is toxic to dogs, and sugar-free versions can contain xylitol, which is far more dangerous than any amount of lactose. Plain, unflavoured, and nothing else in the ingredients.</div>

        <h2>Goat milk is not the low-lactose option it is sold as</h2>
        <p>Goat milk has a reputation as the gentle dairy, and pet shops sell it as a near-substitute for mother's milk. The table above shows what it actually is: 4.0 g of lactose per 100 ml against 4.7 in cow's milk. That is <strong>15% less</strong>, not "low lactose", and it is still well above the 3.3 g in dog milk. Its energy density is 69 kcal per 100 ml &mdash; less than half of dog milk's 146.</p>
        <p>Where goat milk does differ is in the fat globules, which are smaller and form a softer curd, so some dogs seem to tolerate it slightly better in practice. That is a real difference in digestion, but it is a difference in texture, not in lactose. A dog that reacts to cow's milk with gas will usually react to goat's milk the same way at the same volume.</p>
        <p>Fermented goat milk products &mdash; kefir, and yogurt made from goat milk &mdash; are a different case again, because the cultures have already consumed part of the lactose. They still are not a milk replacement, and they still should not be given in bowl-sized portions.</p>

        <h2>Is milk safe for puppies?</h2>
        <p>No, and this is the one place where the answer is absolute rather than a matter of volume. An orphaned or supplementary-fed puppy needs a purpose-made bitch milk replacer, not dairy milk from the carton. The numbers from the table above explain why: cow's milk supplies 44% of the energy and 44% of the protein of dog milk, half the calcium, and 1.4 times the lactose, all at once.</p>
        <p>A puppy raised on cow's milk is being under-fed and over-challenged simultaneously, and the visible result &mdash; loose stool and slow growth &mdash; is easy to misread as "a sensitive puppy" rather than "the wrong food". Replacer formulas exist precisely because matching canine milk takes 7.5 g of protein and 9.5 g of fat per 100 ml, which no supermarket dairy does.</p>
        <div class="callout">Cow's milk is not a dilute version of mother's milk. It is a different food: less than half the energy, half the protein, and more lactose. Use a bitch milk replacer and follow its feeding chart by body weight.</div>

        <h2>Better dairy options: yogurt and cheese</h2>
        <p>If you want to share dairy, the two options that make sense are the two with the least lactose:</p>
        <ul>
          <li><b>Plain, unsweetened yogurt</b> &mdash; around 4&ndash;5 g lactose per 100 g, and part of that has already been fermented by the live cultures, which is why it usually sits better than the same volume of milk. A spoonful or two is a treat, not a supplement.</li>
          <li><b>Hard cheese in small cubes</b> &mdash; under 0.5 g lactose per 30 g. The limit here is calories and salt, not lactose, so keep it to a cube or two.</li>
          <li><b>Avoid</b> flavoured, sweetened or chocolate dairy &mdash; the sugar and the chocolate are a bigger problem than the milk, and "dental" or "senior" yogurts can carry sweeteners including xylitol.</li>
        </ul>

        <h2>Signs your dog doesn't tolerate milk</h2>
        <p>Watch for loose stools, excess gas, stomach gurgling, or mild cramping within a few hours of drinking milk. If these appear, drop dairy and offer water instead. Persistent diarrhea deserves a vet check.</p>
        <p>Timing is the useful clue. Lactose symptoms arrive within roughly 30 minutes to a few hours and resolve as the sugar clears the gut. Vomiting that starts immediately, or that repeats, is a different problem and should not be filed under "dairy sensitivity" &mdash; our <a href="/dog-health/dog-vomiting-causes/">dog vomiting guide</a> sets out what is urgent.</p>

        <h2>What about almond, oat, or soy milk?</h2>
        <p>These plant milks are not toxic, but they are not a good idea either. Almond milk is low in protein and often sweetened; oat and soy milks can contain added sugars or even xylitol, which is toxic to dogs, so always read the label. None of them offer nutrition a dog actually needs, and plain water remains the better choice. A tiny taste of an unsweetened, xylitol-free milk alternative is unlikely to harm, but there is no reason to make it a habit.</p>
        <p>One thing worth checking on any plant milk: "unsweetened" and "xylitol-free" are different claims. A carton can be unsweetened and still contain a sugar alcohol for body, and xylitol is the one that sends dogs to hospital. If the ingredient list is not in front of you, do not pour it. Our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods list</a> covers the sweeteners that matter.</p>

        <h2>If your dog drank milk — what to do</h2>
        <p>Most milk incidents are mild and need no vet. Use this timeline rather than guessing:</p>
        <table>
          <thead><tr><th>Time since drinking</th><th>What to watch for</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>0&ndash;2 hours</td><td>Usually nothing yet; lactose is still in the gut</td><td>Offer water. Do not induce vomiting. Note how much and what kind of milk.</td></tr>
            <tr><td>2&ndash;8 hours</td><td>Gas, gurgling, loose stool &mdash; the usual lactose signs</td><td>Withhold further dairy. Most dogs pass it within a day; watch hydration.</td></tr>
            <tr><td>8&ndash;24 hours</td><td>Persistent diarrhea, lethargy, not eating</td><td>Call a vet if it lasts beyond a day or the dog seems unwell.</td></tr>
            <tr><td>Any time</td><td>Vomiting that repeats, hives, facial swelling, difficulty breathing</td><td>These are allergy or choking signs, not lactose &mdash; call a vet now.</td></tr>
          </tbody>
        </table>
        <p>One rule settles most cases: a one-off lap is a non-event for the majority of adult dogs. The dogs that need help are the ones with repeated diarrhea, a known dairy reaction, or skin and breathing signs rather than gut signs.</p>
        <p>The allergy signs in the last row are the ones that turn a milk misunderstanding into an emergency drive. If you ever have to transport a dog in distress, a secure carrier keeps a sick animal from slipping or jumping while you are driving, and makes the trip calmer for both of you. Our <a href="/best/dog-crate/">guide to the best dog crates</a> explains how to choose the right size and a solid, well-ventilated build for travel, not just for training.</p>

        <h2>Bottom line</h2>
        <p>Milk is not poison, but it is also not a treat a dog needs: it delivers the one sugar adult dogs are worst equipped to handle, at less than half the energy density of the milk they evolved on. A tablespoon in the bowl is harmless for most dogs and pointless for all of them. Milk-free water, a cube of cheese, or a spoonful of plain yogurt all do the same job better. For a fruit treat that is genuinely low-risk, <a href="/dog-nutrition/can-dogs-eat-bananas/">banana</a> is the safer habit to build.</p>
        """,
        "faq": [
            ("Is milk good for dogs?", "Usually not. Most adult dogs are lactose intolerant, so milk tends to cause gas and diarrhea rather than provide benefit. Water is the best drink."),
            ("Should you give dogs milk?", "Not as a drink or a daily addition. A tablespoon as a taste is fine for most adult dogs, but water is what they actually need."),
            ("Is cow's milk bad for dogs?", "It is not poisonous, but it is the wrong composition: cow's milk has less than half the energy of dog milk and 1.4 times the lactose. A small amount is usually harmless; a bowl commonly causes an upset stomach."),
            ("Can I give my dog milk to drink?", "If your dog has never shown a dairy reaction, a small splash is unlikely to hurt. If it has, skip it entirely. Keep it an occasional taste, not the daily drink."),
            ("Is milk good for dogs every day?", "No. Daily milk adds lactose and calories with no nutritional gap to fill. Even a tolerant dog is better off with water; plain yogurt is the gentler occasional dairy."),
            ("Why does milk give dogs diarrhea?", "Most adult dogs are lactose intolerant — they lose lactase after weaning, so milk sugar ferments in the gut and loosens stools."),
            ("Can dogs have yogurt instead of milk?", "Plain, unsweetened yogurt is often better tolerated than milk and adds probiotics. Keep it to a spoonful."),
            ("Can puppies drink cow's milk?", "No — use a proper puppy milk replacer. Cow's milk is unbalanced for puppies and can cause diarrhea and poor growth."),
            ("How much milk can a dog drink?", "Under 1 g of lactose — a tablespoon or two — is tolerated by most dogs. 100 ml (4.7 g) gives gas in dogs with partial lactase; a full cup (11.3 g) loosens stools in many adults. Any dog that has reacted before should get none."),
            ("Is cheese okay for dogs?", "Small amounts of plain cheese are usually fine and many dogs tolerate it, but it is calorie-dense, so keep it occasional."),
            ("What should dogs drink instead of milk?", "Water. Every dog should drink water; milk is not a necessary or healthy regular drink."),
            ("My dog drank milk and seems fine — is it okay to keep giving it?", "Some dogs tolerate small amounts. If there are no digestive signs, an occasional sip is fine, but it should never replace water."),
            ("Is lactose-free milk safe for dogs?", "Safer than regular milk for a dog with little lactase, because the sugar is already split and needs no digestion — but it is not lower in sugar. A cup still carries about 11.3 g of sugars, now as glucose and galactose, which nearly doubles the particle count and can still pull water into the gut. Small amounts only, and check that nothing else was added."),
            ("Is goat milk better than cow's milk for dogs?", "Only slightly. Goat milk has 4.0 g of lactose per 100 ml against 4.7 in cow's milk — 15% less, not low-lactose, and still above the 3.3 g in dog milk. Its fat forms a softer curd, which some dogs tolerate better, but the lactose load is nearly the same."),
        ],
        "related": ["can-dogs-eat-cheese", "can-dogs-eat-bananas", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Zhang M, Sun X, Cheng J, Guo M. Analysis and Comparison of Nutrition Profiles of Canine Milk with Bovine and Caprine Milk. Foods. 2022;11(3):472",
             "https://pubmed.ncbi.nlm.nih.gov/35159622/"),
            ("Hand MS, Thatcher CD, Remillard RL, Roudebush P (eds). Small Animal Clinical Nutrition, 5th ed. 2010",
             "https://www.markmorrisinstitute.org/sacn5"),
        ],
        "experts": [
            "The veterinary nutritionists and clinicians of the Cornell Riney Canine Health Center",
            "The veterinarians of the ASPCA Animal Poison Control Center",
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-strawberries",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Strawberries? Yes — Wash and Limit",
        "url": "/dog-nutrition/can-dogs-eat-strawberries/",
        "description": "Strawberries are a safe, vitamin-rich dog treat most dogs love. Why to keep them occasional, how many to offer, and why you should skip sugary toppings.",
        "lede": "Yes, strawberries are safe for dogs in moderation. They are low in calories and full of vitamin C, but their natural sugar means they should stay an occasional treat.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>How this page was put together — and what it is not</h2>
        <p>No dog was fed strawberries for this page, and nobody on the team is a veterinarian. What it rests on: published nutrient figures (USDA FoodData Central) and the veterinary references listed at the end &mdash; the ASPCA, the AKC and Cornell. That is a real basis for a safe-feeding guide, but it is not a substitute for a vet who knows your dog, and it is not individually reviewed by a veterinarian.</p>
        <p>If your dog has a health condition &mdash; diabetes, pancreatitis, a known allergy &mdash; treat this as background, not instructions.</p>

        <h2>Are strawberries good for dogs?</h2>
        <p>Fresh strawberries bring vitamin C, fiber, and antioxidants with very few calories — around 32 kcal per 100 g — which makes them one of the better sweet treats for a dog that is watching its weight. A dog that will not touch a carrot will often take a strawberry.</p>
        <p>They are not, however, a food. Strawberries supply almost no protein, no fat and no calcium, and a dog's diet has to be built on a complete food. Think of them as a treat that happens to be healthier than most, not as something to add to the bowl for nutrition's sake.</p>

        <h2>How many strawberries can a dog have?</h2>
        <p>Because strawberries are so low in calories, the limit is not really about calories — it is about sugar load and about how much fiber a small gut can handle at once. Too many in one sitting produces loose stool, which is the most common complaint owners report.</p>
        <table>
          <tr><th style="text-align:left">Dog size</th><th style="text-align:left">Berries per day</th><th style="text-align:left">Preparation</th></tr>
          <tr><td>Toy breeds (under 5 kg)</td><td>1–2</td><td>Cut into quarters; a whole berry is a choking shape for a small throat</td></tr>
          <tr><td>Small (5–10 kg)</td><td>2–3</td><td>Halved</td></tr>
          <tr><td>Medium (10–25 kg)</td><td>3–5</td><td>Halved or whole</td></tr>
          <tr><td>Large (25 kg and up)</td><td>5–8</td><td>Whole is fine</td></tr>
        </table>
        <div class="callout"><b>The 10% rule still applies.</b> Treats should stay under a tenth of a dog's daily calories. Strawberries rarely threaten that ceiling, but the cream, the jam and the peanut butter they are often served with do.</div>

        <h2>Wash them properly — strawberries are a high-residue crop</h2>
        <p>Strawberries are grown close to the ground, picked by hand and eaten with the skin on, which is why they consistently appear near the top of pesticide-residue monitoring lists. That residue sits on the outside, exactly the part the dog eats.</p>
        <p>The method that works: rinse under running water for about 15 seconds, rub gently, and <b>do not hull them until after washing</b>. Pulling the green top off first opens a channel into the flesh and the berry takes up water, which dulls flavour and does nothing for cleanliness. Soaking in a bowl of water is less effective than running water, and soap or vinegar soaks are not recommended for anything a dog will eat.</p>
        <p>Organic berries reduce the concern but still need rinsing — soil and handling are the other reason to wash.</p>

        <h2>What about the green tops and leaves?</h2>
        <p>The calyx — the green leafy top — is not toxic to dogs. It is also not worth feeding: it is tough, bitter, and it is where residue and grit collect. Hull the berry and throw the top away.</p>
        <p>One genuine caution belongs here. Wild berries picked on a walk are a different matter from shop-bought ones. Unfamiliar red berries in a hedge or park may be a non-toxic lookalike, or may not be — and the bigger risk is a park hedge that has been sprayed. Keep foraging dogs away from unidentified fruit, and if you think a dog has eaten something unknown, call a vet rather than waiting for symptoms.</p>

        <h2>Fresh, frozen or dried: which is safe?</h2>
        <p><b>Fresh.</b> The default. Wash, hull, cut to size, serve plain.</p>
        <p><b>Frozen.</b> Plain frozen berries are fine and keep most of the vitamin C. They make a good cooling chew in summer, but serve them one or two at a time — a dog that swallows a frozen whole berry too fast can gulp air and vomit. Letting them soften for a couple of minutes is the safer version for small dogs.</p>
        <p><b>Dried.</b> This is where it goes wrong. Drying concentrates the sugar several-fold and the pieces are small enough to be eaten by the handful. Dried fruit also clings to teeth. If you feed dried strawberries at all, treat three dried pieces as equal to one fresh berry.</p>
        <p><b>Flavoured, jam, yoghurt, ice cream.</b> No. These carry added sugar, and some sugar-free products are sweetened with xylitol, which is severely toxic to dogs even in small amounts. Strawberry-flavoured dog chews are a separate category — read the label rather than assuming the flavour is real fruit.</p>

        <h2>When strawberries are the wrong choice</h2>
        <p><b>Diabetic dogs.</b> Strawberries are lower in sugar than most fruit — roughly 5 g per 100 g, about half that of an apple — but they are still sugar, and a dog on insulin needs the carbohydrate counted rather than guessed. Ask the vet for an allowance.</p>
        <p><b>Dogs with a sensitive gut.</b> Fiber and seeds can loosen stool. Introduce one berry, wait a day, then increase.</p>
        <p><b>Dogs that have just had surgery or anaesthesia.</b> Fruit is not the issue; the point is that any change to the diet during recovery muddies the picture if something goes wrong. Keep it boring for a few days.</p>
        <p><b>Dogs with a history of pancreatitis.</b> Strawberries themselves are low in fat, so they are not the trigger — but the whipped cream and the peanut butter dip that usually accompany them are.</p>

        <h2>Three ways to serve them that dogs actually use</h2>
        <p><b>1. Frozen strawberry and yoghurt bites.</b> Mash plain berries into a spoon of plain unsweetened yoghurt, freeze in an ice-cube tray. A cooling chew that lasts minutes instead of seconds.</p>
        <p><b>2. Mashed over food.</b> For a dog that has gone off its bowl, a mashed berry stirred through the top adds smell without adding much. Do not replace the meal — just scent it.</p>
        <p><b>3. Training treat for a soft mouth.</b> Halved berries are low-value enough to be repeated ten times in a session without wrecking the calorie budget, which makes them useful for puppies still learning to take treats gently.</p>

        <h2>What to watch for afterwards</h2>
        <p>The usual reaction to too many berries is loose stool within 12 to 24 hours, sometimes with visible seeds. It settles on its own once the berries stop. Vomiting, abdominal pain, or a dog that goes off its food are not normal responses to a strawberry and point to something else — call the vet.</p>
        <p>True strawberry allergy in dogs is uncommon. If you see itching, hives, facial swelling, or breathing difficulty within a couple of hours of eating, stop feeding them and have it recorded.</p>

        <h2>If your dog ate strawberries — what to do</h2>
        <p>Strawberries are rarely an emergency. Use this timeline for the ordinary case:</p>
        <table>
          <thead><tr><th>Time since eating</th><th>What to watch for</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>0&ndash;12 hours</td><td>Usually nothing; seeds and fiber are still moving through</td><td>Offer water. Do not induce vomiting. Note roughly how many were eaten.</td></tr>
            <tr><td>12&ndash;24 hours</td><td>Loose stool, sometimes with visible seeds &mdash; the normal reaction to too many</td><td>Withhold further berries; it settles on its own once they stop.</td></tr>
            <tr><td>Any time</td><td>Vomiting, abdominal pain, going off food, or itching, hives, facial swelling, breathing difficulty</td><td>These are not normal strawberry reactions &mdash; call the vet, as they point to something else or a rare allergy.</td></tr>
          </tbody>
        </table>
        <p>The rule that settles most cases: a few berries are a non-event, and a handful means a day of soft stools. The dog that needs a vet is the one with vomiting, pain, or skin and breathing signs rather than a loose bowel.</p>

        """,
        "faq": [
            ("How many strawberries can a dog eat?", "One to two for a toy breed, two to three for a small dog, three to five for a medium dog, and five to eight for a large dog, per day. Cut them small for small mouths — a whole berry is a choking shape for a toy breed."),
            ("Can dogs eat frozen strawberries?", "Yes, plain frozen berries are safe and keep most of their vitamin C. Serve one or two at a time and let them soften slightly for small dogs, since a frozen whole berry can be swallowed too fast."),
            ("Are strawberry tops safe for dogs?", "The green tops are not toxic, but they are tough, bitter and collect grit and residue. Hull the berry and discard the top rather than feeding it."),
            ("Can dogs eat dried strawberries?", "Only in very small amounts. Drying concentrates the sugar several-fold and makes the pieces easy to eat by the handful. Treat three dried pieces as roughly equal to one fresh berry."),
            ("Can a diabetic dog eat strawberries?", "Only with a vet's allowance. At about 5 g of sugar per 100 g they are lower than most fruit — roughly half an apple — but a dog on insulin needs carbohydrate counted rather than estimated."),
            ("Do I need to wash strawberries before giving them to my dog?", "Yes, every time. Rinse under running water for about 15 seconds and rub gently, and do not pull the green top off until after washing — hulling first lets the berry take up water."),
            ("Can puppies eat strawberries?", "Yes, in very small amounts once they are on solid food. One halved berry is plenty for a puppy, and it should not displace any of their growth diet."),
            ("Can I put strawberries in my dog's food bowl?", "A mashed berry on top of the usual food is fine as a scent topper for a fussy eater. Do not use fruit to bulk out a meal — the bowl still has to be a complete diet."),
        ],
        "related": ["can-dogs-eat-bananas", "can-dogs-eat-watermelon", "foods-toxic-to-dogs"],
        "sources": [
            ("AKC — Fruits and Vegetables Dogs Can and Can't Eat",
             "https://www.akc.org/expert-advice/nutrition/fruits-vegetables-dogs-can-and-cant-eat/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("USDA FoodData Central — Nutrient values",
             "https://fdc.nal.usda.gov/"),
            ("Pet Poison Helpline — Xylitol",
             "https://www.petpoisonhelpline.com/poison/xylitol/"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The nutrition team at the American Kennel Club",
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    {
        "slug": "can-dogs-eat-grapes",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Grapes? NO — They Are Toxic",
        "url": "/dog-nutrition/can-dogs-eat-grapes/",
        "description": "Can dogs have grapes or raisins? No — they can cause sudden kidney failure in dogs, even in tiny amounts. Why there is no safe dose, and what to do next.",
        "lede": "No — grapes and raisins are toxic to dogs and can cause sudden, severe kidney failure. There is no safe amount, so treat any ingestion as an emergency.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <div class="callout warn"><b>If your dog has just eaten a grape or a raisin, act now — not tomorrow.</b> Phone your vet or a poison control line and say three things: the dog's weight, roughly how many grapes or raisins, and how long ago. Do not wait for symptoms: kidney injury in dogs is often silent for the first 24 hours, and the treatment window is measured in hours. Bring the stems, the box or the wrapper with you if you go in. <b>Do not induce vomiting unless a vet tells you to.</b></div>

        <h2>Can dogs eat grapes or raisins?</h2>
        <p>No. Grapes and raisins are toxic to dogs and can cause sudden, sometimes fatal kidney failure — and there is no known safe amount. Some dogs have collapsed after a single grape; others have eaten a handful with no immediate effect. Because no one can predict which dog will react, every ingestion is treated as a potential emergency. This is why the question "can dogs have grapes" gets such a flat no: the risk is real even when the dose looks tiny.</p>

        <h2>How many grapes are toxic to a dog?</h2>
        <p>There is no safe dose, and that is the honest answer rather than a scare tactic. The toxic compound in grapes has never been identified, so veterinarians cannot give you a safe threshold the way they can for chocolate. What is well documented is that toxicity varies enormously between individual dogs, and that raisins are simply dried, concentrated grapes.</p>
        <p>What the case series do give is a <em>lowest reported</em> figure rather than a safe one. Kidney injury has been reported from as little as <b>about 19.6 g of grapes per kg of body weight</b>, and from <b>about 2.8 g of raisins per kg</b> — which is why raisins are treated as roughly seven times more potent by weight, and why a 40 g box of raisins is a serious event for a 10 kg dog. Those are the lowest doses in the published cases, not thresholds; dogs have been reported to react well below them, and other dogs have eaten far more with no effect. Neither fact helps you tonight, which is why the guidance stays flat: any amount is a phone call.</p>
        <p>As a practical guide, the smaller the dog, the fewer grapes it takes to get into that range. A 5 kg (11 lb) dog that eats three or four grapes is in the same danger zone as a 30 kg (66 lb) dog that eats a whole bunch:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Grapes that raise concern</th><th style="text-align:left">What to do</th></tr>
          <tr><td>Up to 5 kg (small/toy breeds)</td><td>1–3 grapes</td><td>Call vet / poison control now</td></tr>
          <tr><td>5–10 kg</td><td>3–5 grapes</td><td>Call vet / poison control now</td></tr>
          <tr><td>10–25 kg</td><td>5–10 grapes</td><td>Call vet; expect monitoring</td></tr>
          <tr><td>25 kg and up</td><td>A small handful or more</td><td>Call vet; large dogs are still at risk</td></tr>
        </table>
<p>Because there is no threshold to compare against, the <a href="/tools/toxic-food-dose-calculator/">toxic food dose calculator</a> refuses to give grapes a safe band at all — it shows the grams per kilogram as context and returns red for any amount above zero.</p>
        <div class="callout warn"><b>Raisins count for more.</b> Because they are dried, the same weight holds roughly four times the grape material. A small box of raisins (about 40 g) can be as dangerous as a large bunch of fresh grapes.</div>

        <h2>What happens after a dog eats grapes — the timeline</h2>
        <p>Symptoms do not always appear right away, which is exactly why waiting is dangerous. The typical progression looks like this:</p>
        <ul>
          <li><b>0–12 hours:</b> Vomiting and diarrhea are often the first signs, sometimes with reduced appetite and restlessness.</li>
          <li><b>12–24 hours:</b> Lethargy, abdominal pain, and unusual thirst may appear as the kidneys come under stress.</li>
          <li><b>24–72 hours:</b> This is the danger window for kidney failure. Urine output can drop (oliguria) and then stop (anuria). At this stage the damage is severe and much harder to reverse.</li>
        </ul>
        <p>Because the worst harm shows up a day or two later, the time to act is <em>before</em> symptoms — the moment you realise your dog ate grapes.</p>

        <h2>What to do right now if your dog ate grapes</h2>
        <div class="callout warn"><b>Call your veterinarian or an animal poison control line immediately.</b> Do not wait for symptoms. Early treatment — inducing vomiting and starting intravenous fluids — dramatically improves the outcome.</div>
        <ul>
          <li>Note <b>how many</b> grapes or raisins and <b>roughly when</b> they were eaten. This tells the vet how aggressive to be.</li>
          <li>Keep grapes, raisins, and anything made with them (bakery items, trail mix, raisin bread) out of reach going forward.</li>
          <li>Do <b>not</b> try to induce vomiting at home with salt or other remedies — that can cause its own emergencies. Let a professional decide.</li>
          <li>Watch over the next days for vomiting, lethargy, reduced appetite, and especially reduced urination.</li>
        </ul>

        <h2>What will the emergency vet do?</h2>
        <p>Knowing the steps lowers panic, and it is worth understanding why speed matters:</p>
        <ul>
          <li><b>Decontamination:</b> If the ingestion was recent (usually within 1–2 hours) and your dog is stable, the vet may induce vomiting and give activated charcoal to limit absorption.</li>
          <li><b>IV fluids:</b> Aggressive fluid therapy for 48–72 hours is the single most important step. It supports the kidneys and helps flush the toxin.</li>
          <li><b>Monitoring:</b> Blood and urine tests track kidney values (BUN, creatinine) so failure is caught early.</li>
        </ul>
        <p>Most dogs treated early and aggressively recover fully. Delay is what turns a manageable scare into real tragedy.</p>

        <h2>Are grape products also unsafe?</h2>
        <p>Yes — toxicity is not limited to the whole fruit. Watch for:</p>
        <ul>
          <li><b>Raisins and sultanas</b> — more concentrated, and easy for a dog to eat in quantity.</li>
          <li><b>Grape juice and wine</b> — the toxic principle survives processing.</li>
          <li><b>Raisin bread, cookies, and trail mix</b> — common culprits because they sit on counters within reach.</li>
          <li><b>Food a child dropped</b> — grape halves and raisins on the floor are a frequent source of "I didn't know he ate one."</li>
        </ul>

        <h2>Grapes vs raisins vs safer fruit</h2>
        <p>If you want a genuinely safe treat, skip grapes and raisins and reach for options that are safe in moderation — <a href="/dog-nutrition/can-dogs-eat-bananas/">banana</a> or <a href="/dog-nutrition/can-dogs-eat-strawberries/">strawberries</a> are good choices. For the complete rundown of what to avoid, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods list</a>. And if your dog is already vomiting, our guide to <a href="/dog-health/dog-vomiting-causes/">dog vomiting causes</a> explains what is urgent versus what can wait.</p>
        """,
        "faq": [
            ("How many grapes are toxic to a dog?", "There is no known safe dose. Even one grape has caused kidney failure in some dogs, so any amount is treated as an emergency."),
            ("Can dogs have grapes in any amount?", "No. Because the toxic compound is unidentified and tolerance varies between dogs, there is no amount considered safe. Treat any ingestion as potentially serious."),
            ("Are raisins as dangerous as grapes?", "Yes — raisins are dried grapes and just as toxic, and because they are concentrated, a small box can be as dangerous as a large bunch of fresh grapes."),
            ("What should I do if my dog ate a grape?", "Call your vet or animal poison control now. Do not wait for symptoms; early inducing of vomiting and IV fluids greatly improve the outcome."),
            ("How long after eating grapes do symptoms appear?", "Vomiting and diarrhea often start within 12 hours, but the most dangerous kidney damage typically develops 24–72 hours later, which is why you must act before symptoms show."),
            ("My dog ate one grape and seems fine — should I still worry?", "Yes. Effects can be delayed by a day or two, and some dogs show no early signs at all. A single grape has caused failure in small dogs, so a vet call is the safe move."),
            ("Can grape juice or wine hurt dogs?", "Yes. The toxic principle survives processing, so grape juice and wine are also unsafe for dogs."),
            ("Will my dog be okay after eating grapes?", "Most dogs treated early and aggressively — with decontamination and 48–72 hours of IV fluids — recover fully. The outcome depends heavily on how quickly treatment begins."),
        ],
        "related": ["foods-toxic-to-dogs", "dog-vomiting-causes", "can-dogs-eat-bananas"],
        "sources": [
            ("Pet Poison Helpline — Grapes",
             "https://www.petpoisonhelpline.com/poison/grapes/"),
            ("Pet Poison Helpline — Raisins",
             "https://www.petpoisonhelpline.com/poison/raisins/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
        ],
        "experts": [
            "The Veterinary Toxicology team at Pet Poison Helpline",
            "The veterinarians of the ASPCA Animal Poison Control Center",
        ],
        "disclaimer": "This article is general information, not veterinary advice. If your dog may have eaten grapes or raisins, contact a veterinarian or emergency clinic right away.",
    },
    {
        "slug": "can-dogs-eat-chocolate",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Chocolate? NO — It Is Toxic",
        "url": "/dog-nutrition/can-dogs-eat-chocolate/",
        "description": "Is chocolate bad for dogs? Yes — it contains theobromine, which is poisonous to dogs. Learn why dark and baking chocolate are worst, and what to do next.",
        "lede": "No — chocolate is toxic to dogs because it contains theobromine, which they cannot metabolize well. Dark and baking chocolate are the most dangerous.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is chocolate bad for dogs?</h2>
        <p>Yes. Chocolate is toxic to dogs because it contains theobromine (and caffeine), stimulants their bodies break down far more slowly than ours. The theobromine builds up and over-excites the heart and nervous system. This is why "is chocolate bad for dogs" gets an unqualified yes — and why the type and amount matter so much.</p>

        <h2>Why is chocolate toxic to dogs?</h2>
        <p>Humans metabolise theobromine quickly; dogs do not — it can linger in their system for 17–24 hours or more, so even a moderate amount keeps stimulating them the whole time. The darker and purer the chocolate, the more theobromine it carries, which is why baking and dark chocolate are far more dangerous than milk chocolate.</p>

        <h2>How much chocolate is dangerous?</h2>
        <p>The danger depends on two things: the type of chocolate and your dog's weight. Theobromine content varies roughly like this:</p>
        <table>
          <tr><th style="text-align:left">Type of chocolate</th><th style="text-align:left">Theobromine per ounce (approx.)</th><th style="text-align:left">Risk level</th></tr>
          <tr><td>White chocolate</td><td>~0.25 mg</td><td>Negligible theobromine (but still fat and sugar)</td></tr>
          <tr><td>Milk chocolate</td><td>~44–60 mg</td><td>Mild risk in small dogs</td></tr>
          <tr><td>Dark / semi-sweet (50–60% bars, chips)</td><td>~150–160 mg</td><td>Dangerous in small amounts</td></tr>
          <tr><td>Baking / unsweetened, 85%+ bars</td><td>~390–450 mg</td><td>Very dangerous in tiny amounts</td></tr>
          <tr><td>Cocoa powder (dry)</td><td>~737–800 mg</td><td>Extremely dangerous</td></tr>
        </table>
        <p>Bars labelled 70% or higher do not have their own row because cocoa-solids content varies too much between brands; they sit between the dark and the baking rows, so treat an unknown dark bar as baking chocolate. The full arithmetic, per kilogram of dog, is in the <a href="/tools/chocolate-toxicity-calculator/">chocolate toxicity calculator</a> — it takes the weight, the chocolate type and the amount, and returns the mg/kg figure a vet will ask for.</p>
        <p>As a rough guide, mild signs begin around <b>20 mg of theobromine per kg of body weight</b>, and severe or life-threatening signs around <b>40–50 mg/kg</b>. For a 10 kg (22 lb) dog, that is mild effects from roughly 3–4 oz of milk chocolate but under half an ounce of baking chocolate; for a 25 kg dog, about 9 oz of milk chocolate or just over 1 oz of baking chocolate.</p>
        <div class="callout warn">When in doubt, assume it is serious. Small dogs, dark chocolate, and any baking chocolate or cocoa powder all move quickly into dangerous territory.</div>

        <h2>Chocolate toxicity by dog weight, in grams</h2>
        <p>The same two thresholds, converted into the units printed on a wrapper. Each cell gives the amount that brings the first signs (about 20 mg of theobromine per kg of dog) and the amount that reaches the cardiac range (40–50 mg/kg). The figures are approximations because cocoa content varies by brand — read a cell that says "13 g" as "a couple of squares", not as a laboratory limit.</p>
        <table>
          <tr><th style="text-align:left">Dog's weight</th><th style="text-align:left">First signs<br>milk / dark 50–60% / baking 85%+</th><th style="text-align:left">Cardiac range<br>milk / dark / baking</th></tr>
          <tr><td>2.5 kg (5 lb)</td><td>27 g / 9 g / 3 g</td><td>55 g / 18 g / 7 g</td></tr>
          <tr><td>5 kg (11 lb)</td><td>55 g / 18 g / 7 g</td><td>109 g / 37 g / 13 g</td></tr>
          <tr><td>10 kg (22 lb)</td><td>109 g / 37 g / 13 g</td><td>218 g / 73 g / 27 g</td></tr>
          <tr><td>20 kg (44 lb)</td><td>218 g / 73 g / 27 g</td><td>436 g / 146 g / 54 g</td></tr>
          <tr><td>30 kg (66 lb)</td><td>327 g / 110 g / 40 g</td><td>654 g / 219 g / 81 g</td></tr>
          <tr><td>40 kg (88 lb)</td><td>436 g / 146 g / 54 g</td><td>872 g / 293 g / 108 g</td></tr>
        </table>
        <p>Three anchors make the table usable in a kitchen at midnight. A <b>standard milk chocolate bar is about 45 g</b>, so a 5 kg dog is a bar away from the first signs and two and a half bars from the cardiac range. A <b>single square of unsweetened baking chocolate is about 28 g</b>, which takes a 10 kg dog straight past the first-signs line (13 g) and to the edge of the cardiac range (27 g) — a dog that has eaten one square is a phone call, not a wait-and-see. And cocoa powder is the outlier: at roughly 27 mg of theobromine per gram it needs no arithmetic at all — a heaped tablespoon in a cake mix is a veterinary call for any dog under 15 kg.</p>
        <p>White chocolate is the exception that proves the rule. It has almost no theobromine, so the table above does not apply: a 5 kg dog would have to eat close to two kilos of it before the stimulant mattered, and by then the fat and sugar have caused pancreatitis instead. The dose is not the reason to keep white chocolate away from a dog — the 30 g of fat per 100 g is.</p>
        <p>Where the table stops being useful is cocoa percentages between 60% and 85%, which is most of the dark bar shelf. Take the worst case: treat a 70–85% bar as baking chocolate and you will over-estimate the risk, which is the correct direction to be wrong in when the alternative is waiting for symptoms.</p>

        <h2>What are the symptoms of chocolate poisoning?</h2>
        <p>Signs usually appear within a few hours and can escalate. Watch for:</p>
        <ul>
          <li>Restlessness, panting, and a racing heart.</li>
          <li>Vomiting and diarrhea.</li>
          <li>Tremors, muscle twitching, and in severe cases seizures.</li>
          <li>High body temperature and, without treatment, collapse.</li>
        </ul>

        <h2>How long after eating chocolate do symptoms start?</h2>
        <p>Theobromine is absorbed within a few hours and then clears very slowly, so what matters is not only the peak but how long the dog stays above the threshold. A timeline, from the case literature:</p>
        <table>
          <tr><th style="text-align:left">Time after eating</th><th style="text-align:left">What to expect</th></tr>
          <tr><td>0&ndash;2 hours</td><td>Nothing visible. This is the only window in which induced vomiting is useful — which is why the phone call should not wait for symptoms</td></tr>
          <tr><td>4&ndash;6 hours</td><td>First signs in a significant dose: restlessness, panting, thirst, vomiting, a raised heart rate</td></tr>
          <tr><td>6&ndash;12 hours</td><td>The usual peak. Tremors, arrhythmia and, at high doses, seizures tend to appear here</td></tr>
          <tr><td>12&ndash;72 hours</td><td>Slow decline. The half-life is about 17.5 hours in dogs, so a dog can stay symptomatic for two or three days without treatment</td></tr>
        </table>
        <p>Two practical consequences. A dog that seems fine at three hours has not cleared the risk, so do not cancel the vet call on that basis. And a dog that is still trembling at 24 hours is expected to be — it is not a sign that treatment failed, it is the half-life doing what the half-life does. The dose bands behind this timeline are worked out per kilogram in the <a href="/tools/chocolate-toxicity-calculator/">chocolate toxicity calculator</a>.</p>

        <h2>What to do if your dog eats chocolate</h2>
        <div class="callout warn"><b>Call your veterinarian or an animal poison control line right away.</b> Note the type of chocolate, roughly how much, and your dog's weight — those three facts decide how serious it is.</div>
        <ul>
          <li>Small amounts of milk chocolate may cause only mild upset in a large dog, but any dark, semisweet, or baking chocolate is urgent.</li>
          <li>Keep all chocolate, cocoa powder, and baked goods well out of reach.</li>
          <li>Do not try to make your dog vomit at home — let a professional assess and act.</li>
        </ul>

        <h2>What will the emergency vet do?</h2>
        <ul>
          <li><b>Decontamination:</b> If the chocolate was eaten recently and your dog is stable, the vet may induce vomiting and give activated charcoal.</li>
          <li><b>Supportive care:</b> IV fluids and medications to control heart rate, tremors, and seizures as needed.</li>
          <li><b>Monitoring:</b> Because theobromine lingers, the vet may keep your dog under observation for many hours.</li>
        </ul>

        <h2>Chocolate vs other toxic foods</h2>
        <p>Chocolate is one of several foods that do not belong near dogs. Grapes and raisins are a different but equally serious risk — see our guides to <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes</a> and our full <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods list</a>. If your dog is already vomiting, our <a href="/dog-health/dog-vomiting-causes/">dog vomiting guide</a> explains what is urgent.</p>
        <p>If the worst happens and the drive is to the emergency vet, a dog travels safer contained than loose in the car. A crash-tested crate anchored in the boot is the one gear purchase this page would actually endorse — see our <a href="/best/dog-crate/">best dog crate</a> guide for what "crash tested" should mean before you pay for it.</p>
        """,
        "faq": [
            ("Is chocolate bad for dogs?", "Yes. Chocolate contains theobromine, which dogs metabolise slowly, so it builds up and over-stimulates the heart and nervous system."),
            ("How much chocolate is toxic to a dog?", "It depends on the type and your dog's weight. Mild signs start around 20 mg of theobromine per kg of body weight; severe signs around 40–50 mg/kg. Dark, semisweet, baking, and cocoa powder are dangerous in small amounts."),
            ("Is one bar of chocolate dangerous for a dog?", "It depends on the bar and the dog. A standard 45 g milk chocolate bar sits just under the first-signs line for a 5 kg dog, but two and a half of them reach the cardiac range. The same 45 g of baking chocolate would put a 10 kg dog past the cardiac threshold. Read the cocoa percentage before the weight."),
            ("Is dark chocolate worse for dogs than milk chocolate?", "Yes — dark and baking chocolate carry far more theobromine per ounce than milk chocolate and are the most toxic."),
            ("What are the symptoms of chocolate poisoning in dogs?", "Restlessness, panting, a racing heart, vomiting, diarrhea, tremors, and in severe cases seizures. Signs can appear within a few hours."),
            ("What should I do if my dog ate chocolate?", "Call your vet or animal poison control with the type, amount, and your dog's weight as soon as possible. Do not try to induce vomiting at home."),
            ("How long do chocolate poisoning symptoms last in dogs?", "Theobromine lingers in a dog's system for 17–24 hours or more, so the vet may monitor your dog for many hours even after early treatment."),
            ("Can a little milk chocolate hurt a large dog?", "Often it causes only mild upset, but any amount of dark, semisweet, or baking chocolate is urgent, and small dogs are at risk even from milk chocolate."),
            ("Is white chocolate safe for dogs?", "It has almost no theobromine, but it is still high in fat and sugar and is not a treat we recommend giving dogs."),
        ],
        "related": ["foods-toxic-to-dogs", "dog-vomiting-causes", "can-dogs-eat-grapes"],
        "sources": [
            ("Pet Poison Helpline — Chocolate",
             "https://www.petpoisonhelpline.com/poison/chocolate/"),
            ("Merck Veterinary Manual — Chocolate Toxicosis in Animals",
             "https://www.merckvetmanual.com/toxicology/food-hazards/chocolate-toxicosis-in-animals"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
        ],
        "experts": [
            "The Veterinary Toxicology team at Pet Poison Helpline",
            "The veterinarians of the ASPCA Animal Poison Control Center",
        ],
        "disclaimer": "This article is general information, not veterinary advice. If your dog may have eaten chocolate, contact a veterinarian or emergency clinic right away.",
    },
    {
        "slug": "can-dogs-eat-avocado",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Avocado? The Persin Question, Answered",
        "url": "/dog-nutrition/can-dogs-eat-avocado/",
        "description": "Avocado contains persin, which is dangerous to birds and rabbits but far less so to dogs. The real risks are the stone, the fat content and the calories.",
        "lede": "Avocado is not the emergency for dogs that it is for birds. A small piece of flesh is unlikely to harm a dog — but the stone and the fat content are genuine problems.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Can dogs eat avocado? The honest answer is nuanced</h2>
        <p>You will find two opposite answers online, and both are half right. Avocado does contain persin, a fungicidal toxin that is genuinely dangerous to birds, rabbits and horses. Dogs are considerably more resistant to it — there is no documented fatal persin poisoning in dogs from eating avocado flesh, and veterinary poison resources generally rate the flesh as mild risk.</p>
        <p>That does not make avocado a good dog food. The reasons to keep it away are the stone, the fat and the calorie density, not the persin.</p>

        <h2>What persin actually does</h2>
        <p>Persin is concentrated in the leaves, bark, skin and stone, with much lower levels in the flesh. In susceptible species it causes myocardial damage — fluid around the heart, arrhythmia, death. In dogs the reported effects are gastrointestinal: vomiting, diarrhea, and occasionally abdominal discomfort.</p>
        <p>Dose matters and the species matters more. A dog that eats a slice of avocado is very unlikely to show anything. A dog that eats the skin and stone of a whole avocado may vomit. Neither scenario resembles what happens to a budgerigar, which can die from a small amount.</p>
        <div class="callout">The species difference is the part most articles skip. If you keep birds as well as dogs, avocado in the house is a genuine hazard — just not primarily to the dog.</div>

        <h2>The real risks, in order</h2>
        <p><strong>1. The stone.</strong> This is the actual danger and it has nothing to do with toxins. An avocado stone is exactly the size and firmness to lodge in a dog's oesophagus or intestine. Foreign-body surgery for an avocado stone is a well-recognised presentation, and it is expensive, invasive and sometimes fatal. A dog that swallows a stone needs a vet, not monitoring at home.</p>
        <p><strong>2. The fat.</strong> Avocado is roughly 15% fat — higher than most fruits by a wide margin. A sudden fat load is a pancreatitis trigger. A dog with a pancreatitis history should not have avocado at all.</p>
        <p><strong>3. The calories.</strong> Half a medium avocado is around 160 calories. For a 10 kg dog on 600 calories a day, that is a quarter of the daily energy in a food with no complete nutrition in it.</p>
        <p><strong>4. The skin and leaves.</strong> Higher persin, harder to digest, and the skin is a choking shape. Keep both away.</p>

        <h2>How much avocado, if any</h2>
        <table>
          <thead><tr><th>Dog size</th><th>Weight</th><th>Flesh only, if you must</th><th>Calories</th></tr></thead>
          <tbody>
            <tr><td>Toy</td><td>under 5 kg</td><td>A piece the size of a pea</td><td>~5</td></tr>
            <tr><td>Small</td><td>5–10 kg</td><td>A teaspoon</td><td>~10</td></tr>
            <tr><td>Medium</td><td>10–25 kg</td><td>A tablespoon</td><td>~25</td></tr>
            <tr><td>Large</td><td>25–40 kg</td><td>Two tablespoons</td><td>~50</td></tr>
            <tr><td>Giant</td><td>over 40 kg</td><td>Three tablespoons</td><td>~75</td></tr>
          </tbody>
        </table>
        <p>None of these are recommended amounts — they are the outer limit of what is unlikely to cause a problem. Avocado has no nutritional role in a dog's diet that cannot be filled by something safer and cheaper.</p>

        <h2>Why "avocado is toxic to dogs" became a rule</h2>
        <p>The claim spread from the bird and livestock literature, where persin toxicity is real and well documented, and from the fact that avocado is genuinely dangerous to rabbits, horses and cattle. It got transferred to dogs by association rather than by evidence.</p>
        <p>The practical result is a rule that is roughly correct for the wrong reason. Keeping avocado away from dogs is still sensible — because of the stone, the fat and the calories. It is just worth knowing which risk you are actually managing, because a dog that has eaten a slice of avocado does not need an emergency dash to the clinic.</p>

        <h2>Avocado products to avoid</h2>
        <table>
          <thead><tr><th>Product</th><th>Why not</th></tr></thead>
          <tbody>
            <tr><td>Guacamole</td><td>Usually contains onion, garlic, chilli, salt and lime — onion and garlic are the real toxins here</td></tr>
            <tr><td>Avocado oil</td><td>Pure fat, no benefit, pancreatitis risk</td></tr>
            <tr><td>Avocado with dressing</td><td>Salt, sugar, sometimes xylitol in low-fat dressings</td></tr>
            <tr><td>Avocado stone</td><td>Foreign-body obstruction risk — the most common serious avocado injury</td></tr>
          </tbody>
        </table>
        <p>Guacamole deserves emphasis. It is far more dangerous than plain avocado because of what goes into it, and it is exactly the thing left on a coffee table after a party. See <a href="/dog-nutrition/foods-toxic-to-dogs/">the toxic foods list</a> for the onion and garlic thresholds.</p>

        <h2>If your dog ate avocado</h2>
        <p><strong>Ate a slice of flesh:</strong> nothing. Watch for loose stool over the next day; most dogs show no reaction at all.</p>
        <p><strong>Ate the skin:</strong> likely mild vomiting or diarrhoea. Withhold food for a few hours, offer water, and call the vet if vomiting persists past 24 hours.</p>
        <p><strong>Ate the stone:</strong> call the vet. Do not wait for symptoms, and do not try to make the dog vomit — a stone coming back up can lodge in the oesophagus on the way. This is an imaging-and-possibly-surgery situation.</p>
        <p><strong>Ate guacamole:</strong> call the vet or a poison line, and read the recipe if you have it. The onion and garlic content is what matters, and it is impossible to judge from the bowl.</p>
        """,
        "faq": [
            ("Can dogs eat avocado?", "A small piece of flesh is unlikely to harm a dog — dogs are far more resistant to persin than birds or rabbits. It is still not recommended, because of the stone, the fat and the calories."),
            ("Is avocado toxic to dogs?", "Persin is the toxin, and it is concentrated in the leaves, skin and stone. In dogs it typically causes only mild stomach upset. The serious danger is the stone, which can obstruct the gut."),
            ("What happens if a dog eats an avocado stone?", "It can lodge in the oesophagus or intestine and requires veterinary imaging and possibly surgery. Call the vet immediately rather than waiting for symptoms."),
            ("Can dogs eat guacamole?", "No. Guacamole usually contains onion and garlic, both of which are toxic to dogs, plus salt and chilli."),
            ("Is avocado good for a dog's coat?", "The omega fatty acids are real, but a dog absorbs them far better from a formulated diet or a fish-oil supplement. Avocado brings too much fat and too many calories for that benefit."),
            ("Can dogs with pancreatitis eat avocado?", "No. Avocado is about 15% fat, and a sudden fat load is exactly what triggers pancreatitis."),
            ("How much avocado can a dog have?", "None is the recommended amount. If a small piece is eaten by accident, a medium dog is very unlikely to be affected."),
            ("Are avocado leaves dangerous to dogs?", "They contain the highest persin concentration of the plant and should never be within reach. Compost and fallen prunings count."),
        ],
        "related": ["can-dogs-eat-bananas", "can-dogs-eat-apples", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },

    # ---------------- Dog nutrition: can dogs eat X (batch 1, 2026-10-24) ----------------
    {
        "slug": "can-dogs-eat-blueberries",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Blueberries? Yes — A Tiny Antioxidant Boost",
        "url": "/dog-nutrition/can-dogs-eat-blueberries/",
        "description": "Blueberries are a safe, low-calorie dog treat rich in antioxidants and vitamin C. How many to offer, why they may help aging dogs, and how to serve them safely.",
        "lede": "Yes — blueberries are one of the safest, healthiest treats you can give a dog. They are low in calories and packed with antioxidants, and most dogs love the burst of sweetness.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Are blueberries good for dogs?</h2>
        <p>Blueberries are one of the safest sweet treats you can hand a dog. A cup has about 84 calories and almost no fat, but it carries vitamin C, vitamin K, fiber, and a heavy load of antioxidants — the pigments that give the berry its deep blue color. Those antioxidants are why blueberries show up in senior-dog diets: research in aging dogs has studied antioxidant-rich foods for supporting memory and learning as dogs get older, though the effect in your own dog is modest, not a cure.</p>

        <h2>Blueberry nutrition at a glance</h2>
        <p>For scale, here is what is in roughly one cup (about 148 g) of blueberries:</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount per cup</th></tr>
          <tr><td>Calories</td><td>~84 kcal</td></tr>
          <tr><td>Fiber</td><td>3.6 g</td></tr>
          <tr><td>Vitamin C</td><td>14 mg (about 16% of a person's daily value)</td></tr>
          <tr><td>Vitamin K</td><td>29 mcg (about 24% of a person's daily value)</td></tr>
          <tr><td>Sugar (natural)</td><td>~15 g</td></tr>
        </table>
        <p>These are human nutrition figures, but they show why a few berries are a light, low-fat reward rather than a calorie bomb.</p>

        <h2>The antioxidant claim, and what it actually means for dogs</h2>
        <p>Blueberries are sold to dog owners on the strength of their antioxidants. It is worth knowing what that claim can and cannot support, because the gap between the marketing and the evidence is wide.</p>
        <p>The pigments are real. Anthocyanins give the berry its colour and do act as antioxidants in a test tube. In a living dog, though, most of them never reach the bloodstream intact — they travel to the colon, where gut bacteria break them down into smaller metabolites. Those metabolites do have measurable activity, but the effect is modest and hard to separate from the effect of simply eating more fibre and fewer calories.</p>
        <p>Where the research is most interesting is ageing. Studies in older dogs have looked at antioxidant-rich diets and found small improvements in learning and memory tasks, which is why blueberries appear in senior-dog formulations. "Small" is the operative word. No bowl of berries reverses cognitive decline, and a dog fed a complete diet is not made meaningfully healthier by adding them.</p>
        <p>What blueberries <em>are</em> is a genuinely good treat: about 84 calories per cup, almost no fat, real fibre, and a sweetness that most dogs like. That is enough justification on its own.</p>
        <p>Two practical notes. Fresh and frozen berries are nutritionally equivalent — freezing preserves anthocyanins well, so the cheaper bag in the freezer aisle is a fine choice, and frozen berries make a good summer treat. <strong>Dried</strong> berries are a different product: the sugar concentrates roughly fourfold and the texture turns chewy and sticky. And on oxalate, blueberries sit in the middle range at roughly 18–27 mg per 100 g — trivial next to spinach at 750 mg, but worth counting if your dog has a history of calcium oxalate stones and eats them daily.</p>

        <h2>How many blueberries can a dog eat?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe amount</th></tr>
          <tr><td>Under 5 kg</td><td>2–3 berries, mashed</td></tr>
          <tr><td>5–15 kg</td><td>A small handful (5–8 berries)</td></tr>
          <tr><td>15–30 kg</td><td>Up to 10–15 berries</td></tr>
          <tr><td>30 kg and up</td><td>A generous handful, occasionally</td></tr>
        </table>

        <h2>How to serve them</h2>
        <ul>
          <li>Wash well to remove pesticide residue, then serve fresh or frozen.</li>
          <li>Mash or cut berries for small dogs and puppies — a whole berry can be a choking hazard for a dog that bolts food.</li>
          <li>Mix a few into meals, use them as training rewards, or freeze them for a cooling chew.</li>
          <li>Keep it to plain berries. Skip blueberry muffins, yogurt coatings, and anything sweetened — and never anything with xylitol.</li>
        </ul>
        <div class="callout">Frozen blueberries make a great summer treat, but count them toward the daily treat budget. A dog that gets a lot of treats still needs most calories from a complete dog food.</div>

        <h2>Can puppies eat blueberries?</h2>
        <p>Yes — a mashed berry or two is fine once a puppy is weaned and eating solid food. Their tiny tummies mean keep it to a bite, and watch for any loose stools.</p>

        <h2>Are there any risks?</h2>
        <p>Blueberries are not toxic, and serious reactions are rare. The real watch-items are choking in small dogs (solve by mashing) and the natural sugar, which means diabetic dogs should keep portions tiny and check with a vet. The bigger danger is the vehicle: baked goods, flavored snacks, and "sugar-free" products can carry fat, sugar, or xylitol, none of which belong in a dog's bowl.</p>

        <h2>What if my dog ate a whole pint?</h2>
        <p>A dog that raids a container of blueberries mostly risks a sugary belly ache — gas, loose stools, maybe a briefly upset stomach. That usually passes. Call a vet if there is repeated vomiting, lethargy, or if the berries came with something else (chocolate, xylitol sweetener). Unlike <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes and raisins</a>, blueberries are not a poisoning emergency.</p>

        <h2>Blueberries vs other fruit treats</h2>
        <p>Blueberries sit alongside <a href="/dog-nutrition/can-dogs-eat-bananas/">banana</a> and <a href="/dog-nutrition/can-dogs-eat-strawberries/">strawberries</a> as safe, low-calorie options, while <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes and raisins</a> must never be given because they are toxic. For the full list of what to avoid, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>. To keep treats in check, our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> explains the 10% rule.</p>
        """,
        "faq": [
            ("Can dogs eat blueberry skin?", "Yes — the skin is where most of the antioxidants are, and it is safe. Just wash the berries first."),
            ("Can puppies have blueberries?", "Yes, a mashed berry or two once weaned and on solid food; keep portions tiny and watch for loose stools."),
            ("How many blueberries can a dog eat?", "A few for small dogs, up to a generous handful for large dogs, and only as a treat below 10% of daily calories."),
            ("Are frozen blueberries OK for dogs?", "Yes — plain frozen berries are a safe cooling treat. Avoid anything sweetened or with xylitol."),
            ("Are blueberries good for senior dogs?", "They are rich in antioxidants that studies have linked to supporting aging dog cognition, though the effect is modest, not a treatment."),
            ("Can diabetic dogs eat blueberries?", "Small amounts may be fine, but the natural sugar adds up — check with your vet before making them a regular treat."),
            ("Can dogs eat blueberry muffins?", "No — muffins bring sugar, fat, and sometimes xylitol or grape products. Stick to plain berries."),
            ("What if my dog ate too many blueberries?", "Usually just a sugary stomach upset that passes. Call a vet for repeated vomiting or lethargy, or if other ingredients were involved."),
        ],
        "related": ["can-dogs-eat-strawberries", "can-dogs-eat-bananas", "foods-toxic-to-dogs"],
        "sources": [
            ("AKC — Fruits and Vegetables Dogs Can and Can't Eat",
             "https://www.akc.org/expert-advice/nutrition/fruits-vegetables-dogs-can-and-cant-eat/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-pumpkin",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Pumpkin? Yes — Plain, Cooked, and Helpful",
        "url": "/dog-nutrition/can-dogs-eat-pumpkin/",
        "description": "Plain pumpkin is a fiber-rich dog superfood vets recommend for diarrhea and constipation. Why pie filling is dangerous, and exactly how much to add to meals.",
        "lede": "Yes — plain cooked pumpkin (never the sugary pie filling) is one of the most useful foods to add to a dog's bowl. Its fiber helps firm up loose stool and ease mild constipation.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is pumpkin good for dogs?</h2>
        <p>Plain pumpkin is one of the few "people foods" vets routinely suggest for dogs. It is low in calories and rich in soluble fiber, which soaks up excess water in the gut (helping firm up loose stool) and adds gentle bulk (helping mild constipation). That two-way effect is why a spoonful of plain pumpkin is a common first step for a dog with a slightly off tummy — though it is a helper, not a cure for anything serious.</p>

        <h2>Pumpkin nutrition at a glance</h2>
        <p>For scale, here is what is in about one cup of cooked pumpkin (245 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount per cup</th></tr>
          <tr><td>Calories</td><td>~49 kcal</td></tr>
          <tr><td>Protein</td><td>1.8 g</td></tr>
          <tr><td>Fiber</td><td>2.7 g</td></tr>
          <tr><td>Vitamin A</td><td>About 245% of a person's daily value</td></tr>
          <tr><td>Potassium</td><td>Notable amount</td></tr>
        </table>
        <p>Vitamin A is the headline here — pumpkins are among the richest natural sources — but a balanced dog food already covers a dog's needs, so pumpkin is a topper, not a vitamin fix.</p>

        <h2>How much pumpkin for a dog?</h2>
        <p>Start small and build up. A useful daily amount mixed into meals:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Plain pumpkin per day</th></tr>
          <tr><td>Under 5 kg</td><td>1/2–1 teaspoon</td></tr>
          <tr><td>5–15 kg</td><td>1–2 teaspoons</td></tr>
          <tr><td>15–30 kg</td><td>1–2 tablespoons</td></tr>
          <tr><td>30 kg and up</td><td>2–3 tablespoons</td></tr>
        </table>
        <div class="callout">Too much fiber backfires — pile on the pumpkin and you can trade loose stool for gas, bloating, or the other extreme. A little goes a long way.</div>

        <h2>Does a spoonful of pumpkin actually do anything?</h2>
        <p>"A spoonful of pumpkin for an upset stomach" is one of the most repeated pieces of dog advice there is. It is worth doing the fibre arithmetic, because the standard dose is much smaller than the mechanism requires.</p>
        <p>Canned plain pumpkin carries roughly <strong>1.1 g of fibre per 100 g</strong>. A teaspoon holds about 5 g and a tablespoon about 15 g, which means:</p>
        <table>
          <thead><tr><th>Dose</th><th>Pumpkin weight</th><th>Fibre delivered</th></tr></thead>
          <tbody>
            <tr><td>1 teaspoon</td><td>~5 g</td><td>~0.05 g</td></tr>
            <tr><td>1 tablespoon</td><td>~15 g</td><td>~0.17 g</td></tr>
            <tr><td>1/4 cup</td><td>~60 g</td><td>~0.65 g</td></tr>
            <tr><td>1 cup</td><td>~245 g</td><td>~2.7 g</td></tr>
          </tbody>
        </table>
        <p>Now compare with what a dog actually needs for fibre to change stool consistency. A 10 kg dog eating around 250 g of dry matter a day sits at a typical fibre intake of 5 to 12 g. A tablespoon of pumpkin adds <strong>0.17 g</strong> — between one and three percent of the daily total.</p>
        <p>That is the honest problem with the folk remedy: the recommended dose is roughly an order of magnitude too small to work through fibre alone. Which does not mean it does nothing. Pumpkin is 90% water, and adding water to the gut does help soften stool. It is bland and highly palatable, so it gets eaten when a sick dog will not eat much else. And a small amount of soluble fibre can still bind a little excess fluid in a mildly loose stool.</p>
        <p>The practical conclusion is to stop treating a teaspoon as a treatment and start treating it as food. If you want pumpkin to do a fibre job, the dose has to be in the quarter-cup range for a medium dog — introduced gradually, and cleared with a vet first if the dog is genuinely unwell. If you want it as a palatable topper and a bit of extra water, a spoonful is exactly right.</p>
        <p>One thing it is not: a fix for diarrhoea that has lasted more than a day, contains blood, or comes with vomiting and lethargy. Those need a diagnosis, not a vegetable.</p>

        <h2>Plain pumpkin vs pumpkin pie filling</h2>
        <div class="callout warn">Never use pumpkin pie filling. It is sweetened and spiced, and the spice mix often includes nutmeg, which contains myristicin and is toxic to dogs. Only ever use 100% plain pumpkin with nothing added.</div>
        <ul>
          <li>Buy canned "100% pumpkin" (not "pumpkin pie mix") and read the label — the only ingredient should be pumpkin.</li>
          <li>Or cook fresh pumpkin plain: peel, remove seeds and stringy bits, steam or bake with no salt, sugar, or butter.</li>
        </ul>

        <h2>Canned or fresh?</h2>
        <p>Both are fine as long as they are plain. Canned 100% pumpkin is convenient and consistent; fresh cooked pumpkin works too. The deciding factor is the label — if it lists sugar, spices, or "pie," it stays in the human pantry.</p>

        <h2>How to serve it</h2>
        <ul>
          <li>Stir the measured amount into your dog's regular food.</li>
          <li>Introduce gradually over a few days so the gut adjusts.</li>
          <li>For a constipated dog, the same small amount helps add bulk — but if there is no stool for more than a day or two, or any vomiting, see a vet.</li>
        </ul>

        <h2>What about pumpkin seeds?</h2>
        <p>Plain, roasted, unsalted pumpkin seeds are not toxic and some owners feed a few ground-up seeds. They contain compounds studied for gently loosening some intestinal parasites, but that is not a substitute for proper veterinary deworming. Keep seeds plain — no salt, no oil, no spice — and only a small sprinkle.</p>

        <h2>Can puppies eat pumpkin?</h2>
        <p>Yes, a tiny amount of plain pumpkin once a puppy is weaned and eating solid food can help with mild tummy upset. Keep portions very small and watch the stool.</p>

        <h2>What if my dog ate pumpkin pie filling?</h2>
        <p>A small lick is unlikely to cause more than a stomach upset, but pie filling's nutmeg is the concern. A large amount, or any signs like disorientation, rapid heartbeat, tremors, or vomiting, means call a vet or poison control. Plain pumpkin itself is the safe choice; the spiced version is the risk.</p>

        <h2>When pumpkin isn't enough</h2>
        <p>Pumpkin is for mild, short-lived gut wobbles. Persistent diarrhea, blood in stool, repeated vomiting, lethargy, or a painful belly are not "add pumpkin" situations — they need a veterinarian. If your dog is already vomiting, our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> explains what is urgent. For the broader picture of safe and unsafe foods, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods list</a>.</p>
        """,
        "faq": [
            ("Can dogs eat canned pumpkin?", "Yes — as long as it is 100% plain pumpkin with no added sugar or spices. Avoid pumpkin pie filling."),
            ("Is pumpkin pie filling safe for dogs?", "No — it is sweetened and spiced, and the nutmeg it often contains is toxic to dogs."),
            ("How much pumpkin for dog diarrhea?", "A small daily amount (1/2 tsp for tiny dogs up to 2–3 tbsp for large) can help firm stool, but see a vet if diarrhea persists beyond a day or two."),
            ("Can pumpkin help a constipated dog?", "Yes — its fiber adds bulk, but introduce it gradually and consult a vet if there is no stool for more than a day or two."),
            ("Can puppies eat pumpkin?", "Yes, a tiny amount of plain pumpkin once weaned; keep portions very small and watch the stool."),
            ("Are pumpkin seeds OK for dogs?", "Plain, roasted, unsalted seeds are not toxic in small amounts, but they are not a replacement for veterinary deworming."),
            ("How often can I give my dog pumpkin?", "Small amounts can be added daily as a topper, but keep total treats under about 10% of daily calories."),
            ("Can diabetic dogs eat pumpkin?", "In moderation it can fit a diabetic plan because it is low in calories, but confirm portions with your vet."),
        ],
        "related": ["foods-toxic-to-dogs", "can-dogs-eat-chicken", "how-much-to-feed-my-dog"],
        "sources": [
            ("AKC — Fruits and Vegetables Dogs Can and Can't Eat",
             "https://www.akc.org/expert-advice/nutrition/fruits-vegetables-dogs-can-and-cant-eat/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    # ---------------- Dog nutrition: can dogs eat X (batch 2, 2026-10-24) ----------------
    {
        "slug": "can-dogs-eat-sweet-potato",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Sweet Potato? Yes — Cooked, Plain",
        "url": "/dog-nutrition/can-dogs-eat-sweet-potato/",
        "description": "Can dogs eat sweet potato? Yes — cooked, plain, and packed with fiber and vitamin A. Why you should skip the skin and spices, and how much to feed by weight.",
        "lede": "Yes — plain cooked sweet potato is one of the better carbohydrate treats you can share. It is packed with fiber and vitamin A, but only once it is cooked and freed of skin, salt, and spices.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is sweet potato good for dogs?</h2>
        <p>Plain cooked sweet potato is a genuinely useful carb to share. A serving brings beta-carotene (the plant form of vitamin A), fiber, vitamin C, vitamin B6, and potassium, with almost no fat. That nutrient mix is why sweet potato shows up as the carbohydrate in many sensitive-stomach and limited-ingredient dog foods. It is a step up from plain white potato in nutritional density — though, like any carb, it belongs in the treat budget, not as a free-for-all.</p>

        <h2>Sweet potato nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one cup of cooked, mashed sweet potato (about 200 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount per cup</th></tr>
          <tr><td>Calories</td><td>~180 kcal</td></tr>
          <tr><td>Fiber</td><td>6.6 g</td></tr>
          <tr><td>Vitamin A</td><td>About 214% of a person's daily value</td></tr>
          <tr><td>Vitamin C</td><td>~24% of a person's daily value</td></tr>
          <tr><td>Potassium</td><td>Notable amount</td></tr>
        </table>
        <p>Vitamin A is the headline — sweet potato is one of the richest natural sources — but a balanced dog food already covers a dog's needs, so think of sweet potato as a topper, not a vitamin fix.</p>

        <h2>How much sweet potato for a dog?</h2>
        <p>Sweet potato is more calorie-dense than people expect, so keep it occasional. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe amount (cooked)</th></tr>
          <tr><td>Under 5 kg</td><td>1–2 teaspoons mashed</td></tr>
          <tr><td>5–15 kg</td><td>1–2 tablespoons</td></tr>
          <tr><td>15–30 kg</td><td>2–3 tablespoons</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/4 cup, occasionally</td></tr>
        </table>
        <div class="callout">Sweet potato is not a low-calorie treat despite the "vegetable" label — a cup is around 180 calories. Count it toward the daily treat budget so it does not crowd out balanced food.</div>

        <h2>Baked, boiled, or cooled: the glycaemic difference</h2>
        <p>Sweet potato is usually discussed in terms of vitamins. For most dogs that is the wrong axis — the more consequential number is how fast it raises blood sugar, and that number is not fixed. It depends almost entirely on how you cook it.</p>
        <table>
          <thead><tr><th>Preparation</th><th>Glycaemic index (human data)</th><th>Why</th></tr></thead>
          <tbody>
            <tr><td>Baked / roasted</td><td>~94 — high</td><td>Heat breaks starch down into faster-digesting fragments and drives off water</td></tr>
            <tr><td>Steamed</td><td>~76 — high</td><td>Less water loss than baking, but starch still gelatinises</td></tr>
            <tr><td>Boiled</td><td>~63 — medium</td><td>Water dilutes and some starch leaches out</td></tr>
            <tr><td>Boiled, then chilled</td><td>Lower still</td><td>Retrograded starch resists digestion — some of it behaves like fibre</td></tr>
          </tbody>
        </table>
        <p>Two honest caveats. There is no published glycaemic index table for sweet potato measured in dogs — these are human values, and they indicate direction rather than an exact canine number. What transfers is the mechanism: gelatinised starch digests faster, and cooling reverses part of that.</p>
        <p>Why it matters: for a lean, active dog eating a balanced diet, none of this changes anything. For a dog that is overweight, insulin-resistant, or diabetic, the difference between a roasted chunk at GI 94 and a boiled, chilled one at 63 is the difference between a spike and a slope. If your dog falls into that group, <strong>boil it, cool it in the fridge, and serve it cold or lightly warmed</strong> — and ask your vet how it fits into the daily carb allowance, because sweet potato counts as carbohydrate, not as a vegetable treat.</p>
        <p>One related habit worth dropping: sweet potato jerky and "natural" chews. These are dehydrated, which concentrates the sugar and starch per gram, and some are coated in molasses or honey. A dried sweet potato slice is closer to candy than to the vegetable.</p>

        <h2>How to serve it</h2>
        <ul>
          <li>Steam or bake plain, with no salt, butter, oil, or spices.</li>
          <li>Mash it or cut it into small soft cubes for easy eating.</li>
          <li>If keeping the skin on, scrub it very well; many owners simply peel it to be safe.</li>
          <li>Skip sweet potato fries, sweet potato pie, and candied yams — the oil, sugar, and spices are the problem, not the vegetable.</li>
        </ul>

        <h2>Never give raw sweet potato</h2>
        <p>Raw sweet potato is hard to digest and a choking and blockage hazard, especially for a dog that gulps food. It must be fully cooked before it reaches the bowl.</p>

        <h2>Can puppies eat sweet potato?</h2>
        <p>Yes — a small amount of plain cooked sweet potato is fine once a puppy is weaned and eating solid food. Their smaller digestive systems mean keep it to a spoonful and watch the stool.</p>

        <h2>Sweet potato vs white potato</h2>
        <p>Both are safe once cooked, but they are not equal. Sweet potato wins on fiber and vitamin A. White potato must be cooked too — raw or green potatoes contain solanine, a compound that is toxic to dogs, so never offer those. For the full rundown of what to avoid, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods list</a>. If you want a gentle gut soother instead, <a href="/dog-nutrition/can-dogs-eat-pumpkin/">plain pumpkin</a> does a similar job with even less risk.</p>

        <h2>Are there risks?</h2>
        <p>Sweet potato is healthy for most dogs, but three watch-items apply: the natural sugar means diabetic dogs should keep portions tiny and check with a vet; the carb load means overweight or pancreatitis-prone dogs should limit it; and the high fiber means a large serving in one sitting can cause gas or diarrhea. The leafy tops and vines should not be fed.</p>

        <h2>What if my dog ate too much?</h2>
        <p>A dog that overloads on sweet potato mostly risks gas, bloating, and loose stools from the fiber and starch — usually mild and self-limiting with water and a bland next meal. Call a vet if there is repeated vomiting, a painful swollen belly, no stool, or signs of pancreatitis (hunched posture, appetite loss). To keep treats in check, our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> explains the 10% rule.</p>
        """,
        "faq": [
            ("Can dogs eat sweet potato skin?", "Scrubbed and fully cooked skin is not toxic, but it is harder to digest — many owners peel it. The key is that the sweet potato is cooked, never raw."),
            ("Can dogs eat raw sweet potato?", "No — raw sweet potato is hard to digest and a choking or blockage risk. Always cook it first."),
            ("How much sweet potato can a dog eat?", "A teaspoon or two for small dogs up to about 1/4 cup for large dogs, only as an occasional treat below 10% of daily calories."),
            ("Is sweet potato good for diabetic dogs?", "It is naturally high in sugar, so portions should be tiny and cleared with your vet before it becomes a regular treat."),
            ("Can puppies eat sweet potato?", "Yes, a small amount of plain cooked sweet potato once weaned; keep portions tiny and watch for loose stools."),
            ("Is sweet potato or white potato better for dogs?", "Sweet potato is more nutritious (more fiber and vitamin A). White potato must be cooked too, because raw or green potato contains solanine, which is toxic."),
            ("Can dogs eat sweet potato fries?", "No — frying adds fat and the salt and spices are unnecessary. Only plain cooked sweet potato belongs in the bowl."),
            ("What if my dog ate too much sweet potato?", "Usually just gas and diarrhea that pass. Call a vet for repeated vomiting, a painful belly, no stool, or signs of pancreatitis."),
        ],
        "related": ["can-dogs-eat-pumpkin", "can-dogs-eat-chicken", "how-much-to-feed-my-dog"],
        "sources": [
            ("AKC — Fruits and Vegetables Dogs Can and Can't Eat",
             "https://www.akc.org/expert-advice/nutrition/fruits-vegetables-dogs-can-and-cant-eat/"),
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-rice",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Rice? Yes — Plain White Rice for Upset Tummies",
        "url": "/dog-nutrition/can-dogs-eat-rice/",
        "description": "Plain white rice is the classic bland meal for a dog with an upset tummy. Why unseasoned matters, how it pairs with chicken, and how much is safe. Stick to plain.",
        "lede": "Yes — plain cooked white rice is one of the safest, most digestible foods for dogs, and it is the backbone of the standard bland diet vets recommend for mild tummy upset.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is rice good for dogs?</h2>
        <p>Plain white rice is about as gentle as food gets. It is low in fiber and fat and easy to digest, which is exactly why vets point to boiled white rice with plain boiled chicken as the standard bland diet for a dog with mild diarrhea or a sensitive stomach. It is not a nutrient powerhouse, but it gives a recovering gut an easy source of energy while things settle.</p>

        <h2>White rice vs brown rice</h2>
        <p>White rice is lower in fiber and the easier choice during active tummy trouble. Brown rice keeps more fiber and nutrients, so it can suit a healthy dog as an everyday carb — but that extra fiber can be too much for a gut that is already upset. Rule of thumb: white rice for an upset stomach, brown rice for a healthy dog's regular meals.</p>

        <h2>Rice nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one cup of cooked white rice (about 158 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount per cup</th></tr>
          <tr><td>Calories</td><td>~205 kcal</td></tr>
          <tr><td>Fat</td><td>0.4 g</td></tr>
          <tr><td>Carbohydrate</td><td>~45 g</td></tr>
          <tr><td>Fiber</td><td>0.6 g</td></tr>
          <tr><td>Protein</td><td>~4 g</td></tr>
        </table>
        <p>Low fat and low fiber are the features that make it a gut soother — not a nutrition supplement.</p>

        <h2>How much rice for a dog?</h2>
        <p>As a bland meal, a useful amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Plain cooked rice</th></tr>
          <tr><td>Under 5 kg</td><td>1–2 tablespoons</td></tr>
          <tr><td>5–15 kg</td><td>1/4–1/3 cup</td></tr>
          <tr><td>15–30 kg</td><td>1/2 cup</td></tr>
          <tr><td>30 kg and up</td><td>1/2–1 cup, per vet guidance</td></tr>
        </table>
        <div class="callout">Rice alone is not a complete diet. It is a short-term soother or a small part of balanced meals — a dog cannot live on plain rice long term.</div>

        <h2>How to serve it</h2>
        <ul>
          <li>Boil plain with no salt, oil, butter, or seasoning.</li>
          <li>For an upset stomach, mix with <a href="/dog-nutrition/can-dogs-eat-chicken/">plain boiled chicken</a> (no skin, no bones, no seasoning) — the classic bland combo.</li>
          <li>Let it cool before serving.</li>
        </ul>

        <h2>The real danger: table scraps and seasonings</h2>
        <div class="callout warn">Never feed a dog seasoned or leftover rice. Human rice often contains onion or garlic — both are toxic to dogs and can damage red blood cells — plus salt and oil a dog does not need. Only plain, unseasoned rice is safe.</div>

        <h2>Can puppies eat rice?</h2>
        <p>Yes — plain white rice is a common, easily digested bland meal for puppies with mild tummy upset. Keep portions small for their size.</p>

        <h2>Are there risks?</h2>
        <p>Plain rice is low-risk, but a few points matter: white rice spikes blood sugar quickly, so diabetic dogs need smaller portions (a vet may prefer brown rice or a different carb); long-term rice-only feeding is nutritionally incomplete; and any rice with onion, garlic, salt, or oil is off the menu. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>

        <h2>When rice isn't enough</h2>
        <p>Rice is for short-lived, mild gut wobbles. Persistent vomiting or diarrhea, blood in stool, lethargy, or a painful belly are not "feed more rice" situations — they need a veterinarian. If your dog is already vomiting, our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> explains what is urgent, and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat white rice every day?", "Short-term, as a bland diet, yes. Long term, rice alone is not complete — most calories should come from balanced dog food."),
            ("Is brown rice better than white rice for dogs?", "Brown rice has more fiber and nutrients but is harder to digest; white rice is the better choice for an upset stomach, brown for a healthy dog's regular meals."),
            ("Can dogs eat rice with chicken?", "Yes — plain boiled chicken with plain white rice is the standard bland meal vets recommend for mild tummy upset."),
            ("Can dogs eat fried rice or leftovers?", "No — leftover rice often contains onion, garlic, salt, or oil, and onion and garlic are toxic to dogs. Only plain unseasoned rice is safe."),
            ("How much rice for a dog with diarrhea?", "Small amounts of plain white rice with boiled chicken can help, but see a vet if diarrhea lasts more than a day or two."),
            ("Can puppies eat rice?", "Yes — plain white rice is a gentle, easily digested bland meal for puppies with mild stomach upset."),
            ("Can diabetic dogs eat rice?", "White rice raises blood sugar quickly, so portions should be small and cleared with your vet, who may suggest brown rice or another carb."),
            ("Can dogs eat plain rice cakes?", "A plain, unsalted rice cake is not toxic and can be an occasional low-fat chew, but it adds little nutrition — keep it rare and unseasoned."),
        ],
        "related": ["can-dogs-eat-chicken", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-cucumber",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Cucumber? Yes — a Low-Calorie Crunch",
        "url": "/dog-nutrition/can-dogs-eat-cucumber/",
        "description": "Cucumber is a safe, low-calorie, hydrating crunch that most dogs love. Peel it first, skip the pickles, and learn exactly how much to feed by body weight.",
        "lede": "Yes — cucumber is a safe, crunchy, near-zero-calorie treat that is mostly water, so it is a great low-fat option for dogs, including those watching their weight. Peel it, and skip the pickles.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is cucumber good for dogs?</h2>
        <p>Cucumber is about 96% water and very low in calories — roughly 8 calories in a half-cup of slices. That makes it one of the lightest treats you can offer, especially useful for overweight dogs or as a cooling snack on a warm day. It brings a little vitamin K, vitamin C, and potassium, but the real selling point is hydration and crunch with almost no fat or sugar.</p>

        <h2>Which part of the cucumber can a dog eat?</h2>
        <p>The flesh is the safe part. A few cautions on the rest:</p>
        <ul>
          <li><b>Peel:</b> the skin is where pesticide residue concentrates, and it can be a choking or gut irritant for small dogs. Peel it, especially if the cucumber is not organic.</li>
          <li><b>Seeds:</b> a few seeds are harmless, but they add bulk and can upset a sensitive stomach, so scoop them out for toy breeds.</li>
          <li><b>Flesh:</b> the safe, hydrating part — slice thin or into small cubes.</li>
        </ul>
        <div class="callout">Wash the whole cucumber before cutting, even though you peel it — dogs lick the cut surface, so surface dirt and wax matter.</div>

        <h2>If the cucumber tastes bitter, do not share it</h2>
        <p>There is one cucumber hazard that never appears on a supermarket label, because supermarket cucumbers almost never have it: <strong>bitterness</strong>.</p>
        <p>The compound behind it is cucurbitacin, a natural defence chemical the plant produces against insects. In wild cucurbits it is concentrated enough to be genuinely unpleasant; commercial cucumber varieties have been bred for decades to carry almost none. The trouble comes from the exceptions — home-grown seed saved from an unusual plant, a volunteer vine that crossed with an ornamental gourd, or a cucumber grown through a hot dry spell, which raises cucurbitacin as a stress response.</p>
        <p>Where it sits matters. Cucurbitacin concentrates at the <strong>stem end</strong> — the first centimetre or two — and in the skin, which is exactly the part people trim and hand over. It is also a natural laxative: in people, a bitter cucumber produces cramping and diarrhoea; in dogs, the same effect arrives faster because of body weight.</p>
        <p>The test takes one second and costs nothing. <strong>Bite the stem end yourself.</strong> If it is clean and mild, the cucumber is fine to share. If it is sharply bitter — the kind that makes you pull a face — cut off the whole stem end, peel it fully, and if the flesh itself is still bitter, throw it out rather than feeding it to the dog.</p>
        <p>Two smaller points on the outside of the fruit. Commercial cucumbers are often <strong>waxed</strong> to slow water loss, and the wax is not meant to be eaten by anyone. Peeling removes it along with the pesticide residue. And wash the fruit before you cut it, even if you plan to peel: the knife drags surface contamination through the flesh as it goes.</p>

        <h2>Cucumber nutrition at a glance</h2>
        <p>For scale, here is roughly what is in half a cup of sliced cucumber (about 52 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~8 kcal</td></tr>
          <tr><td>Water</td><td>~96%</td></tr>
          <tr><td>Carbohydrate</td><td>~1.9 g</td></tr>
          <tr><td>Fiber</td><td>~0.3 g</td></tr>
          <tr><td>Vitamin K</td><td>small amount</td></tr>
          <tr><td>Vitamin C</td><td>small amount</td></tr>
        </table>
        <p>Low calorie and high water are the features that make it a diet-friendly crunch, not a nutrition supplement.</p>

        <h2>How much cucumber is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe treat amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>2–3 thin slices (about 1 tbsp diced)</td></tr>
          <tr><td>5–15 kg</td><td>A small handful of slices (2–3 tbsp)</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/4 cup sliced</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2 cup sliced, occasionally</td></tr>
        </table>

        <h2>How to serve it</h2>
        <ul>
          <li>Peel, then slice thin or cut into small cubes.</li>
          <li>Remove seeds for very small dogs.</li>
          <li>For a cooling chew, freeze thin slices — a safe summer ice treat.</li>
          <li>Offer plain. No salt, oil, dressing, or dip.</li>
        </ul>

        <h2>Can puppies eat cucumber?</h2>
        <p>Yes, in small amounts once they are weaned and eating solid food. Puppies have smaller tummies, so keep it to a slice or two and watch for loose stools.</p>

        <h2>The real danger: pickles and seasonings</h2>
        <div class="callout warn">Never feed a dog pickles, cucumber salad, or seasoned cucumber. Pickles are loaded with salt and often contain garlic or onion — both toxic to dogs — plus vinegar and spices a dog does not need. Only plain, unseasoned cucumber is safe.</div>

        <h2>What if my dog ate a pickle?</h2>
        <p>A small bite of a plain dill pickle is unlikely to be dangerous beyond extra salt, but if it contained garlic or onion, or the dog ate a lot, call your vet or a poison helpline. Watch for vomiting, diarrhea, lethargy, or excessive thirst. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>

        <h2>Cucumber vs other crunchy treats</h2>
        <p>Cucumber is a lighter choice than many fruits. <a href="/dog-nutrition/can-dogs-eat-watermelon/">Watermelon</a> is another safe, hydrating option (flesh only), while <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes and raisins</a> must never be given because they are toxic. Keep treats small and see our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> for portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat cucumber skin?", "It is safest to peel it — the skin holds pesticide residue and can irritate a small dog's gut. Peel, especially if not organic."),
            ("Is cucumber good for overweight dogs?", "Yes — at about 8 calories per half-cup, it is one of the lightest treats you can give a dog watching its weight."),
            ("Can dogs eat pickles?", "No — pickles are high in salt and often contain garlic or onion, both toxic to dogs. Only plain cucumber is safe."),
            ("Can puppies eat cucumber?", "Yes, a slice or two once weaned and on solid food — peeled, seeded for tiny breeds, and watch for loose stools."),
            ("How much cucumber can a dog eat?", "Keep treats under about 10% of daily calories: a few slices for a small dog, up to half a cup for a large one, and only occasionally."),
            ("Can dogs eat frozen cucumber?", "Yes — plain frozen thin slices are a safe cooling summer snack. Never add salt, sugar, or syrup."),
            ("Can dogs eat cucumber seeds?", "A few seeds are harmless, but scoop them out for toy breeds to avoid an upset stomach."),
            ("What if my dog ate a pickle?", "A small plain dill bite is usually just extra salt; if it had garlic or onion, or the dog ate a lot, call your vet and watch for vomiting or lethargy."),
        ],
        "related": ["can-dogs-eat-watermelon", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-broccoli",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Broccoli? Yes — Under 10% of Daily Calories",
        "url": "/dog-nutrition/can-dogs-eat-broccoli/",
        "description": "Broccoli is a safe, nutrient-rich vegetable for dogs, but only in small amounts. Why too much can upset the gut, and how to serve it plain and cooked.",
        "lede": "Yes — broccoli is safe and genuinely healthy for dogs in small amounts. The catch is that too much can irritate the stomach and, in large doses, affect the thyroid, so portion control is the whole game.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is broccoli safe for dogs?</h2>
        <p>Both the florets and the stalk are non-toxic and packed with good things — vitamin C, vitamin K, fiber, and antioxidants. The issue is quantity. Broccoli contains isothiocyanates, compounds that in large amounts can cause mild to severe gastric irritation in dogs. The widely cited rule of thumb is that broccoli (and any treat) should make up no more than about 10% of daily calories, and some sources note the isothiocyanate risk rises sharply above that.</p>

        <h2>Broccoli nutrition at a glance</h2>
        <p>For scale, here is roughly what is in half a cup of chopped broccoli (about 45 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~15 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~3 g</td></tr>
          <tr><td>Fiber</td><td>~1.5 g</td></tr>
          <tr><td>Vitamin C</td><td>good source</td></tr>
          <tr><td>Vitamin K</td><td>good source</td></tr>
          <tr><td>Protein</td><td>~1.5 g</td></tr>
        </table>
        <p>Low calorie and high in vitamins — a genuinely healthy bite when the portion is small.</p>

        <h2>Gas and smell are two different problems</h2>
        <p>Most pages blame broccoli gas on isothiocyanates. That is the wrong culprit, and getting it right tells you what actually helps.</p>
        <p><strong>The volume of gas comes from fibre, not from isothiocyanates.</strong> Broccoli carries fermentable fibre that dogs cannot break down in the small intestine. It travels to the colon, where bacteria ferment it and release gas — the same process that happens with any high-fibre food. Broccoli is not even a heavy hitter here: its raffinose content is roughly ten times lower than that of cooked beans.</p>
        <p><strong>The smell comes from sulphur.</strong> Cruciferous vegetables contain glucosinolates, which break down into volatile sulphur compounds when the plant's cells are damaged — by chopping, chewing, or cooking. That is why broccoli produces a small amount of unusually pungent gas rather than a large amount of ordinary gas. Owners notice the smell and assume the volume, and the two get blamed on the same molecule.</p>
        <p>What actually reduces both: cook it, and pour the water away. Glucosinolate breakdown products are volatile and partly water-soluble, so blanching and discarding the liquid removes some of the sulphur load. Serving it raw and chopped releases more of the same compounds in the bowl.</p>
        <p>On the thyroid question, the honest answer is that the risk is real in principle but remote in practice. Isothiocyanates can interfere with iodine uptake, but the effect requires a large, sustained intake against a background of iodine deficiency. A few florets a week in an otherwise balanced diet does not approach that. If your dog is on a homemade diet without added iodine, or has diagnosed thyroid disease, treat broccoli as a once-in-a-while food and mention it to your vet.</p>

        <h2>How much broccoli is safe?</h2>
        <p>Keep broccoli to about 10% of daily calories or less. A practical portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe broccoli amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1–2 small florets (about 1 tbsp chopped)</td></tr>
          <tr><td>5–15 kg</td><td>A few small florets (1–2 tbsp)</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/4 cup chopped</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2 cup chopped, occasionally</td></tr>
        </table>
        <div class="callout">The 10% rule is the line. Push much beyond it and the isothiocyanates can cause drooling, gas, and an upset stomach — and very large amounts are a real concern for the thyroid.</div>

        <h2>Raw vs cooked</h2>
        <p>Both work. Lightly steamed broccoli is easier to digest and softer on the gut; raw florets give a satisfying crunch but are tougher to break down. Either way, cut into small pieces so a dog cannot choke, especially on the stalk.</p>

        <h2>How to serve it</h2>
        <ul>
          <li>Plain, with no butter, oil, salt, cheese sauce, or seasoning.</li>
          <li>Steam or boil briefly, or offer raw florets in small pieces.</li>
          <li>Chop the stalk fine — it is the most common choking hazard.</li>
          <li>Let it cool before serving.</li>
        </ul>

        <h2>Can puppies eat broccoli?</h2>
        <p>Yes, in tiny amounts once weaned and on solid food. Puppies have sensitive tummies, so a floret or two and watch for gas or loose stools.</p>

        <h2>What to avoid</h2>
        <div class="callout warn">Never serve broccoli with garlic, onion, butter, or cheese sauce — garlic and onion are toxic to dogs, and the fats add needless calories and gut risk. Only plain broccoli is safe. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</div>

        <h2>When broccoli isn't enough</h2>
        <p>Broccoli is a small, healthy extra — not a meal and not a fix for a sick dog. Persistent vomiting or diarrhea, lethargy, or a painful belly need a veterinarian, not more vegetables. Our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> explains what is urgent, and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat broccoli raw or cooked?", "Both are safe. Lightly steamed is easier to digest; raw florets are a safe crunch. Cut small to avoid choking."),
            ("Why is too much broccoli bad for dogs?", "Large amounts of isothiocyanates in broccoli can irritate the gut and, in big doses, affect the thyroid, so keep it under about 10% of daily calories."),
            ("Can dogs eat broccoli stalks?", "Yes, but chop them finely — the stalk is the main choking hazard. The florets are the easiest part to serve."),
            ("Can puppies eat broccoli?", "Yes, a floret or two once weaned and on solid food — watch for gas or loose stools."),
            ("How much broccoli can a dog eat?", "Keep it to about 10% of daily calories: a couple of small florets for a small dog, up to half a cup chopped for a large one."),
            ("Can dogs eat broccoli with cheese or butter?", "No — cheese sauce and butter add fat a dog does not need, and never add garlic or onion, which are toxic. Only plain broccoli is safe."),
            ("Is broccoli good for overweight dogs?", "Yes — at about 15 calories per half-cup and high in fiber, it is a filling, low-calorie treat in small amounts."),
            ("What if my dog ate a lot of broccoli?", "Mild cases cause gas and an upset stomach that pass. Call a vet for repeated vomiting, lethargy, or if a large amount was eaten, since very high doses concern the thyroid."),
        ],
        "related": ["foods-toxic-to-dogs", "how-much-to-feed-my-dog", "can-dogs-eat-carrots"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-green-beans",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Green Beans? Yes — a Low-Cal Diet Staple",
        "url": "/dog-nutrition/can-dogs-eat-green-beans/",
        "description": "Green beans are a safe, low-calorie, high-fiber snack dogs can eat raw or cooked. Why to skip the butter and canned versions, and how much to feed by weight.",
        "lede": "Yes — plain green beans are a safe, low-calorie, high-fiber snack dogs can eat raw or cooked. They are a common diet food for overweight dogs, as long as they stay plain.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Are green beans good for dogs?</h2>
        <p>Plain green beans are about as healthy a treat as it gets: roughly 31 calories per cooked cup, with fiber, vitamin C, vitamin K, and manganese, and almost no fat. That makes them a go-to snack for dogs on a weight-management plan — many vets suggest them as a low-calorie swap for biscuits. The beans themselves are non-toxic; the problems come only from how they are prepared.</p>

        <h2>Raw vs cooked</h2>
        <p>Both raw and cooked are safe, but a whole raw green bean is a choking hazard, especially for small dogs that gulp food. Snap or cut them into bite-size pieces, and light steaming makes them easier to digest. Avoid frozen-for-cooking beans with added sauce.</p>
        <div class="callout">Cut beans to match your dog's mouth. A full-length raw bean is the classic "went down the wrong way" item in the ER — short pieces only.</div>

        <h2>Green bean nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one cup of cooked green beans (about 125 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~31 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~7 g</td></tr>
          <tr><td>Fiber</td><td>~3.6 g</td></tr>
          <tr><td>Vitamin C</td><td>good source</td></tr>
          <tr><td>Vitamin K</td><td>good source</td></tr>
          <tr><td>Protein</td><td>~1.8 g</td></tr>
        </table>
        <p>Low calorie and high fiber are what make them a filling, diet-friendly bite.</p>

        <h2>The weight-loss maths: what a green bean actually replaces</h2>
        <p>"Use green beans as a diet treat" is standard advice. Whether it works depends on what they replace, and the arithmetic is easy enough to do at home.</p>
        <p>A cup of cooked green beans weighs about 125 g and carries around 31 kcal. A typical medium dog biscuit is 30–40 kcal. So the swap is not marginal — it is roughly a tenfold cut per treat:</p>
        <table>
          <thead><tr><th>Treat</th><th>Calories</th><th>Compared with 1/4 cup green beans (8 kcal)</th></tr></thead>
          <tbody>
            <tr><td>Medium biscuit</td><td>30–40 kcal</td><td>4–5 times more</td></tr>
            <tr><td>Dental chew (medium)</td><td>60–100 kcal</td><td>8–12 times more</td></tr>
            <tr><td>Small piece of cheese</td><td>50 kcal</td><td>6 times more</td></tr>
            <tr><td>1/4 cup cooked green beans</td><td>~8 kcal</td><td>—</td></tr>
          </tbody>
        </table>
        <p>For a 10 kg dog eating roughly 650 kcal a day, the entire treat allowance is about 65 kcal. Three biscuits would blow through it before lunch. Three portions of green beans would use a third of it and add fibre that makes the dog feel fed.</p>
        <p>Now the honest part about the timeline. If you replace three 35 kcal biscuits a day with three 8 kcal portions, you save around <strong>80 kcal a day</strong>. A kilogram of body fat represents roughly 7,700 kcal, so that swap alone is worth about a kilogram every three months. Real, measurable, and slow — which is how healthy weight loss works, and why nobody should expect a bean to do it in a fortnight.</p>
        <p>One practical caution: introduce them gradually. Jumping straight to a cup of extra fibre a day produces gas and loose stool, and owners often blame the beans rather than the speed. Start with a few pieces and build over a week or two.</p>

        <h2>How much green beans is safe?</h2>
        <p>Treats should stay under about 10% of daily calories. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe treat amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>2–3 cut pieces (about 1 tbsp)</td></tr>
          <tr><td>5–15 kg</td><td>A small handful of pieces (2–3 tbsp)</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/4 cup cut pieces</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2 cup cut pieces, occasionally</td></tr>
        </table>

        <h2>How to serve it</h2>
        <ul>
          <li>Plain, with no salt, butter, oil, or seasoning.</li>
          <li>Raw (cut small) or lightly steamed — both are fine.</li>
          <li>Let cooked beans cool before serving.</li>
        </ul>

        <h2>Can puppies eat green beans?</h2>
        <p>Yes, in small cut pieces once weaned and on solid food. Puppies have small airways, so keep the pieces tiny and watch them chew.</p>

        <h2>The real danger: butter, salt, and canned beans</h2>
        <div class="callout warn">Never feed green beans with butter, garlic, or onion, and skip canned green beans packed in salt. Garlic and onion are toxic to dogs, and the extra sodium and fat add real risk. Only plain beans are safe. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</div>

        <h2>What if my dog ate too many?</h2>
        <p>A dog that raids a bag of plain beans mostly risks gas and a mild tummy ache that passes. Call a vet if there was butter, garlic, or onion involved, or if the dog is vomiting, lethargic, or shows signs of a blockage from swallowing whole beans. Our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> explains what is urgent, and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat raw green beans?", "Yes, but cut them into small pieces first — a whole raw bean is a choking hazard, especially for small dogs."),
            ("Are green beans good for overweight dogs?", "Yes — at about 31 calories per cooked cup and high in fiber, they are a classic low-calorie treat for dogs on a diet."),
            ("Can dogs eat canned green beans?", "Only plain, no-salt canned beans, and even then rinse them. Regular canned beans are too high in sodium; avoid any with added sauce."),
            ("Can dogs eat green beans with butter or garlic?", "No — butter adds fat a dog does not need, and garlic is toxic to dogs. Only plain beans are safe."),
            ("How much green beans can a dog eat?", "Keep treats under about 10% of daily calories: a few cut pieces for a small dog, up to half a cup for a large one."),
            ("Can puppies eat green beans?", "Yes, in tiny cut pieces once weaned and on solid food — keep them small to avoid choking."),
            ("Can dogs eat frozen green beans?", "Yes — plain frozen (no sauce) beans, thawed or lightly cooked, are fine. Cut them small."),
            ("What if my dog ate too many green beans?", "Plain beans usually cause just gas and a mild stomach ache. Call a vet if butter, garlic, or onion was involved, or for vomiting or lethargy."),
        ],
        "related": ["can-dogs-eat-broccoli", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-pineapple",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Pineapple? Yes — in Small Pieces",
        "url": "/dog-nutrition/can-dogs-eat-pineapple/",
        "description": "Fresh pineapple is a safe, vitamin-C-rich dog treat served in small pieces. Why to skip canned syrup and the skin, and exactly how much to feed by body weight.",
        "lede": "Yes — fresh pineapple is a safe, vitamin-C-rich treat in small amounts. The flesh only, cut into small pieces; skip the tough core, skin, and the sugary canned version.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is pineapple safe for dogs?</h2>
        <p>The fresh flesh is non-toxic and genuinely good for dogs in small amounts — it brings vitamin C, manganese, and a little fiber, plus water for hydration. The catch is the natural sugar: a few small pieces is a nice treat, but a lot can loosen stools or spike blood sugar. Pineapple also contains bromelain, an enzyme that can mildly irritate the mouth or gut if a dog eats a large amount.</p>

        <h2>Pineapple nutrition at a glance</h2>
        <p>For scale, here is roughly what is in half a cup of fresh pineapple chunks (about 80 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~42 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~11 g</td></tr>
          <tr><td>Sugar (natural)</td><td>~8 g</td></tr>
          <tr><td>Fiber</td><td>~1.4 g</td></tr>
          <tr><td>Vitamin C</td><td>good source</td></tr>
          <tr><td>Manganese</td><td>good source</td></tr>
        </table>
        <p>Nutrient-dense, but the natural sugar is why portion size matters.</p>

        <h2>Bromelain: why fresh pineapple tingles and canned does not</h2>
        <p>If your dog drools, paws at its mouth or rubs its muzzle on the carpet after a piece of pineapple, that is probably not an allergy. It is an enzyme doing its job.</p>
        <p>Pineapple contains <strong>bromelain</strong>, a protease — a protein-digesting enzyme. On a human tongue it produces the familiar "pineapple burn" after eating a lot; on a dog's lips and gums it produces the same mild irritation, which reads as drooling and mouth-rubbing. Uncomfortable rather than dangerous, and it passes.</p>
        <p>The interesting part is that <strong>bromelain is destroyed by heat</strong>. It denatures above roughly 60 °C, which means any pasteurised or canned pineapple has essentially none left. So fresh pineapple tingles and canned pineapple does not — the enzyme is the difference, not the fruit.</p>
        <p>If your dog is sensitive, two easy fixes: cut the pieces smaller so less surface contact happens, or blanch the chunks for a minute and cool them. Rinsing in lightly salted water is the folk method and does reduce the effect somewhat, though heating is more reliable.</p>
        <p>One place where people over-read the science: bromelain is sold as a digestive supplement and features heavily in "natural anti-inflammatory" marketing. A few chunks of fruit are not a dose of anything — the amount in fresh pineapple varies enormously, and the enzyme is largely inactivated by stomach acid anyway. Treat pineapple as fruit, not as medicine.</p>
        <p>And the sugar gap between forms matters more than the enzyme:</p>
        <table>
          <thead><tr><th>Per 100 g</th><th>Sugar</th><th>Note</th></tr></thead>
          <tbody>
            <tr><td>Fresh pineapple</td><td>~8–10 g</td><td>Plus fibre and water</td></tr>
            <tr><td>Canned in own juice, drained</td><td>~12–14 g</td><td>Acceptable in small pieces</td></tr>
            <tr><td>Canned in syrup</td><td>~15–20 g</td><td>Too much for a dog</td></tr>
            <tr><td>Dried pineapple</td><td>~45–60 g</td><td>Concentrated — avoid</td></tr>
          </tbody>
        </table>

        <h2>How much pineapple is safe?</h2>
        <p>Treats should stay under about 10% of daily calories. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe treat amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1–2 small cubes (about 1 tbsp)</td></tr>
          <tr><td>5–15 kg</td><td>A few small cubes (2–3 tbsp)</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/4 cup chunks</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2 cup chunks, occasionally</td></tr>
        </table>

        <h2>Fresh vs canned vs the core and skin</h2>
        <ul>
          <li><b>Fresh flesh:</b> the safe part — cut into small cubes.</li>
          <li><b>Canned pineapple:</b> usually packed in heavy syrup. Skip it; the added sugar is far too much for a dog. If you must, use fruit-only canned in its own juice and rinse it.</li>
          <li><b>Core and skin:</b> the tough core is a choking and blockage risk, and the spiky skin is indigestible. Cut both away.</li>
        </ul>
        <div class="callout">The core is the part people forget — it is woody and can lodge. Trim it completely and serve only soft flesh cubes.</div>

        <h2>How to serve it</h2>
        <ul>
          <li>Peel, remove the core, and cut flesh into small cubes.</li>
          <li>Offer plain, fresh or frozen (a cooling bite).</li>
          <li>For a fun chew, freeze cubes — no sugar or syrup ever.</li>
        </ul>

        <h2>Can puppies eat pineapple?</h2>
        <p>Yes, in tiny amounts once weaned and on solid food. The sugar and acidity mean keep it to a cube or two and watch for loose stools.</p>

        <h2>The danger: sugar and canned syrup</h2>
        <div class="callout warn">Avoid canned pineapple in syrup and any dried pineapple with added sugar — both pile on sugar a dog does not need and can prompt diarrhea or weight gain. Diabetic dogs should skip pineapple or get a vet's OK first. For the full list of risky foods, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</div>

        <h2>What if my dog ate too much?</h2>
        <p>A dog that eats a lot of fresh pineapple mostly risks an upset, loose-stool belly from the sugar and bromelain. It usually passes with water and a bland next meal. Call a vet for repeated vomiting, lethargy, or if the dog got into the core or skin and may have a blockage. Our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat fresh pineapple?", "Yes — the fresh flesh is safe and vitamin-C-rich in small amounts. Cut into small cubes and skip the core and skin."),
            ("Can dogs eat canned pineapple?", "Avoid the syrup-packed kind; the added sugar is too much. If canned, use fruit in its own juice, rinse it, and keep it tiny."),
            ("Is pineapple good for dogs?", "In small amounts it adds vitamin C, manganese, and fiber, but the natural sugar means it should stay an occasional treat."),
            ("Can puppies eat pineapple?", "Yes, a cube or two once weaned and on solid food — watch for loose stools from the sugar and acidity."),
            ("How much pineapple can a dog eat?", "Keep treats under about 10% of daily calories: a couple of cubes for a small dog, up to half a cup for a large one."),
            ("Can dogs eat pineapple core or skin?", "No — the core is a choking and blockage risk and the skin is indigestible. Serve only soft flesh."),
            ("Can diabetic dogs eat pineapple?", "It is best avoided because of the natural sugar, or cleared with your vet first."),
            ("What if my dog ate too much pineapple?", "Usually just a loose-stool belly that passes; call a vet for vomiting, lethargy, or if the core or skin was eaten."),
        ],
        "related": ["can-dogs-eat-watermelon", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-mango",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Mango? Yes — Peeled, Pitted, Amounts by Weight",
        "url": "/dog-nutrition/can-dogs-eat-mango/",
        "description": "Fresh mango flesh is a safe, vitamin-rich dog treat in small pieces. Why to peel it, remove the pit, and skip canned syrup, plus how much to feed by weight.",
        "lede": "Yes — fresh mango flesh is a safe, vitamin-rich treat in small pieces. Peel it, remove the pit, and skip the skin; the pit is a choking hazard and the skin is hard to digest.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is mango safe for dogs?</h2>
        <p>The fresh flesh is non-toxic and a genuine nutrient win in small amounts — vitamin C, vitamin A, and fiber, plus water for hydration. The watch-items are the natural sugar (keep it occasional) and the inedible parts: the skin and the large central pit. Dogs should get only soft flesh, cut small.</p>

        <h2>Mango nutrition at a glance</h2>
        <p>For scale, here is roughly what is in half a cup of fresh mango cubes (about 83 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~50 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~12 g</td></tr>
          <tr><td>Sugar (natural)</td><td>~11 g</td></tr>
          <tr><td>Fiber</td><td>~1.4 g</td></tr>
          <tr><td>Vitamin C</td><td>good source</td></tr>
          <tr><td>Vitamin A</td><td>good source</td></tr>
        </table>
        <p>Nutrient-dense, but the sugar is why portion size matters.</p>

        <h2>Why mango belongs to the poison ivy family</h2>
        <p>Mango sits in the Anacardiaceae family, alongside cashew, pistachio and poison ivy. That is not trivia. The family shares a group of oily compounds called alkylresorcinols — chemical relatives of the urushiol that makes poison ivy itch.</p>
        <p>In mango, those compounds concentrate in the <strong>skin and the sap</strong>, not in the flesh. For people this is the well-documented cause of "mango dermatitis": an itchy, sometimes blistering rash around the mouth after eating the fruit skin-on, or after peeling one and then touching your face.</p>
        <p>Dogs get the canine version far less often, but the pattern is the same one that shows up with other contact allergens — red, itchy skin at the lips, chin and muzzle, sometimes hives, appearing within hours in a dog that chewed through a whole mango. If your dog already has a history of skin allergies, feed peeled flesh only and watch the first exposure.</p>
        <p>So peeling is not only about choking risk and pesticide residue. <strong>It removes the one part of the fruit that can genuinely irritate skin.</strong></p>

        <h2>How much mango is safe?</h2>
        <p>Treats should stay under about 10% of daily calories. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe treat amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1–2 small cubes (about 1 tbsp)</td></tr>
          <tr><td>5–15 kg</td><td>A few small cubes (2–3 tbsp)</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/4 cup cubes</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2 cup cubes, occasionally</td></tr>
        </table>

        <h2>The pit and the skin</h2>
        <div class="callout warn">The pit is a serious choking and blockage hazard — never let a dog gnaw a mango half. The skin is tough, waxy, and hard to digest, and may carry pesticide residue, so peel it completely. Feed only peeled flesh, pit removed.</div>

        <h2>The kernel: a question of size, not poison</h2>
        <p>Mango pits are not toxic. They are, however, among the largest fruit stones a dog can realistically swallow, and that size is the whole problem.</p>
        <table>
          <thead><tr><th>Dog weight</th><th>Kernel vs. intestine</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>Under 5 kg</td><td>Wider than the intestinal lumen</td><td>Emergency vet, same day</td></tr>
            <tr><td>5–10 kg</td><td>Very likely to lodge</td><td>Vet visit, X-ray advised</td></tr>
            <tr><td>10–25 kg</td><td>May pass, may not</td><td>Call vet; watch for vomiting 24–48 h</td></tr>
            <tr><td>Over 25 kg</td><td>Usually passes</td><td>Watch for vomiting or straining; call if either starts</td></tr>
          </tbody>
        </table>
        <p>A typical mango kernel runs 8–12 cm long and 5–7 cm wide, wrapped in a fibrous husk that stomach acid does not dissolve. The classic timeline is a dog that seems completely fine, then starts vomiting 12 to 48 hours later, stops eating, and develops a tense, painful belly. That is a surgical obstruction, not a stomach upset to sleep off.</p>
        <p>Do not try to make the dog vomit at home. A stone that comes back up can lodge in the throat instead, and that is harder to fix than the original problem. An X-ray costs a fraction of a delayed diagnosis.</p>

        <h2>How to serve it</h2>
        <ul>
          <li>Peel, cut the flesh off the pit, and cube small.</li>
          <li>Offer plain, fresh or frozen (a cooling bite).</li>
          <li>No sugar, syrup, or whipped topping ever.</li>
        </ul>

        <h2>Can puppies eat mango?</h2>
        <p>Yes, in tiny amounts once weaned and on solid food. The sugar and fiber mean keep it to a cube or two and watch for loose stools.</p>

        <h2>The danger: sugar and canned mango</h2>
        <p>Dried mango is where most accidental overfeeding happens, because the sugar is concentrated roughly fivefold:</p>
        <table>
          <thead><tr><th>Per 100 g</th><th>Fresh mango</th><th>Dried mango (sweetened)</th></tr></thead>
          <tbody>
            <tr><td>Calories</td><td>~60 kcal</td><td>~320 kcal</td></tr>
            <tr><td>Sugar</td><td>~14 g</td><td>~66 g</td></tr>
            <tr><td>Water</td><td>~84%</td><td>~16%</td></tr>
          </tbody>
        </table>
        <p>In treat terms: a single 30 g strip of dried mango carries about 20 g of sugar — the same as 140 g of fresh flesh, which is more than a 5 kg dog should get in a week. That is why dried fruit, not fresh, is behind most "my dog ate too much mango" calls.</p>
        <div class="callout warn">Avoid canned mango in syrup and dried mango with added sugar — both pile on sugar a dog does not need. Diabetic dogs should skip mango or get a vet's OK first. For the full list of risky foods, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</div>

        <h2>What if my dog ate the pit or too much?</h2>
        <p>A lot of flesh mostly causes a loose-stool belly that passes. But if the dog swallowed the pit, call a vet right away — pits are a real blockage risk, especially in small dogs. Also call for vomiting, lethargy, or straining. Our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat mango flesh?", "Yes — peeled, pitted, and cut small, fresh mango flesh is a safe vitamin-rich treat in moderation."),
            ("Can dogs eat mango skin?", "No — the skin is tough, waxy, and hard to digest, and may hold pesticide residue. Peel it completely."),
            ("Can dogs eat mango pit?", "No — the pit is a choking and blockage hazard. Never give a dog a mango half; remove the pit first."),
            ("Can puppies eat mango?", "Yes, a cube or two once weaned and on solid food — watch for loose stools from the sugar."),
            ("How much mango can a dog eat?", "Keep treats under about 10% of daily calories: a couple of cubes for a small dog, up to half a cup for a large one."),
            ("Can dogs eat canned or dried mango?", "Avoid syrup-packed canned and sugar-added dried mango; the added sugar is too much. Fresh is best."),
            ("Can diabetic dogs eat mango?", "It is best avoided because of the natural sugar, or cleared with your vet first."),
            ("What if my dog ate a mango pit?", "Call a vet promptly — pits are a real blockage risk, especially in small dogs. Watch for vomiting or straining."),
        ],
        "related": ["can-dogs-eat-pineapple", "can-dogs-eat-watermelon", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-potato",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Potato? Cooked Only, Never Raw",
        "url": "/dog-nutrition/can-dogs-eat-potato/",
        "description": "Plain cooked potato is safe for dogs, but raw potato is toxic and fried or buttered versions are off the menu. Why, and how much to feed by body weight.",
        "lede": "Yes — fully cooked potato is safe for dogs, but raw potato is toxic and fried or buttered potato is off the menu. Plain, boiled or baked, and never green or sprouted.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is potato safe for dogs?</h2>
        <p>A plain, fully cooked potato is safe and easy to digest — it is mostly starch, with some vitamin C, vitamin B6, and potassium. The danger is in the preparation and the state of the potato: raw potatoes and green or sprouted potatoes contain solanine, a compound that is toxic to dogs, and fried or loaded potatoes add fat and salt a dog does not need.</p>

        <h2>Raw vs cooked — the solanine risk</h2>
        <div class="callout warn">Raw potatoes, and any potato that is green or sprouting, contain solanine, which can cause vomiting, diarrhea, confusion, and in large amounts serious poisoning. Cook thoroughly, and never feed raw potato or green/sprouted parts. The same goes for raw potato skins in quantity.</div>

        <h2>Potato nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one cup of plain boiled potato (about 150 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~135 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~31 g</td></tr>
          <tr><td>Fiber</td><td>~2.4 g</td></tr>
          <tr><td>Vitamin C</td><td>some</td></tr>
          <tr><td>Vitamin B6</td><td>some</td></tr>
          <tr><td>Potassium</td><td>good source</td></tr>
        </table>
        <p>A filling carb, not a nutrient powerhouse — keep portions modest.</p>

        <h2>How much potato is safe?</h2>
        <p>As an occasional plain side, a sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Plain cooked potato</th></tr>
          <tr><td>Under 5 kg</td><td>1–2 tablespoons mashed</td></tr>
          <tr><td>5–15 kg</td><td>1/4–1/3 cup</td></tr>
          <tr><td>15–30 kg</td><td>1/2 cup</td></tr>
          <tr><td>30 kg and up</td><td>1/2–1 cup, occasionally</td></tr>
        </table>
        <div class="callout">Potato is calorie-dense. For a dog watching its weight, <a href="/dog-nutrition/can-dogs-eat-sweet-potato/">sweet potato</a> or a low-cal veggie is often a better swap.</div>

        <h2>How to serve it</h2>
        <ul>
          <li>Boil or bake plain, with no salt, butter, oil, or seasoning.</li>
          <li>Mash or cube small so a dog cannot choke.</li>
          <li>Skip the skin if it is thick or you are unsure it is fully cooked.</li>
        </ul>

        <h2>Can puppies eat potato?</h2>
        <p>Yes, plain cooked potato in small amounts once weaned and on solid food. Never raw, green, or sprouted.</p>

        <h2>The danger: fries, butter, and green potatoes</h2>
        <div class="callout warn">French fries, chips, and buttered or seasoned potato are off the menu — the fat, salt, and often garlic or onion are bad for dogs, and onion and garlic are toxic. And never feed raw or green/sprouted potato (solanine). For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</div>

        <h2>When potato isn't enough</h2>
        <p>Plain potato is a small occasional carb, not a meal and not a remedy for a sick dog. Persistent vomiting or diarrhea, lethargy, or a painful belly need a veterinarian, not more food. Our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> explains what is urgent, and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat cooked potato?", "Yes — plain boiled or baked potato, with no salt, butter, or seasoning, is safe in moderation."),
            ("Can dogs eat raw potato?", "No — raw potato contains solanine, which is toxic to dogs. Cook it thoroughly."),
            ("Why are green or sprouted potatoes dangerous?", "They contain higher solanine levels and can poison a dog; never feed green, sprouting, or raw potato."),
            ("Can dogs eat fries or chips?", "No — fries and chips are loaded with fat and salt, and often garlic or onion, which are toxic. Only plain cooked potato is safe."),
            ("How much potato can a dog eat?", "Keep it occasional: a tablespoon or two for a small dog, up to a cup for a large one, plain and cooked."),
            ("Can puppies eat potato?", "Yes, plain cooked potato in small amounts once weaned — never raw, green, or sprouted."),
            ("Is potato or sweet potato better for dogs?", "Both are safe cooked; sweet potato is a bit more nutrient-rich, while potato is more calorie-dense. See our sweet potato guide."),
            ("What if my dog ate raw or green potato?", "Call a vet or poison helpline, especially for vomiting, diarrhea, confusion, or weakness — solanine poisoning needs prompt care."),
        ],
        "related": ["can-dogs-eat-sweet-potato", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-spinach",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Spinach? Yes — but Watch the Oxalates",
        "url": "/dog-nutrition/can-dogs-eat-spinach/",
        "description": "Plain spinach is safe for dogs in small amounts — nutrient-rich but high in oxalates, so keep it occasional. Why cooked is easier, and how much to feed by weight.",
        "lede": "Yes — plain spinach is safe for dogs in small amounts. It is nutrient-rich, but the natural oxalates mean it should stay an occasional treat, not a daily heap.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is spinach safe for dogs?</h2>
        <p>Plain spinach is non-toxic and genuinely nutritious — vitamin K, vitamin A, vitamin C, folate, iron, and fiber. The catch is oxalic acid (oxalates), which in large amounts can bind calcium and, over time, stress the kidneys, especially in dogs with existing kidney issues. The widely cited rule is the same as for any treat: keep spinach to a small, occasional amount and it is fine for healthy dogs.</p>

        <h2>Spinach nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one cup of cooked spinach (about 180 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~41 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~6.8 g</td></tr>
          <tr><td>Fiber</td><td>~4.3 g</td></tr>
          <tr><td>Vitamin K</td><td>excellent source</td></tr>
          <tr><td>Vitamin A</td><td>good source</td></tr>
          <tr><td>Iron</td><td>some</td></tr>
        </table>
        <p>Nutrient-dense, which is exactly why the oxalate caution applies — more is not better here.</p>

        <h2>The oxalate caveat</h2>
        <div class="callout">Spinach is high in oxalates. For a healthy dog, small occasional servings are fine, but dogs with kidney disease or a history of calcium oxalate stones should avoid it or get a vet's OK first. Keep portions small.</div>

        <h2>The oxalate numbers, and why cooking is not automatically safer</h2>
        <p>"High in oxalates" needs a figure to mean anything. Raw spinach carries roughly <strong>750 mg of oxalate per 100 g</strong>, about half of it in the soluble form that is absorbed fastest.</p>
        <p>Here is the counter-intuitive part: <strong>heat does not destroy oxalate</strong>. Boiling spinach does not make it safer in the way boiling destroys, say, lectins in beans. What cooking actually does is shrink the leaves about fourfold — so a cup of cooked spinach started as roughly 600 g of raw leaves and carries the oxalate of all 600 g, around 4,500 mg.</p>
        <p>The one real reduction step is discarding the water. Soluble oxalate leaches into the cooking liquid, so blanching and <em>pouring the water away</em> removes roughly 30–50% of it. Steaming in the same pot, or stirring the cooking water into the bowl, puts it straight back.</p>
        <p>The simplest fix is substitution. Oxalate varies enormously between greens that look interchangeable:</p>
        <table>
          <thead><tr><th>Green (per 100 g raw)</th><th>Oxalate</th></tr></thead>
          <tbody>
            <tr><td>Spinach</td><td>~750 mg</td></tr>
            <tr><td>Swiss chard</td><td>~800 mg</td></tr>
            <tr><td>Beet greens</td><td>~600 mg</td></tr>
            <tr><td>Kale</td><td>~20 mg</td></tr>
            <tr><td>Broccoli</td><td>~10 mg</td></tr>
          </tbody>
        </table>
        <p>Swapping spinach for kale cuts the oxalate load by more than 95% while keeping the vitamin K and fibre. For a dog with any history of calcium oxalate stones, that swap is the single most useful thing on this page. For a healthy dog, a tablespoon of cooked spinach is a rounding error — the number only starts to matter when spinach becomes a daily bowl.</p>
        <p>One correction on the iron claim. Spinach does contain iron, but it is non-haem iron, absorbed far less efficiently than the iron in meat — and the oxalate in the same leaf binds a good part of it before it ever reaches the gut wall. Spinach is a fine source of vitamin K, vitamin A and folate. It is not the iron supplement it is sold as, for people or for dogs.</p>

        <h2>How much spinach is safe?</h2>
        <p>Treats should stay under about 10% of daily calories. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe treat amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>A few small leaves or 1 tbsp cooked</td></tr>
          <tr><td>5–15 kg</td><td>1–2 tbsp cooked, chopped</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/4 cup cooked</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/3 cup cooked, occasionally</td></tr>
        </table>

        <h2>Raw vs cooked</h2>
        <p>Lightly cooked (steamed or boiled, no seasoning) is easier to digest and softer on the gut than a wad of raw leaves. Either way, chop fine so it is not a choking clump.</p>

        <h2>How to serve it</h2>
        <ul>
          <li>Plain, with no butter, oil, salt, garlic, or onion.</li>
          <li>Steam or boil briefly, then chop small.</li>
          <li>Let it cool before serving.</li>
        </ul>

        <h2>Can puppies eat spinach?</h2>
        <p>Yes, in tiny amounts once weaned and on solid food. Puppies have small kidneys too, so keep it a leaf or two and watch for any tummy upset.</p>

        <h2>What to avoid</h2>
        <div class="callout warn">Never serve spinach with butter, cream, garlic, or onion — garlic and onion are toxic to dogs, and the fats add needless calories. Only plain spinach is safe. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</div>

        <h2>When spinach isn't the answer</h2>
        <p>Spinach is a small, healthy extra — not a meal and not a fix for a sick dog. Persistent vomiting or diarrhea, lethargy, or a painful belly need a veterinarian. Our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> explains what is urgent, and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat spinach?", "Yes — plain spinach is safe in small, occasional amounts for healthy dogs. It is nutrient-rich but high in oxalates."),
            ("Why is too much spinach bad for dogs?", "Spinach is high in oxalates, which can bind calcium and stress the kidneys in large amounts, especially in dogs with kidney issues."),
            ("Can dogs with kidney disease eat spinach?", "It is best avoided or cleared with a vet first, because the oxalates can worsen kidney and stone problems."),
            ("Is cooked or raw spinach better for dogs?", "Lightly cooked (steamed or boiled, plain) is easier to digest; chop either fine to avoid a choking clump."),
            ("How much spinach can a dog eat?", "Keep it occasional: a tablespoon or two for a small dog, up to a third of a cup cooked for a large one."),
            ("Can puppies eat spinach?", "Yes, a leaf or two once weaned and on solid food — watch for any tummy upset."),
            ("Can dogs eat spinach with butter or garlic?", "No — butter adds fat a dog does not need, and garlic is toxic. Only plain spinach is safe."),
            ("What if my dog ate a lot of spinach?", "A healthy dog may just get an upset stomach; call a vet if there is vomiting, lethargy, or if the dog has kidney disease."),
        ],
        "related": ["can-dogs-eat-broccoli", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-tomato",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Tomatoes? Ripe Flesh, No Leaves or Green Fruit",
        "url": "/dog-nutrition/can-dogs-eat-tomato/",
        "description": "Ripe tomato flesh is safe for dogs in small amounts, but green tomatoes and the stems and leaves are toxic. Why to skip sauces, and how much to feed by weight.",
        "lede": "Yes — ripe red tomato flesh is safe in small amounts, but the green parts, stems, and leaves contain solanine and are toxic. Skip sauces and seasoned tomato.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is tomato safe for dogs?</h2>
        <p>The ripe, red flesh of a tomato is non-toxic and can be a low-calorie treat — it brings vitamin C, potassium, and lycopene, an antioxidant. The problem is everything else on the plant: unripe (green) tomatoes and the stems, leaves, and vines contain solanine, the same toxin found in green potatoes, and that is genuinely dangerous to dogs.</p>

        <h2>Tomato nutrition at a glance</h2>
        <p>For scale, here is roughly what is in half a cup of chopped ripe tomato (about 90 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~16 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~3.5 g</td></tr>
          <tr><td>Fiber</td><td>~1 g</td></tr>
          <tr><td>Vitamin C</td><td>good source</td></tr>
          <tr><td>Potassium</td><td>some</td></tr>
          <tr><td>Lycopene</td><td>present</td></tr>
        </table>
        <p>Low calorie and antioxidant-rich — a light, safe bite when ripe and plain.</p>

        <h2>The danger: green tomatoes and the plant</h2>
        <div class="callout warn">Green (unripe) tomatoes and every green part of the plant — stems, leaves, and vines — contain solanine and are toxic to dogs. Keep dogs out of the garden and the compost of tomato plants, and never let them chew a leafy tomato stem.</div>

        <h2>How much solanine is actually in a green tomato?</h2>
        <p>Every article says green tomatoes are toxic. Almost none says how toxic, which leaves owners unable to tell a nibble from an emergency. The numbers are more reassuring than the warnings suggest — with one important exception.</p>
        <table>
          <thead><tr><th>Part of the plant</th><th>Solanine (approx.)</th><th>For a 10 kg dog, signs need roughly</th></tr></thead>
          <tbody>
            <tr><td>Ripe red tomato</td><td>under 5 mg/kg</td><td>Kilos — not a realistic risk</td></tr>
            <tr><td>Unripe green tomato</td><td>90–320 mg/kg</td><td>0.3–3 kg of fruit</td></tr>
            <tr><td>Leaves and vines (fresh)</td><td>300–1,000 mg/kg</td><td>100–300 g of leaf</td></tr>
            <tr><td>Green potato (for scale)</td><td>200–500 mg/kg</td><td>200–500 g</td></tr>
          </tbody>
        </table>
        <p>Solanine poisoning in dogs starts around <strong>10–30 mg per kg of body weight</strong>, so a 10 kg dog needs a few hundred milligrams. Read the table again: that is <em>kilos</em> of green tomatoes, not one. A dog that stole a single unripe tomato from the vine will almost certainly be fine.</p>
        <p>The exception is the plant itself. Tomato leaves and vines are far more concentrated, and a dog that prunes a stem — or raids the compost heap of pulled-up plants — can reach a meaningful dose in a hundred grams. That is why the garden rule matters more than the fruit-bowl rule.</p>
        <p>Signs to expect if a real dose went in: drooling, vomiting, diarrhea, weakness, confusion, and in severe cases a slow heart rate. Onset is usually within a few hours. Call a vet rather than waiting to see.</p>
        <p>One shape detail that matters more than the solanine: <strong>cherry tomatoes</strong>. A ripe cherry tomato is round, smooth and exactly the size that seals a small dog's airway, and dogs tend to gulp them whole rather than chew. For a toy breed, halve them lengthways every single time. The toxicity question is the one people ask; the choking question is the one that actually happens.</p>

        <h2>How much tomato is safe?</h2>
        <p>Treats should stay under about 10% of daily calories. A sensible portion by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe treat amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1–2 small cubes (about 1 tbsp)</td></tr>
          <tr><td>5–15 kg</td><td>A few cubes (2–3 tbsp)</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/4 cup chopped</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2 cup chopped, occasionally</td></tr>
        </table>

        <h2>How to serve it</h2>
        <ul>
          <li>Use only ripe, red tomatoes — no green ones.</li>
          <li>Wash, remove the stem and leaves completely, and cube small.</li>
          <li>Offer plain, fresh or a little cooked — no salt, oil, or seasoning.</li>
        </ul>

        <h2>Can puppies eat tomato?</h2>
        <p>Yes, ripe flesh in tiny amounts once weaned and on solid food. Puppies are smaller and more sensitive, so keep it to a cube or two and watch for loose stools.</p>

        <h2>The danger: sauce, ketchup, and seasonings</h2>
        <div class="callout warn">Tomato sauce, ketchup, and soup are off the menu — they are loaded with salt, sugar, and often garlic or onion, which are toxic to dogs. Only plain ripe tomato flesh is safe. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</div>

        <h2>What if my dog ate a tomato leaf or green tomato?</h2>
        <p>Call a vet or poison helpline promptly if the dog ate stems, leaves, vines, or a green tomato — solanine poisoning can cause drooling, vomiting, diarrhea, confusion, and weakness. A few bites of ripe red flesh is usually just a mild tummy upset that passes. Our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat ripe tomatoes?", "Yes — ripe red tomato flesh is safe in small amounts, plain and without stems or leaves."),
            ("Can dogs eat tomato leaves or stems?", "No — the green parts of the plant contain solanine and are toxic. Keep dogs away from tomato plants and their trimmings."),
            ("Can dogs eat green (unripe) tomatoes?", "No — unripe tomatoes also contain solanine and can poison a dog. Only fully ripe red flesh is safe."),
            ("Can dogs eat tomato sauce or ketchup?", "No — sauces and ketchup are high in salt and sugar and often contain garlic or onion, which are toxic. Only plain ripe tomato is safe."),
            ("How much tomato can a dog eat?", "Keep treats under about 10% of daily calories: a couple of cubes for a small dog, up to half a cup for a large one."),
            ("Can puppies eat tomato?", "Yes, a cube or two of ripe flesh once weaned and on solid food — watch for loose stools."),
            ("Is tomato good for dogs?", "In small amounts, ripe tomato adds vitamin C, potassium, and lycopene, but it should stay an occasional low-cal treat."),
            ("What if my dog ate a tomato leaf or green tomato?", "Call a vet or poison helpline promptly — solanine poisoning needs quick care. Watch for vomiting, drooling, or weakness."),
        ],
        "related": ["foods-toxic-to-dogs", "how-much-to-feed-my-dog", "can-dogs-eat-potato"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-bread",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Bread? Yes — Plain, but Empty Calories",
        "url": "/dog-nutrition/can-dogs-eat-bread/",
        "description": "Plain bread is safe for dogs in tiny amounts, but it adds little nutrition and raw dough is dangerous. Why plain wins, how much, and the yeast risk to avoid.",
        "lede": "Yes — a small piece of plain, fully baked bread is not toxic to dogs, but it is mostly empty calories. The one real emergency is raw dough, which can bloat the stomach and ferment into alcohol.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is bread safe for dogs?</h2>
        <p>A small bite of plain bread — white or brown, fully baked — is not toxic to dogs and will not hurt them. But bread is mostly starch with very little real nutrition for a carnivore, so it is empty calories: nice as a rare nibble, never a meal. Most dogs like it, but it earns its place only as an occasional treat, not a food group.</p>

        <h2>The real danger: raw dough</h2>
        <div class="callout warn">Raw bread or pizza dough is a genuine emergency. Live yeast keeps fermenting in a dog's warm stomach, so the dough expands and can bloat the stomach — a life-threatening condition. On top of that, the yeast produces alcohol, causing alcohol poisoning. A dog that ate raw dough needs a veterinarian immediately; do not wait for symptoms.</div>

        <h2>Bread nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one slice of plain white bread (about 25 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per slice</th></tr>
          <tr><td>Calories</td><td>~70 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~13 g</td></tr>
          <tr><td>Protein</td><td>~2.3 g</td></tr>
          <tr><td>Fat</td><td>~0.8 g</td></tr>
          <tr><td>Fiber</td><td>~0.6 g</td></tr>
        </table>
        <p>Low in protein and fat, high in starch — that is why bread is an occasional treat, not a nutrition source for dogs.</p>

        <h2>How much bread is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional piece</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>A thumbnail-sized crumb (1–2 small bites)</td></tr>
          <tr><td>5–15 kg</td><td>Up to 1/4 slice</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/2 slice</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2–1 slice, occasionally</td></tr>
        </table>

        <h2>How to serve bread safely</h2>
        <ul>
          <li>Plain, fully baked, with nothing added — no butter, no salt, no garlic, no raisins.</li>
          <li>Tear into small pieces to avoid gulping a big dry chunk.</li>
          <li>Keep it rare; it is filler, not food.</li>
        </ul>

        <h2>Breads to never feed a dog</h2>
        <ul>
          <li><b>Raisin bread:</b> raisins (and grapes) are toxic to dogs and can cause kidney failure.</li>
          <li><b>Garlic or onion bread:</b> both damage a dog's red blood cells and are toxic.</li>
          <li><b>Anything with xylitol:</b> the artificial sweetener is highly toxic to dogs.</li>
          <li><b>Moldy bread:</b> some molds produce tremorgenic mycotoxins that can cause seizures.</li>
        </ul>

        <h2>Can puppies eat bread?</h2>
        <p>A tiny piece of plain bread is not toxic to puppies, but their calories are better spent on complete puppy food. Skip it unless you are using a crumb to hide a pill — and ask your vet first.</p>

        <h2>When bread isn't the answer</h2>
        <p>Bread does not settle a dog's stomach the way plain <a href="/dog-nutrition/can-dogs-eat-rice/">white rice</a> can, and it adds nothing a balanced diet lacks. If your dog has vomiting or diarrhea, see our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a>, and call your vet rather than reaching for the loaf. For a full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>
        """,
        "faq": [
            ("Can dogs eat plain bread?", "Yes — a small piece of plain, fully baked white or brown bread is not toxic, but it is mostly empty calories and should stay an occasional treat."),
            ("Why is raw bread dough dangerous?", "Live yeast keeps fermenting in the stomach, expanding and risking bloat, while also producing alcohol and causing alcohol poisoning — a veterinary emergency."),
            ("Can dogs eat bread with butter or salt?", "Plain is best; butter adds fat a dog does not need and too much salt is harmful. A tiny buttered scrape will not hurt, but skip it when you can."),
            ("Is raisin bread safe for dogs?", "No — raisins and grapes are toxic to dogs and can cause kidney failure, so raisin bread must stay out of reach."),
            ("Can dogs eat garlic or onion bread?", "No — garlic and onion damage a dog's red blood cells and are toxic, so any savory or seasoned bread is off the menu."),
            ("Can puppies eat bread?", "A tiny piece of plain bread is not toxic to puppies, but their calories are better spent on complete puppy food; skip it unless hiding a pill with vet approval."),
            ("Does bread help a dog's upset stomach?", "Not really — plain white rice is the better bland soother. Bread is filler and adds nothing a balanced diet lacks."),
            ("What if my dog ate raw dough?", "Call a veterinarian immediately. Raw dough can bloat the stomach and ferment into alcohol; do not wait for symptoms to appear."),
        ],
        "related": ["can-dogs-eat-rice", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-popcorn",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Popcorn? Yes — Air-Popped and Plain",
        "url": "/dog-nutrition/can-dogs-eat-popcorn/",
        "description": "Plain air-popped popcorn is a safe, low-calorie dog treat, but buttered, salted, or unpopped kernels are not. How to serve it plain and how much to offer safely.",
        "lede": "Yes — plain air-popped popcorn is a light, low-calorie treat many dogs love, but buttered and salted popcorn is not, and unpopped kernels are a choking and teeth risk. Plain and fully popped is the rule.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is popcorn safe for dogs?</h2>
        <p>Plain, air-popped popcorn with nothing added is safe for dogs and is a genuinely light snack — it is low in calories and brings a little fiber and a few minerals like magnesium and phosphorus. The problems come from how people usually eat it: drenched in butter and salt, or with unpopped hard kernels mixed in.</p>

        <h2>The real risks in a bowl of popcorn</h2>
        <ul>
          <li><b>Unpopped kernels:</b> hard, round, and a choking hazard, plus they can crack or break teeth. Pick them out before sharing.</li>
          <li><b>Butter and salt:</b> too much salt is harmful to dogs and butter adds fat they do not need; heavily buttered popcorn is best avoided.</li>
          <li><b>Coatings:</b> caramel, chocolate, or anything sugar-free may contain xylitol, which is highly toxic to dogs.</li>
        </ul>
        <div class="callout warn">Never give a dog popcorn with butter, salt, caramel, chocolate, or any sugar-free topping — and always remove the unpopped kernels first.</div>

        <h2>What an unpopped kernel does to a tooth</h2>
        <p>Unpopped kernels get mentioned as a choking risk, then usually dropped. The more common injury is dental, and it is worth knowing what it looks like because owners rarely connect the two.</p>
        <p>The tooth at risk is the upper fourth premolar — the <em>carnassial</em> — the big shearing tooth at the back of the jaw that dogs use to crunch. Its cusps are built for meat and bone, not for a hard, round, ceramic-like kernel caught at a bad angle. The result is a slab fracture: a piece of the cusp shears off and the pulp chamber is exposed.</p>
        <p>Signs are easy to miss for weeks: dropping food to one side, chewing carefully, salivating more than usual, refusing hard kibble but eating soft food, or a sudden preference for one side of the bowl. By the time an abscess shows, the tooth usually needs a root canal or an extraction — both of which cost more than the popcorn did.</p>
        <p>This is not an argument against popcorn. It is an argument for pouring it into a bowl and letting the unpopped kernels settle at the bottom, rather than handing a dog the last inch of the bag.</p>

        <h2>Popcorn nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one cup of air-popped popcorn (about 8 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per cup</th></tr>
          <tr><td>Calories</td><td>~31 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~6 g</td></tr>
          <tr><td>Fiber</td><td>~1.2 g</td></tr>
          <tr><td>Protein</td><td>~1 g</td></tr>
          <tr><td>Fat</td><td>~0.4 g</td></tr>
        </table>
        <p>Low calorie, light fiber — that is why plain popcorn is a reasonable occasional treat, not a daily snack.</p>

        <h2>Salt, counted in cups</h2>
        <p>Air-popped popcorn is genuinely low in calories and almost free of sodium. Microwave popcorn is the opposite, and the gap is large enough that the two should not share a name.</p>
        <table>
          <thead><tr><th>Popcorn type</th><th>Sodium</th><th>For a 10 kg dog (daily need ~200 mg)</th></tr></thead>
          <tbody>
            <tr><td>Air-popped, nothing added</td><td>~1 mg per cup</td><td>Effectively zero</td></tr>
            <tr><td>Microwave, butter flavour</td><td>~500–600 mg per 100 g</td><td>A 90 g bag is ~2.5 days of sodium</td></tr>
            <tr><td>Pre-popped, salted</td><td>~700–900 mg per 100 g</td><td>Half a small bag already exceeds it</td></tr>
            <tr><td>Caramel / toffee coated</td><td>~300 mg plus heavy sugar</td><td>Sugar is the bigger problem</td></tr>
          </tbody>
        </table>
        <p>One cup of air-popped popcorn weighs about 8 g, so "a few pieces" is a handful of individual kernels — not a bowl. If you are sharing from a bag of microwave popcorn, you are sharing salt and fat, not just corn.</p>

        <h2>How much popcorn is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>A few plain pieces (1–2 tbsp)</td></tr>
          <tr><td>5–15 kg</td><td>Up to 1/4 cup</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1/2 cup</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/2–1 cup, occasionally</td></tr>
        </table>

        <h2>How to serve popcorn safely</h2>
        <ul>
          <li>Air-pop it with no oil, butter, salt, or sugar.</li>
          <li>Remove every unpopped kernel by hand.</li>
          <li>Let it cool — fresh popcorn can be hot enough to burn a dog's mouth.</li>
        </ul>

        <h2>Can puppies eat popcorn?</h2>
        <p>Plain air-popped popcorn is not toxic to puppies, but the choking risk from kernels is higher for small dogs, so it is safer to skip it for puppies and stick to their complete food.</p>

        <h2>When popcorn isn't worth it</h2>
        <p>Popcorn is a fun, low-calorie nibble, not a nutrition source. If your dog has a sensitive stomach, plain <a href="/dog-nutrition/can-dogs-eat-rice/">white rice</a> or <a href="/dog-nutrition/can-dogs-eat-cucumber/">cucumber</a> are gentler choices, and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers portion basics. For a full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>
        """,
        "faq": [
            ("Can dogs eat plain popcorn?", "Yes — plain air-popped popcorn with no butter, salt, or sugar is a safe, low-calorie treat for most dogs."),
            ("Why are unpopped kernels dangerous?", "They are a choking hazard and can crack or break teeth, so pick them all out before sharing popcorn with a dog."),
            ("Can dogs eat buttered or salted popcorn?", "Butter adds fat a dog does not need and too much salt is harmful, so plain air-popped popcorn is the only safe choice."),
            ("Is caramel or chocolate popcorn safe?", "No — caramel and chocolate coatings add sugar and, if sugar-free, may contain xylitol, which is highly toxic to dogs."),
            ("How much popcorn can a dog have?", "Keep it under about 10% of daily calories: a few pieces for toy dogs, up to a cup for large dogs, only occasionally."),
            ("Can puppies eat popcorn?", "Plain air-popped popcorn is not toxic, but the kernel choking risk is higher for small puppies, so it is safer to skip."),
            ("Is popcorn good for dogs?", "It is a light, low-calorie nibble with a little fiber, but it is a treat, not a nutrition source — keep it occasional."),
            ("What if my dog ate buttered popcorn?", "A small amount will likely be fine, but large amounts of fat and salt can upset the stomach; watch for vomiting and call your vet if it persists."),
        ],
        "related": ["can-dogs-eat-rice", "can-dogs-eat-cucumber", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-honey",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Honey? Yes — in Tiny Amounts",
        "url": "/dog-nutrition/can-dogs-eat-honey/",
        "description": "Plain honey is safe for dogs in tiny amounts, but it is sugar with few real benefits. Why puppies and diabetic dogs should skip it, and exactly how much is safe.",
        "lede": "Yes — a lick of plain honey is not toxic to dogs, but it is essentially sugar, so it belongs in the 'tiny treat' category. The two dogs who should skip it entirely are puppies under a year and diabetic dogs.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is honey safe for dogs?</h2>
        <p>Plain honey is not toxic to dogs, and a small dab now and then will not hurt a healthy adult dog. But honey is mostly sugar — about 17 g in a single tablespoon — so it is a treat, not a health food. Any 'immune boost' or 'allergy cure' claims you see online are not backed by veterinary evidence; think of honey as a sweet occasional nibble, nothing more.</p>

        <h2>The two dogs who should skip honey</h2>
        <div class="callout warn">Two groups should not eat honey. Puppies under about 12 months: their gut is not mature enough to handle the <i>Clostridium botulinum</i> spores honey can contain, which can cause infant botulism. And diabetic dogs: honey spikes blood sugar fast. For both, honey is off the menu.</div>

        <h2>The botulism question, explained properly</h2>
        <p>The puppy warning on this page is borrowed from human paediatrics, and it is worth being straight about that, because the borrowed rule is more conservative than the evidence for dogs strictly requires.</p>
        <p>Honey can contain <em>Clostridium botulinum</em> spores — surveys typically find them in a small percentage of samples. The spores themselves are harmless. The danger is germination: in the right environment, anaerobic and low-acid, they wake up and produce toxin in the gut.</p>
        <p>Human infants under 12 months are the classic risk group because their gut flora is still assembling and their stomach acid is relatively weak, so swallowed spores can colonise and produce toxin <em>in situ</em>. Adults, and adult dogs, have both barriers working: a stomach at pH 1–2 and a mature, competitive gut microbiome. In dogs, clinical botulism is rare and almost always traced to eating pre-formed toxin from carrion, not to spores in honey.</p>
        <p>So why keep the warning? Because <strong>there is no equivalent study establishing a safe age for dogs</strong>, and the cost of being wrong is high. The 12-month line is the human number applied to a canine question with no canine data. That is a defensible precaution, not a proven threshold — and it is worth saying so rather than implying a study exists.</p>
        <p>For adult dogs the realistic ceiling is sugar, not spores. Honey is about 82% sugar by weight, which is also why it never spoils: the sugar concentration is too high for bacteria to grow in the jar. Your dog's gut does not share that protection, which is why a tablespoon is a treat and the jar is not a bowl.</p>

        <h2>Honey nutrition at a glance</h2>
        <p>For scale, here is roughly what is in one tablespoon of honey (about 21 g):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per tablespoon</th></tr>
          <tr><td>Calories</td><td>~64 kcal</td></tr>
          <tr><td>Sugar</td><td>~17 g</td></tr>
          <tr><td>Protein</td><td>~0.1 g</td></tr>
          <tr><td>Fat</td><td>~0 g</td></tr>
        </table>
        <p>Almost pure sugar is why honey is a rare treat, not a daily drizzle — the calories add up fast for a small dog.</p>

        <h2>How much honey is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>A dab (1/4 teaspoon or less)</td></tr>
          <tr><td>5–15 kg</td><td>Up to 1/2 teaspoon</td></tr>
          <tr><td>15–30 kg</td><td>Up to 1 teaspoon</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1–2 teaspoons, occasionally</td></tr>
        </table>

        <h2>How to serve honey</h2>
        <ul>
          <li>Plain, with nothing added — no sweeteners, no mix-ins.</li>
          <li>A tiny dab can help a pill go down if your dog is a fussy taker (check with your vet first).</li>
          <li>Raw honey carries the same puppy caution, so keep it away from young dogs.</li>
        </ul>

        <h2>Are there risks?</h2>
        <p>Beyond sugar weight gain and tooth decay from regular use, the only real danger is the puppy botulism risk above and any honey blended with artificial sweeteners — which can include xylitol, highly toxic to dogs. Plain honey only, and never for puppies or diabetic dogs. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>

        <h2>Can puppies eat honey?</h2>
        <p>No — not under about 12 months. Their immature digestive system cannot be trusted with <i>C. botulinum</i> spores. Wait until adulthood, and even then keep it to a rare dab.</p>

        <h2>When honey isn't the answer</h2>
        <p>Honey will not cure allergies or coat conditions, and it is not a substitute for balanced food. If your dog has persistent skin, weight, or gut issues, our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> and a chat with your vet beat a honey jar every time. Plain <a href="/dog-nutrition/can-dogs-eat-pumpkin/">pumpkin</a> is a far better everyday topper for most dogs.</p>
        """,
        "faq": [
            ("Can dogs eat honey?", "Yes — plain honey is not toxic and a tiny amount is fine for a healthy adult dog, but it is mostly sugar, so keep it a rare treat."),
            ("Why can't puppies eat honey?", "Puppies under about 12 months have immature guts that cannot handle Clostridium botulinum spores honey can contain, risking infant botulism."),
            ("Can diabetic dogs eat honey?", "No — honey spikes blood sugar quickly, so diabetic dogs should avoid it entirely."),
            ("Is honey good for dogs' allergies?", "No proven veterinary benefit — honey is sugar, not a cure; any allergy claims are unsubstantiated."),
            ("How much honey can a dog have?", "Keep it tiny: a dab for toy dogs, up to a teaspoon or two for large dogs, only occasionally, under 10% of daily calories."),
            ("Can honey help my dog take a pill?", "A tiny dab can help a fussy dog swallow a pill, but check with your vet first and use plain honey only."),
            ("Is raw honey safe for dogs?", "For adult dogs yes, but it carries the same puppy botulism caution, so keep raw honey away from young dogs."),
            ("What if honey has sweeteners added?", "Avoid any honey with added sweeteners, which can include xylitol — highly toxic to dogs. Plain honey only."),
        ],
        "related": ["can-dogs-eat-pumpkin", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-yogurt",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Yogurt? Yes — Plain and Unsweetened",
        "url": "/dog-nutrition/can-dogs-eat-yogurt/",
        "description": "Plain unsweetened yogurt is a safe probiotic treat for many dogs, but lactose intolerance and xylitol are the catches. How to choose it and how much to feed.",
        "lede": "Yes — plain, unsweetened yogurt is a safe, gut-friendly treat for many dogs, thanks to lower lactose than milk and live cultures. The catches are lactose intolerance and, above all, any yogurt sweetened with xylitol.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is yogurt safe for dogs?</h2>
        <p>Plain, unsweetened yogurt is not toxic to dogs and is a reasonable occasional treat. Because the live cultures break down much of the lactose, yogurt is easier on the gut than plain milk, and it brings a little protein and calcium plus probiotics. But many dogs are still at least mildly lactose intolerant, so start with a small amount and watch the results.</p>

        <h2>How to choose the right yogurt</h2>
        <ul>
          <li><b>Plain:</b> no added sugar, no fruit, no flavoring.</li>
          <li><b>Unsweetened:</b> never any product with xylitol or other artificial sweeteners — xylitol is highly toxic to dogs.</li>
          <li><b>Greek is best:</b> strained yogurt is thicker and even lower in lactose, so it suits more dogs.</li>
          <li><b>Avoid:</b> flavored, 'light', or diet yogurts — they are the ones most likely to hide xylitol or sugar alcohols.</li>
        </ul>
        <div class="callout warn">The single most important rule: the yogurt must contain no xylitol. Check the label every time, because a 'sugar-free' yogurt can be deadly for a dog.</div>

        <h2>Greek vs regular: the lactose difference in numbers</h2>
        <p>The advice to "choose Greek" usually comes without a reason. The reason is straining: Greek yogurt is regular yogurt with the whey drained off, and whey is where most of the lactose sits.</p>
        <table>
          <thead><tr><th>Per 100 g</th><th>Regular plain yogurt</th><th>Greek (strained)</th></tr></thead>
          <tbody>
            <tr><td>Lactose</td><td>~4.5–5 g</td><td>~3–4 g</td></tr>
            <tr><td>Protein</td><td>~3.5–4 g</td><td>~9–10 g</td></tr>
            <tr><td>Calcium</td><td>~120 mg</td><td>~110 mg</td></tr>
            <tr><td>Texture</td><td>Loose</td><td>Thick</td></tr>
          </tbody>
        </table>
        <p>So Greek yogurt cuts lactose by roughly a quarter to a third while nearly tripling the protein. For a dog that gets loose stool from ordinary yogurt, that difference is often enough to make Greek tolerable. It is not lactose-free, though — for a genuinely sensitive dog, lactose-free yogurt or a canine probiotic is the better answer.</p>
        <p>Two adjacent products come up constantly. <strong>Kefir</strong> is fermented with a broader mix of cultures and is often pitched as "better than yogurt" — but it carries slightly more lactose and, depending on fermentation time, up to 1–2% alcohol. Harmless in a spoonful, worth knowing before you pour it over a bowl. <strong>Frozen yogurt</strong> belongs in a different category entirely: the commercial kind is usually full-fat, heavily sweetened, and sometimes sugar-free with xylitol — which turns it from a dairy treat into a potential emergency.</p>
        <p>One claim worth downgrading: <strong>"live cultures" do not reliably colonise a dog's gut.</strong> The strains in supermarket yogurt are chosen for humans, and while some — <em>Bifidobacterium animalis</em>, certain <em>Lactobacillus</em> — appear in canine products too, the evidence that a spoonful of human yogurt shifts a dog's microbiome is thin. If you are using yogurt for gut support, you are mostly getting a palatable, mildly probiotic-ish topper. If a vet has recommended probiotics for a real digestive issue, use a product formulated and dosed for dogs.</p>

        <h2>Yogurt nutrition at a glance</h2>
        <p>For scale, here is roughly what is in 100 g of plain low-fat yogurt:</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per 100 g</th></tr>
          <tr><td>Calories</td><td>~59 kcal</td></tr>
          <tr><td>Protein</td><td>~10 g</td></tr>
          <tr><td>Fat</td><td>~1.5 g</td></tr>
          <tr><td>Sugar (natural)</td><td>~3–4 g</td></tr>
          <tr><td>Calcium</td><td>~110 mg</td></tr>
        </table>
        <p>Modest protein and calcium with low natural sugar make plain yogurt a decent occasional topper — once you rule out sweetener and lactose issues.</p>

        <h2>How much yogurt is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1 teaspoon</td></tr>
          <tr><td>5–15 kg</td><td>1–2 tablespoons</td></tr>
          <tr><td>15–30 kg</td><td>2–4 tablespoons</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/4 cup, occasionally</td></tr>
        </table>

        <h2>How to serve yogurt</h2>
        <ul>
          <li>Offer a plain spoonful, or freeze dollops for a cool treat.</li>
          <li>Use it to hide a pill for a fussy taker (vet approval first).</li>
          <li>Stick to plain — no granola, no honey drizzle, no fruit mix-ins.</li>
        </ul>

        <h2>Are there risks?</h2>
        <p>The two real catches: xylitol-sweetened yogurt is an emergency, and lactose-intolerant dogs may get gas or diarrhea. If your dog reacts badly, stop and switch to a non-dairy option. For the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>. Note that <a href="/dog-nutrition/can-dogs-eat-milk/">milk</a> is higher in lactose, so yogurt is usually the gentler dairy choice.</p>

        <h2>Can puppies eat yogurt?</h2>
        <p>A small amount of plain yogurt is not toxic to puppies, but their guts are sensitive, so keep portions tiny and watch for loose stools. Plain pumpkin or a vet-recommended puppy food is a safer everyday choice.</p>

        <h2>When yogurt isn't the answer</h2>
        <p>Yogurt is a fun occasional topper, not a probiotic cure. If your dog has ongoing digestive trouble, our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> and a vet visit beat a yogurt tub. Persistent diarrhea, vomiting, or bloating needs a professional, not dairy.</p>
        """,
        "faq": [
            ("Can dogs eat plain yogurt?", "Yes — plain, unsweetened yogurt is a safe occasional treat for many dogs and is easier to digest than milk thanks to lower lactose and live cultures."),
            ("Is Greek yogurt better for dogs?", "Greek yogurt is strained and even lower in lactose, so it suits more dogs; just keep it plain and unsweetened."),
            ("Why must yogurt have no xylitol?", "Xylitol is highly toxic to dogs and can cause a fatal blood-sugar crash; always check the label and avoid any 'sugar-free' yogurt."),
            ("Can lactose-intolerant dogs eat yogurt?", "Many can tolerate small amounts because cultures lower the lactose, but some still get gas or diarrhea — start tiny and watch."),
            ("How much yogurt can a dog have?", "Keep it under 10% of daily calories: a teaspoon for toy dogs, up to 1/4 cup for large dogs, only occasionally."),
            ("Can dogs eat flavored or fruit yogurt?", "No — flavored and 'light' yogurts often hide sugar or xylitol; stick to plain, unsweetened yogurt only."),
            ("Can puppies eat yogurt?", "A small amount of plain yogurt is not toxic, but puppy guts are sensitive, so keep portions tiny and watch for loose stools."),
            ("Is yogurt a probiotic cure for dogs?", "No — it is a fun occasional topper, not a treatment; ongoing gut issues need a vet, not a yogurt tub."),
        ],
        "related": ["can-dogs-eat-milk", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-salmon",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Salmon? Yes — Cooked, Never Raw",
        "url": "/dog-nutrition/can-dogs-eat-salmon/",
        "description": "Cooked salmon is a safe, omega-3-rich dog food, but raw salmon can carry a deadly parasite. Why to cook it plainly, debone it, and skip salt and seasoning.",
        "lede": "Yes — cooked salmon is one of the best fish you can offer a dog, packed with omega-3s and lean protein. The one hard rule: never feed it raw, because raw salmon can carry a parasite that is fatal to dogs.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is salmon good for dogs?</h2>
        <p>Fully cooked salmon is excellent for dogs. It is a rich source of omega-3 fatty acids, which support skin, coat, and joint health, plus high-quality lean protein. Many premium dog foods use salmon as the headline ingredient for good reason. The benefits are real — as long as it is cooked and plainly prepared.</p>

        <h2>The danger: raw salmon</h2>
        <div class="callout warn">Never feed a dog raw salmon (or raw trout). In parts of the Pacific Northwest, wild salmon can carry a parasite, <i>Nanophyetus salmincola</i>, that harbors a bacterium causing salmon poisoning disease — fatal to dogs if untreated, though it does not affect people. Cooking kills both the parasite and the bacterium. Raw fish elsewhere also risks ordinary parasites and bacteria, so cook it every time.</div>

        <h2>Salmon poisoning: the seven-day window and the freeze that prevents it</h2>
        <p>Salmon poisoning disease deserves more than the one sentence most pages give it, because it is one of the few food risks that is <strong>geographically specific</strong> — you either live in the risk zone or you do not.</p>
        <p>The disease is caused by <em>Neorickettsia helminthoeca</em>, a bacterium carried inside a fluke that lives in a particular river snail. The snail releases the fluke, the fluke infects salmon and trout, and a dog that eats the raw fish gets both. The snail only exists along the Pacific coast of North America, roughly from northern California to Alaska. Feed raw salmon in Shanghai or Lisbon and this specific disease is not on the table.</p>
        <p>Where it does exist, the numbers are grim: <strong>untreated mortality runs as high as 90%</strong>, with death typically 7 to 10 days after the meal. The tell is the delay — nothing happens for 5 to 7 days, then fever of 40–41 °C, vomiting, bloody diarrhea, swollen lymph nodes and rapid weight loss. A dog that ate raw salmon a week ago and is now febrile is a textbook case, and it is treatable with antibiotics if caught early.</p>
        <p>Prevention has an exact answer, and it is colder and longer than most people assume:</p>
        <table>
          <thead><tr><th>Method</th><th>Temperature</th><th>Time</th></tr></thead>
          <tbody>
            <tr><td>Freezer, standard home setting</td><td>−20 °C (−4 °F)</td><td>7 days</td></tr>
            <tr><td>Freezer, fast-freeze / blast</td><td>−35 °C (−31 °F)</td><td>15 hours</td></tr>
            <tr><td>Domestic fridge freezer at −18 °C</td><td>−18 °C (0 °F)</td><td>Not reliably sufficient</td></tr>
          </tbody>
        </table>
        <p>That last row is where people go wrong. A normal −18 °C freezer drawer is not the same as a −20 °C deep freeze, and "I froze it for two days" does not meet the standard. If you feed raw fish anywhere in the Pacific Northwest, the freezer has to be cold enough and the fish has to stay in it for a full week.</p>
        <p>Outside that region, raw fish still carries ordinary parasites — <em>Anisakis</em> among them — plus bacteria. Which is why the simple rule holds everywhere: <strong>cook it.</strong> Ten minutes in a pan removes every one of these problems at once.</p>

        <h2>Salmon nutrition at a glance</h2>
        <p>For scale, here is roughly what is in 100 g of cooked salmon (about one small fillet piece):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per 100 g cooked</th></tr>
          <tr><td>Calories</td><td>~208 kcal</td></tr>
          <tr><td>Protein</td><td>~20 g</td></tr>
          <tr><td>Fat</td><td>~13 g</td></tr>
          <tr><td>Omega-3</td><td>~1.5–2.5 g</td></tr>
        </table>
        <p>High protein and omega-3 with moderate fat are why cooked salmon is a standout topper, not just a treat.</p>

        <h2>How much salmon is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1–2 small flakes (1 tablespoon)</td></tr>
          <tr><td>5–15 kg</td><td>2–3 tablespoons</td></tr>
          <tr><td>15–30 kg</td><td>1/4 cup flaked</td></tr>
          <tr><td>30 kg and up</td><td>1/4–1/2 cup, occasionally</td></tr>
        </table>

        <h2>How to serve salmon</h2>
        <ul>
          <li>Always cook it through — baked, steamed, or poached. No raw.</li>
          <li>Remove every bone; even small pin bones can choke or splinter.</li>
          <li>No salt, oil, garlic, onion, or seasoning — plain is the rule.</li>
          <li>Skip smoked salmon: it is far too salty for a dog.</li>
        </ul>

        <h2>Can puppies eat salmon?</h2>
        <p>Yes — cooked, deboned, plain salmon is a healthy protein for puppies in small amounts. It is gentler than many meats and supports growing coats and brains.</p>

        <h2>Are there risks?</h2>
        <p>Beyond raw salmon, the catches are bones and rich skin (high fat can trigger pancreatitis in sensitive dogs), plus any salmon prepared with garlic, onion, salt, or oil. Canned salmon is acceptable if it is in water with no salt added and bones removed. For more safe proteins, see our <a href="/dog-nutrition/can-dogs-eat-chicken/">chicken guide</a> and <a href="/dog-nutrition/can-dogs-eat-shrimp/">shrimp guide</a>.</p>

        <h2>When salmon isn't the answer</h2>
        <p>Salmon is a healthy occasional protein, not an everyday staple, and it does not replace balanced dog food. Dogs with pancreatitis or fish allergies should skip it. If your dog shows vomiting, diarrhea, or lethargy after eating fish, our <a href="/dog-health/dog-vomiting-causes/">vomiting guide</a> explains what is urgent, and a vet visit beats another fillet.</p>
        """,
        "faq": [
            ("Can dogs eat salmon?", "Yes — cooked, deboned, plain salmon is a healthy, omega-3-rich protein for dogs; it is a common premium dog-food ingredient."),
            ("Why can't dogs eat raw salmon?", "Raw salmon can carry a parasite that causes salmon poisoning disease, fatal to dogs if untreated; cooking kills it. Raw fish also risks other parasites and bacteria."),
            ("Is salmon good for a dog's coat and skin?", "Yes — the omega-3s in cooked salmon support skin, coat, and joint health, which is why salmon leads many quality dog foods."),
            ("How much salmon can a dog eat?", "Keep it occasional, under about 10% of daily calories: a tablespoon for toy dogs, up to 1/2 cup for large dogs."),
            ("Can dogs eat smoked or canned salmon?", "Smoked salmon is too salty; canned is OK only if packed in water with no salt and bones removed."),
            ("Can puppies eat salmon?", "Yes — cooked, deboned, plain salmon is a healthy protein for puppies in small amounts."),
            ("Can dogs eat salmon skin?", "It is fatty and can trigger pancreatitis in sensitive dogs, so it is best removed; plain cooked flesh is the safer choice."),
            ("What if my dog ate raw salmon?", "Contact a veterinarian promptly — raw salmon can cause salmon poisoning disease, which is serious but treatable if caught early."),
        ],
        "related": ["can-dogs-eat-chicken", "can-dogs-eat-shrimp", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Salmon Poisoning Disease",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-shrimp",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Shrimp? Yes — Cooked and Peeled",
        "url": "/dog-nutrition/can-dogs-eat-shrimp/",
        "description": "Cooked, peeled shrimp is a safe, low-fat, high-protein dog treat, but raw shrimp and shells are the real risks. How to serve it plain and how much is safe.",
        "lede": "Yes — cooked, peeled shrimp is a lean, protein-rich treat many dogs love. The rules are simple: cook it, peel it, and skip the garlic butter and frying that make shrimp dangerous.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Is shrimp safe for dogs?</h2>
        <p>Plain cooked shrimp is safe for dogs and is a genuinely lean protein — high in protein, very low in fat, and a useful source of vitamin B12 and selenium. For a dog watching its weight, shrimp is a better treat than most cheese or meat scraps. The problems come from how people usually eat it: raw, shell-on, or drowned in garlic butter.</p>

        <h2>The risks in a plate of shrimp</h2>
        <ul>
          <li><b>Raw shrimp:</b> can carry bacteria and is harder to digest; cook it through.</li>
          <li><b>Shells and tails:</b> sharp and a choking or gut-blocking hazard — always peel and remove the tail.</li>
          <li><b>Devein:</b> the dark intestinal tract is best removed for cleanliness.</li>
          <li><b>Garlic butter and frying:</b> butter adds fat a dog does not need and garlic is toxic; fried, breaded shrimp is off the menu.</li>
        </ul>
        <div class="callout warn">Never feed a dog raw shrimp, shells, tails, or anything cooked with garlic, onion, butter, or heavy oil. Plain boiled or steamed shrimp, peeled, is the only safe way.</div>

        <h2>Two things the label will not tell you</h2>
        <p>Shrimp looks like the simplest protein in the freezer aisle. Two details make it less simple than it appears.</p>
        <p><strong>1. Frozen shrimp is often soaked in phosphate.</strong> Much of the frozen shrimp sold worldwide is treated with sodium tripolyphosphate (STPP), a water-retention agent that keeps the flesh plump and stops it drying out in the bag. It also adds sodium — plain raw shrimp carries about 110 mg per 100 g, while STPP-treated frozen shrimp can run two to four times that.</p>
        <table>
          <thead><tr><th>Shrimp (per 100 g)</th><th>Sodium</th><th>For a 10 kg dog (daily need ~200 mg)</th></tr></thead>
          <tbody>
            <tr><td>Fresh raw shrimp, untreated</td><td>~110 mg</td><td>Half a day</td></tr>
            <tr><td>Frozen, STPP-treated</td><td>~200–400 mg</td><td>1–2 days</td></tr>
            <tr><td>Pre-cooked, salted</td><td>~300–500 mg</td><td>1.5–2.5 days</td></tr>
            <tr><td>Breaded or tempura</td><td>~500 mg plus fat</td><td>Off the menu entirely</td></tr>
          </tbody>
        </table>
        <p>You cannot see phosphate on most labels because it is treated as a processing aid rather than an ingredient in some jurisdictions. The clue is the texture: STPP shrimp feel unnaturally firm and release a lot of water in the pan. If you feed shrimp regularly, untreated or fresh is the better buy.</p>
        <p><strong>2. The cholesterol number is not a reason to avoid shrimp.</strong> You will see 189 mg per 100 g and assume it matters, because it would for a person watching their cholesterol. Dogs are not small people in this respect: dietary cholesterol has a much smaller effect on canine blood lipids, and the concern in most dogs is total calories and fat, not cholesterol. Shrimp has 0.3 g of fat per 100 g — one of the leanest treats on this site. For a dog with pancreatitis, that low fat number is the relevant one, and it counts in shrimp's favour.</p>

        <h2>Shrimp nutrition at a glance</h2>
        <p>For scale, here is roughly what is in 100 g of cooked shrimp (about 4–5 medium shrimp):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per 100 g cooked</th></tr>
          <tr><td>Calories</td><td>~99 kcal</td></tr>
          <tr><td>Protein</td><td>~24 g</td></tr>
          <tr><td>Fat</td><td>~0.3 g</td></tr>
          <tr><td>Cholesterol</td><td>~189 mg</td></tr>
        </table>
        <p>Very high protein, very low fat — that is why shrimp is a great lean treat, in moderation.</p>

        <h2>How much shrimp is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1 small shrimp, chopped</td></tr>
          <tr><td>5–15 kg</td><td>2–3 small shrimp</td></tr>
          <tr><td>15–30 kg</td><td>4–5 medium shrimp</td></tr>
          <tr><td>30 kg and up</td><td>Up to 6–7 medium shrimp, occasionally</td></tr>
        </table>

        <h2>How to serve shrimp</h2>
        <ul>
          <li>Boil or steam plain, with no salt, butter, or seasoning.</li>
          <li>Peel completely and remove the tail and vein.</li>
          <li>Chop for small dogs so nothing is a choking lump.</li>
        </ul>

        <h2>Can puppies eat shrimp?</h2>
        <p>Cooked, peeled shrimp is not toxic to puppies, but the choking risk from shells is higher for small mouths, so keep portions tiny and always chop and peel thoroughly.</p>

        <h2>Are there risks?</h2>
        <p>The main risks are shells, raw shrimp, and garlic-butter or fried preparation. Shrimp is also a shellfish, so a small number of dogs are allergic — introduce one piece and watch for itching, swelling, or digestive upset. For another lean protein, see our <a href="/dog-nutrition/can-dogs-eat-salmon/">salmon guide</a>; for a full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>

        <h2>When shrimp isn't the answer</h2>
        <p>Shrimp is a fun, lean occasional treat, not a nutrition source or a meal. Dogs with shellfish allergy or pancreatitis should skip it. If your dog shows signs of an allergic reaction — face swelling, hives, trouble breathing — that is an emergency; call your vet. Otherwise, our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers everyday portions.</p>
        """,
        "faq": [
            ("Can dogs eat shrimp?", "Yes — cooked, peeled shrimp is a safe, lean, high-protein treat for most dogs; it is low in fat and a good source of vitamin B12."),
            ("Why must shrimp be cooked and peeled?", "Raw shrimp can carry bacteria, and shells or tails are a choking and gut-blocking hazard, so always cook and peel it completely."),
            ("Can dogs eat shrimp with garlic butter?", "No — garlic is toxic to dogs and butter adds unneeded fat; only plain boiled or steamed shrimp is safe."),
            ("How much shrimp can a dog have?", "Keep it occasional, under about 10% of daily calories: one small shrimp for toy dogs, up to 6–7 for large dogs."),
            ("Can puppies eat shrimp?", "Cooked, peeled shrimp is not toxic, but the shell choking risk is higher for small puppies, so keep portions tiny and chop finely."),
            ("Can dogs be allergic to shrimp?", "Yes — shellfish allergy is possible; introduce one piece and watch for itching, swelling, or digestive upset."),
            ("Is fried or breaded shrimp safe?", "No — the frying, breading, and seasonings add fat and often garlic or onion, so skip it entirely."),
            ("What if my dog ate raw shrimp?", "Watch for vomiting or diarrhea; if symptoms appear or your dog seems unwell, contact your vet. Cooked shrimp only going forward."),
        ],
        "related": ["can-dogs-eat-salmon", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-peas",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Peas? Yes — a Healthy, Low-Fat Veggie",
        "url": "/dog-nutrition/can-dogs-eat-peas/",
        "description": "Plain peas are a safe, low-fat, fiber-rich veggie for dogs, but canned peas are too salty and the pods can choke. How to serve them and how much is safe.",
        "lede": "Yes — plain peas are a safe, low-calorie, fiber-rich vegetable that many dogs enjoy, and they show up in plenty of quality dog foods. The catches are canned peas (too much salt) and whole pods, which can choke a small dog.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Are peas good for dogs?</h2>
        <p>Green peas are a healthy, low-fat treat for dogs. They bring fiber, a surprising amount of plant protein, and vitamins like K and C plus thiamin. Because they are low in calories, they are a good crunchy option for dogs watching their weight — and they are a common, well-tolerated ingredient in premium dog foods.</p>

        <h2>The catches: canned peas and pods</h2>
        <ul>
          <li><b>Canned peas:</b> almost always packed in salt, so the sodium is too high for a dog. Use fresh or frozen instead.</li>
          <li><b>Pods and strings:</b> snow or sugar-snap pea pods can be a choking or gut hazard for small dogs — shell them or cut into tiny pieces.</li>
          <li><b>Raw garden peas:</b> fine in small amounts, though cooking or thawing makes them easier to digest.</li>
        </ul>
        <div class="callout">Frozen peas straight from the bag, thawed, are one of the easiest safe veggies — no salt, no prep beyond a rinse.</div>

        <h2>Do peas cause gout in dogs? Almost never — here is why</h2>
        <p>Search "peas and purines" and you will find warnings about gout, borrowed wholesale from human nutrition writing. For dogs, the warning rests on a fact that does not apply to them.</p>
        <p>Purines from food are broken down into uric acid. In humans, uric acid accumulates because we lost a working copy of the <em>urate oxidase</em> gene somewhere in our evolutionary past — the enzyme that turns uric acid into allantoin, which dissolves far more readily and leaves the body easily. Most other mammals, dogs included, still have it. A dog's liver converts uric acid onward instead of letting it crystallise in joints.</p>
        <p>Gout — the painful joint crystallisation that makes purine-rich food a real concern for people — is therefore <strong>rare in dogs to the point of being a curiosity</strong>, and when it does occur it is tied to an inherited urate-handling defect, not to dinner.</p>
        <p>The exception worth knowing: a handful of breeds carry exactly that defect. <strong>Dalmatians</strong> are the classic case — a liver transport quirk means their uric acid handling differs from other dogs — and English Bulldogs and Black Russian Terriers have their own inherited risk of urate stones. For those dogs, purine load is a genuine conversation to have with a vet.</p>
        <p>For every other dog, peas are not a purine problem. They are a fibre and protein problem in the good sense: useful volume, cheap calories, and a texture most dogs enjoy. If your dog is a Dalmatian or has a history of urate stones, keep peas occasional. Otherwise the gout warning on the internet is not about your dog.</p>

        <h2>Peas nutrition at a glance</h2>
        <p>For scale, here is roughly what is in 100 g of cooked green peas (about half a cup):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per 100 g cooked</th></tr>
          <tr><td>Calories</td><td>~81 kcal</td></tr>
          <tr><td>Protein</td><td>~5 g</td></tr>
          <tr><td>Carbohydrate</td><td>~14 g</td></tr>
          <tr><td>Fiber</td><td>~5 g</td></tr>
          <tr><td>Vitamin C</td><td>small amount</td></tr>
        </table>
        <p>Low calorie, decent fiber and protein are why peas are a smart light treat, not a nutrition gap-filler.</p>

        <h2>How much peas is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1 tablespoon, mashed or whole</td></tr>
          <tr><td>5–15 kg</td><td>2–3 tablespoons</td></tr>
          <tr><td>15–30 kg</td><td>1/4 cup</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/3 cup, occasionally</td></tr>
        </table>

        <h2>How to serve peas</h2>
        <ul>
          <li>Fresh cooked or thawed frozen, plain — no salt, butter, or oil.</li>
          <li>Shell snow/sugar-snap peas and cut pods small for toy breeds.</li>
          <li>Mash for very small dogs so nothing is a choking lump.</li>
        </ul>

        <h2>Can puppies eat peas?</h2>
        <p>Yes — plain peas are not toxic to puppies and make a low-calorie training treat, but keep portions tiny and mash them for small breeds.</p>

        <h2>Are there risks?</h2>
        <p>Peas are low-risk, but they can cause gas in some dogs, and canned peas are too salty. A small number of dogs with kidney issues are sometimes advised to limit certain legumes, so check with your vet if that applies. For another gentle veggie, see our <a href="/dog-nutrition/can-dogs-eat-green-beans/">green beans guide</a>; for the full list of dangerous additions, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>

        <h2>When peas aren't the answer</h2>
        <p>Peas are a fun, healthy occasional veggie, not a meal. If your dog has persistent gas, bloating, or kidney concerns, our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> and a vet visit beat a bag of frozen peas. Persistent vomiting or a painful belly needs a professional, not more vegetables.</p>
        """,
        "faq": [
            ("Can dogs eat peas?", "Yes — plain green peas are a safe, low-fat, fiber-rich treat for most dogs and are a common ingredient in quality dog foods."),
            ("Can dogs eat canned peas?", "Avoid them — canned peas are packed in too much salt for a dog; use fresh or frozen peas instead."),
            ("Can dogs eat pea pods?", "Snow or sugar-snap pods can choke small dogs, so shell them or cut tiny; the peas inside are the safe part."),
            ("Are frozen peas safe for dogs?", "Yes — thawed frozen peas are one of the easiest safe veggies, with no salt and minimal prep."),
            ("How much peas can a dog have?", "Keep it occasional, under about 10% of daily calories: a tablespoon for toy dogs, up to 1/3 cup for large dogs."),
            ("Can puppies eat peas?", "Yes — plain peas are not toxic and make a low-calorie training treat, but keep portions tiny and mash for small breeds."),
            ("Do peas cause gas in dogs?", "Some dogs get gassy from peas; start small and watch, and limit them if your dog is prone to flatulence."),
            ("Are peas bad for dogs with kidney issues?", "A vet may advise limiting certain legumes for some kidney conditions, so check with your vet if that applies."),
        ],
        "related": ["can-dogs-eat-green-beans", "can-dogs-eat-cucumber", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-corn",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Corn? Yes — the Kernels, Not the Cob",
        "url": "/dog-nutrition/can-dogs-eat-corn/",
        "description": "Plain cooked corn kernels are safe for dogs, but the cob is a dangerous choking and blockage risk. Why to skip butter and never let a dog chew the cob.",
        "lede": "Yes — plain cooked corn kernels are safe and show up in many dog foods, but the corn cob is a serious hazard: it does not digest and can block a dog's intestine, often needing surgery. Kernels yes, cob never.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Are corn kernels safe for dogs?</h2>
        <p>Plain cooked corn kernels are safe for dogs and are a common, well-tolerated carbohydrate in dog food. They offer some fiber and a little protein. The grain itself is not the problem — the cob is.</p>

        <h2>The cob is the real danger</h2>
        <div class="callout warn">Never let a dog chew or eat a corn cob. A cob does not break down in a dog's digestive tract and can cause a life-threatening intestinal blockage that often requires surgery. Dogs love to gulp them whole, so keep cobs in the trash, not the bowl.</div>

        <h2>Why a cob blocks a dog</h2>
        <p>Numbers make the risk concrete. A whole sweetcorn cob is 15–20 cm long and 4–5 cm across — wider than the small intestine of most dogs. Unlike a bone, it does not soften, splinter or dissolve. It arrives at the narrowest point of the bowel intact, and stops there.</p>
        <table>
          <thead><tr><th>Dog weight</th><th>Cob vs. intestine</th><th>Typical outcome</th></tr></thead>
          <tbody>
            <tr><td>Under 5 kg</td><td>Far too large to pass</td><td>Obstruction almost certain; surgery</td></tr>
            <tr><td>5–10 kg</td><td>Too large at the pylorus</td><td>Likely obstruction; surgery</td></tr>
            <tr><td>10–25 kg</td><td>May reach the small intestine intact</td><td>Obstruction possible; X-ray decides</td></tr>
            <tr><td>Over 25 kg</td><td>May pass in pieces</td><td>Still a risk; monitor 48 h</td></tr>
          </tbody>
        </table>
        <p>The veterinary pattern is consistent enough to be a cliché: a dog gulps a cob at a summer barbecue, seems normal for a day, then starts vomiting and refuses food. By the time surgery happens the bill is usually four figures — and the outcome is good only if the dog arrives before the bowel wall is damaged.</p>

        <h2>Corn nutrition at a glance</h2>
        <p>For scale, here is roughly what is in 100 g of cooked corn kernels (about half a cup):</p>
        <table>
          <tr><th style="text-align:left">Nutrient</th><th style="text-align:left">Per 100 g cooked</th></tr>
          <tr><td>Calories</td><td>~96 kcal</td></tr>
          <tr><td>Carbohydrate</td><td>~21 g</td></tr>
          <tr><td>Fiber</td><td>~2.4 g</td></tr>
          <tr><td>Protein</td><td>~3.4 g</td></tr>
        </table>
        <p>Mostly carbohydrate with a little fiber — corn is an energy treat, not a nutrition powerhouse, so keep it small.</p>

        <h2>How much corn is safe?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories. A sensible occasional amount by body weight:</p>
        <table>
          <tr><th style="text-align:left">Dog weight</th><th style="text-align:left">Safe occasional amount</th></tr>
          <tr><td>Under 5 kg (toy / small)</td><td>1–2 tablespoons kernels</td></tr>
          <tr><td>5–15 kg</td><td>2–3 tablespoons</td></tr>
          <tr><td>15–30 kg</td><td>1/4 cup kernels</td></tr>
          <tr><td>30 kg and up</td><td>Up to 1/3 cup, occasionally</td></tr>
        </table>

        <h2>How to serve corn</h2>
        <ul>
          <li>Cut the kernels off the cob first — never hand over the cob.</li>
          <li>Plain, cooked, with no butter, salt, or oil.</li>
          <li>Canned corn is fine only if it is no-salt-added; rinse it to cut sodium further.</li>
        </ul>

        <h2>Can puppies eat corn?</h2>
        <p>Plain cooked kernels (off the cob) are not toxic to puppies, but keep portions tiny and always remove every bit of cob.</p>

        <h2>Corn in dog food: filler or actual food?</h2>
        <p>Corn gets called "filler" online, and nutritionally that label is unfair. Whole ground corn is roughly 70% carbohydrate with about 8% protein and 3–4% fat, and it supplies linoleic acid and some B vitamins. Large pet-food makers use it because it is digestible, consistent and cheap — not because it is inert.</p>
        <p>Where corn does cause confusion is between two different problems:</p>
        <ul>
          <li><strong>Grain allergy</strong> — genuinely uncommon in dogs. When true food allergy occurs, the usual culprits are animal proteins such as beef, chicken and dairy, not corn.</li>
          <li><strong>Individual intolerance</strong> — real, but specific to one dog. It shows up as loose stool or itching and is diagnosed by an elimination diet, not by guessing from a label.</li>
        </ul>
        <p>If your dog is already on a corn-containing kibble and doing well, there is no reason to switch. If you are running an elimination trial, follow your vet's plan rather than a blog post.</p>

        <h2>Canned, frozen, or on the cob?</h2>
        <p>Canned sweetcorn is the most common way corn reaches a dog's bowl, and it is also the saltiest route: a 100 g serving can carry 200–300 mg of sodium, against a daily requirement of roughly 200 mg for a 10 kg dog. Rinse it well, or use plain frozen kernels cooked without salt.</p>
        <p>Corn on the cob handed to a dog is a different category entirely — see the section above. Cut the kernels off first, always, even for a large dog.</p>

        <h2>Are there risks?</h2>
        <p>The cob is the headline risk; beyond that, buttered or salted corn adds fat and sodium a dog does not need, and raw corn is harder to digest. Corn is also a common allergen, though true corn allergy in dogs is uncommon. For another plain-carb treat, see our <a href="/dog-nutrition/can-dogs-eat-rice/">rice guide</a>; for the full list of dangerous items, see our <a href="/dog-nutrition/foods-toxic-to-dogs/">toxic foods guide</a>.</p>

        <h2>When corn isn't the answer</h2>
        <p>Corn kernels are a small occasional treat, and the cob is never food. If your dog has vomiting, abdominal pain, or straining to poop after getting near a cob, that is an emergency — call your vet. Otherwise, our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> covers everyday portions.</p>
        """,
        "faq": [
            ("Can dogs eat corn?", "Yes — plain cooked corn kernels are safe and common in dog food; the problem is the cob, not the kernels."),
            ("Why is the corn cob dangerous?", "A cob does not digest and can block a dog's intestine, often requiring surgery — never let a dog chew or eat a cob."),
            ("Can dogs eat corn with butter or salt?", "Plain is best; butter adds fat and salt is harmful, so serve kernels with nothing added."),
            ("Can dogs eat canned corn?", "Yes only if it is no-salt-added; rinse it to cut sodium further, and never the cob."),
            ("How much corn can a dog have?", "Keep it occasional, under about 10% of daily calories: a tablespoon or two for small dogs, up to 1/3 cup for large dogs."),
            ("Can puppies eat corn?", "Plain cooked kernels off the cob are not toxic, but keep portions tiny and remove all cob completely."),
            ("Can dogs be allergic to corn?", "Corn allergy is uncommon but possible; if you see itching or digestive upset, stop and ask your vet."),
            ("What if my dog ate a corn cob?", "Call a veterinarian promptly — a swallowed cob can block the intestine and often needs surgery; do not wait for symptoms."),
        ],
        "related": ["can-dogs-eat-rice", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-oranges",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Oranges? Yes — Peeled, Seeded, by Weight",
        "url": "/dog-nutrition/can-dogs-eat-oranges/",
        "description": "Peeled, seeded orange flesh is a safe low-calorie dog treat. The vitamin C is pointless for dogs, and the peel and seeds carry oils you should keep away.",
        "lede": "Yes — peeled, seeded orange flesh is a safe, hydrating treat in small amounts. The vitamin C is a bonus dogs do not need, and the peel, pith and seeds are the part to keep well away.",
        "eyebrow": "DOG NUTRITION",
        "body": """
        <h2>Are oranges good for dogs?</h2>
        <p>The peeled, seeded flesh is safe for dogs in small amounts — the <a href="/dog-nutrition/foods-toxic-to-dogs/">ASPCA</a> lists citrus <em>fruit</em> as edible while warning about the plant material, and the American Kennel Club says oranges are "not toxic for dogs." The part worth slowing down for is not the flesh at all. Oranges are sugary, and the real hazard sits in the peel and seeds that most people hand over without thinking.</p>

        <h2>The vitamin C point — the bit almost every site gets wrong</h2>
        <p>Every "oranges are healthy for dogs" post leads with vitamin C. For dogs, that is a non-fact. The <a href="https://www.merckvetmanual.com/">Merck Veterinary Manual</a> is explicit: dogs and cats synthesize their own vitamin C in the liver and have <strong>no dietary requirement for it</strong>. So the 53 mg in a 100 g orange is a minor bonus at best, not a reason to feed oranges — and a reason never to buy a "vitamin C" dog treat.</p>
        <div class="callout">Orange flesh is a palatable, low-calorie snack. It is not a supplement, and it is not medicine. Treat it like a piece of apple, not like a multivitamin.</div>

        <h2>What is actually in an orange</h2>
        <p>For scale, here is roughly what is in 100 g of raw orange (USDA FoodData Central):</p>
        <table>
          <tr><th style="text-align:left">Per 100 g</th><th style="text-align:left">Amount</th></tr>
          <tr><td>Calories</td><td>~47 kcal</td></tr>
          <tr><td>Water</td><td>~87%</td></tr>
          <tr><td>Sugar (natural)</td><td>~9 g</td></tr>
          <tr><td>Fiber</td><td>~2.4 g</td></tr>
          <tr><td>Vitamin C</td><td>~53 mg (dogs make their own — moot)</td></tr>
          <tr><td>Potassium</td><td>~180 mg</td></tr>
        </table>
        <p>The water and fiber are the genuinely useful parts. The sugar is the reason to keep portions small, and the vitamin C is the reason not to make a fuss about it.</p>

        <h2>The part to keep away: peel, pith, seeds</h2>
        <p>This is where oranges differ from a benign treat. The peel, the white pith, and the seeds carry <strong>d-limonene, linalool and psoralens</strong> — the same essential oils and phototoxic compounds the ASPCA flags across the citrus family. In small amounts (a dog that licks a bit of peel) this means little more than a stomach upset. In larger amounts, concentrated citrus oil can cause vomiting, diarrhoea and, in the worst cases, central-nervous-system depression.</p>
        <div class="callout warn">Orange peel is not a fast poison, but it is the one part worth keeping away. It is also tough, hard to digest, and a known cause of intestinal blockage — so always peel completely, scrape off the pith, and remove every seed.</div>

        <h2>How much orange can a dog have?</h2>
        <p>Treats of any kind should stay under about 10% of a dog's daily calories — a rule the Merck Veterinary Manual states plainly. By body weight, a safe starting amount of peeled, seeded flesh:</p>
        <table>
          <thead><tr><th>Dog weight</th><th>Segments</th><th>Calories</th></tr></thead>
          <tbody>
            <tr><td>Under 5 kg (toy)</td><td>1/2 segment</td><td>~3</td></tr>
            <tr><td>5–10 kg (small)</td><td>1 segment</td><td>~6</td></tr>
            <tr><td>10–23 kg (medium)</td><td>1–2 segments</td><td>~9</td></tr>
            <tr><td>23–41 kg (large)</td><td>2 segments</td><td>~12</td></tr>
            <tr><td>Over 41 kg (giant)</td><td>up to 3 segments</td><td>~15</td></tr>
          </tbody>
        </table>
        <p>These are maximum amounts, not a daily target. Start with half the listed portion the first time, and watch for loose stool over the next 24 hours — the sugar and acid are what cause it.</p>

        <h2>Orange juice, and diabetic or overweight dogs</h2>
        <p>Juice removes the fiber and concentrates the sugar: a cup of orange juice carries about 21 g of sugar, versus ~9 g in the same weight of whole fruit. It is a poor choice for dogs — water is all they need to drink. Diabetic and overweight dogs should skip oranges entirely, or get a vet's OK first, because the natural sugar still counts.</p>

        <h2>Mandarins, clementines and tangerines</h2>
        <p>Same rules: peeled, seeded, small amounts. They are slightly sweeter, so keep portions a touch smaller and skip them for diabetic or overweight dogs. Avoid canned segments in syrup, which pile on added sugar.</p>

        <h2>What if my dog ate the peel?</h2>
        <p>A small nibble of peel is usually nothing more than a wait-and-see belly. Watch for vomiting, diarrhoea or lethargy over the next few hours, keep water available, and call a vet if signs appear or a large amount was eaten — especially for a small dog. Keep concentrated citrus essential oils, and any citrus-scented cleaner, well away from pets entirely. See <a href="/dog-nutrition/foods-toxic-to-dogs/">the toxic foods list</a> for the full picture, and our <a href="/dog-nutrition/how-much-to-feed-my-dog/">feeding guide</a> for portion basics.</p>
        """,
        "faq": [
            ("Can dogs eat oranges?", "Yes — peeled, seeded flesh is safe in small amounts. The fruit is edible; the peel, pith and seeds are the part to avoid."),
            ("Are oranges good for dogs because of vitamin C?", "No. The Merck Veterinary Manual states dogs synthesize their own vitamin C and have no dietary need for it. The vitamin C in an orange is a non-factor for dogs."),
            ("Can dogs eat orange peel?", "No. The peel holds d-limonene and psoralens that irritate the gut, and it is hard to digest and can block the intestine. Always peel completely."),
            ("Can dogs eat orange seeds?", "No — remove them. They are a choking item and carry the same oils as the peel."),
            ("How much orange can a dog eat?", "Keep treats under 10% of daily calories: half a segment for a toy dog, 1–2 segments for a medium dog, up to 3 for a giant. Start small the first time."),
            ("Can dogs drink orange juice?", "Not a good idea. Juice concentrates the sugar and loses the fiber; a cup has about 21 g of sugar. Water is enough."),
            ("Can diabetic dogs eat oranges?", "Best avoided because of the natural sugar, or cleared with a vet first."),
            ("Are mandarins and tangerines safe for dogs?", "Yes, peeled and seeded in small amounts — same rules as oranges, just a little sweeter."),
        ],
        "related": ["can-dogs-eat-apples", "can-dogs-eat-mango", "foods-toxic-to-dogs", "how-much-to-feed-my-dog"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Vitamin C and Food Hazards",
             "https://www.merckvetmanual.com/"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
            ("USDA FoodData Central — Raw Orange",
             "https://fdc.nal.usda.gov/"),
            ("American Kennel Club — Can Dogs Eat Oranges?",
             "https://www.akc.org/expert-advice/nutrition/can-dogs-eat-oranges/"),
        ],
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The canine nutrition specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-11-10",
        "disclaimer": "Nutrition information only; not a substitute for veterinary dietary advice, especially for dogs with health conditions.",
    },
    {
        "slug": "can-dogs-eat-onion",
        "url": "/dog-nutrition/can-dogs-eat-onion/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Onion? No — Even a Little Is Toxic",
        "description": "Onion is toxic to dogs in any form — raw, cooked, powdered, or in broth. It damages red blood cells and can cause fatal anemia. Learn the risks and next steps.",
        "lede": "No — onion is toxic to dogs in every form, with no safe dose. Its sulfur compounds destroy red blood cells and cause hemolytic anemia, often days after eating. Onion powder hiding in sauces and broths is the most common source.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>no</strong>. Onion is one of the most dangerous everyday
        foods for dogs. Unlike many "people foods" that are safe in moderation, onion has
        <strong>no safe dose</strong> — and the toxic compound survives cooking, frying, and
        even dehydration into powder.</p>

        <h2>Why onion is toxic to dogs</h2>
        <p>Onions belong to the <em>Allium</em> family (along with garlic, leeks, chives, and
        shallots). They contain sulfur compounds called <strong>organosulfides</strong> that,
        once absorbed, damage a dog's red blood cells. The cells become fragile and burst
        (a process called <em>hemolysis</em>), leading to <strong>hemolytic anemia</strong> —
        too few healthy red blood cells to carry oxygen.</p>
        <p>The damage is not instant. Symptoms can appear within a day, but often take
        <strong>2–4 days</strong> to show up, which is why owners frequently don't connect the
        illness to the food their dog ate days earlier.</p>

        <h2>Every form is dangerous</h2>
        <ul>
          <li><strong>Raw onion</strong> — whole, chopped, or in salads.</li>
          <li><strong>Cooked onion</strong> — sautéed, roasted, in soups or stews.</li>
          <li><strong>Onion powder</strong> — the sneakiest form; it is concentrated and hides in
            spice blends, gravy mixes, bouillon, and many packaged sauces.</li>
          <li><strong>Caramelized or fried onion</strong> — still toxic, just tastier to dogs.</li>
          <li><strong>Leftover scraps and table scraps</strong> — a single discarded slice can
            sicken a small dog.</li>
        </ul>
        <p>Cats are even more sensitive than dogs, but this page focuses on dogs.</p>

        <h2>How much onion is too much?</h2>
        <p>Veterinary toxicology references place the concerning dose around
        <strong>15–30 g of onion per kg of body weight</strong> (roughly 0.5–1 oz per 2.2 lb).
        That sounds like a lot — but onion powder is far more concentrated, and small dogs
        reach the danger zone with just a teaspoon of powder or a few bites of a sauced dish.</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Rough toxic amount (fresh)</th><th>Safe amount</th></tr></thead>
          <tbody>
            <tr><td>5 kg (11 lb)</td><td>~75–150 g (half a small onion)</td><td><strong>0 — none</strong></td></tr>
            <tr><td>10 kg (22 lb)</td><td>~150–300 g</td><td><strong>0 — none</strong></td></tr>
            <tr><td>20 kg (44 lb)</td><td>~300–600 g</td><td><strong>0 — none</strong></td></tr>
            <tr><td>30 kg (66 lb)</td><td>~450 g–900 g</td><td><strong>0 — none</strong></td></tr>
          </tbody>
        </table>
        <p class="note">Because powdered and cooked forms are concentrated and easy to
        over-serve, treat the safe amount as <strong>zero</strong> for every dog, of every size.</p>

        <h2>Signs of onion poisoning</h2>
        <p>Watch for these over the 2–4 days after exposure:</p>
        <ul>
          <li>Lethargy, weakness, or reluctance to move</li>
          <li>Pale or yellowish gums (signs of anemia)</li>
          <li>Rapid breathing or elevated heart rate</li>
          <li>Red or brown urine (broken red cells are being cleared)</li>
          <li>Vomiting, diarrhea, loss of appetite</li>
          <li>Collapse in severe cases</li>
        </ul>

        <h2>What to do if your dog ate onion</h2>
        <ol>
          <li><strong>Note what and how much</strong> — fresh, cooked, or powder, and roughly
            how many grams.</li>
          <li><strong>Call your veterinarian or an animal poison hotline immediately.</strong>
            Do not wait for symptoms; early treatment (induced vomiting, activated charcoal,
            IV fluids, and blood monitoring) works far better than waiting.</li>
          <li><strong>Bring the packaging</strong> if it was a packaged or powdered product so
            the clinic can assess concentration.</li>
          <li><strong>Do not induce vomiting at home</strong> unless a professional tells you to —
            it is unsafe in some situations.</li>
        </ol>

        <h2>Onion vs. garlic: the Allium family</h2>
        <p>Garlic is onion's close relative and causes the <a href="/dog-nutrition/can-dogs-eat-garlic/">
        same type of poisoning</a>, though its toxic threshold is higher. Both are unsafe,
        and "a little bit" is never a safe bet. See our pages on
        <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes</a> and
        <a href="/dog-nutrition/can-dogs-eat-chocolate/">chocolate</a> for other common
        kitchen dangers.</p>
        """,
        "faq": [
            ("Can dogs eat cooked onion?", "No. Cooking does not destroy the organosulfides; cooked, fried, or caramelized onion is just as toxic as raw."),
            ("Is onion powder dangerous too?", "Yes — and it is the most common culprit. Powder is concentrated and hides in seasonings, gravy, and sauces; a small amount can equal a large amount of fresh onion."),
            ("My dog ate a tiny bit of onion. Will it be okay?", "Maybe, but don't gamble. Small dogs and powdered forms are highest risk. Call your vet with the estimated amount and follow their advice."),
            ("How long until symptoms appear?", "Typically 2–4 days, sometimes within 24 hours. The delay is why prompt veterinary contact matters even when your dog seems fine."),
            ("Can onion kill a dog?", "Yes — severe hemolytic anemia can be fatal without treatment. The risk is highest in small dogs and with concentrated powdered forms."),
            ("Are onion-flavored chips or snacks safe?", "No. They contain onion powder or extract plus salt and fat, making them doubly unsuitable."),
            ("What about leeks, chives, and shallots?", "All Allium family members are toxic to dogs and should be avoided entirely."),
            ("Can I give my dog bone broth with onion?", "No. Many broths and bouillon cubes contain onion. Use only plain, onion-free broth, or check the label carefully."),
        ],
        "related": ["can-dogs-eat-garlic", "can-dogs-eat-grapes", "can-dogs-eat-chocolate", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten onion, contact your veterinarian or a pet poison hotline right away.",
    },
    {
        "slug": "can-dogs-eat-garlic",
        "url": "/dog-nutrition/can-dogs-eat-garlic/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Garlic? No — It's Still Allium Toxicity",
        "description": "Garlic, like onion, destroys a dog's red blood cells — the safe dose is effectively zero, especially for small breeds. Skip the folk remedies and flea myths.",
        "lede": "No — garlic is in the same Allium family as onion and causes the same red-blood-cell damage. The 'garlic for fleas' folk remedy is unsafe and unsupported, and even powdered garlic in spice rubs can harm a small dog.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>no</strong>. Garlic sits in the same <em>Allium</em> family as
        onion, leeks, and chives, and it causes the <strong>same red-blood-cell damage</strong>
        (hemolytic anemia). A popular myth claims garlic is a safe natural flea remedy or a
        healthy dog supplement — <strong>neither is supported by veterinary evidence</strong>, and
        feeding it is a real poisoning risk.</p>

        <h2>Why garlic is dangerous for dogs</h2>
        <p>Like onion, garlic contains organosulfides that rupture red blood cells after they
        are absorbed. The result is hemolytic anemia: the body can no longer carry enough
        oxygen, and in serious cases the damage is life-threatening.</p>
        <p>Gram for gram, garlic is the <strong>more potent of the two Alliums</strong> — roughly
        three to five times stronger than onion — which is why the amount that matters is
        smaller than most people assume. Powdered garlic is
        concentrated, and a small dog can cross the danger line with a fraction of a clove or a
        pinch of garlic powder.</p>

        <h2>Garlic powder is the hidden hazard</h2>
        <ul>
          <li><strong>Garlic powder and granules</strong> — common in spice rubs, bread,
            dressing mixes, and pet "treats" marketed with garlic.</li>
          <li><strong>Garlic bread, knots, and naan</strong> — butter, salt, and garlic together.</li>
          <li><strong>Chinese, Korean, and Thai dishes</strong> — garlic is a base aromatic in
            many takeout meals dogs are tempted by.</li>
          <li><strong>Homemade "flea" pastes</strong> — a folk remedy with no proven benefit and
            real toxicity.</li>
        </ul>

        <h2>How much garlic is too much?</h2>
        <p>Veterinary references put clinical onion poisoning at roughly <strong>15–30 g per kg</strong>
        of body weight, and garlic at roughly <strong>5 g per kg</strong> — about a fifth of the
        onion dose. But two different thresholds get mixed up in most tables, and the gap between
        them is a factor of five:</p>
        <ul>
          <li><strong>Heinz body formation</strong> — red cells start showing oxidative damage at
            around 1 g/kg. The dog usually looks completely normal.</li>
          <li><strong>Clinical poisoning</strong> — anaemia you can actually see, from around 5 g/kg.</li>
        </ul>
        <p>Both matter, because a dog with silent red-cell damage is still a dog you want a vet to
        see. One clove is roughly 3–5 g, which makes the arithmetic for a small dog shorter than
        people expect:</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Red-cell damage measurable (~1 g/kg)</th><th>Clinical poisoning (~5 g/kg)</th><th>Safe amount</th></tr></thead>
          <tbody>
            <tr><td>5 kg (11 lb)</td><td>~5 g — about one clove</td><td>~25 g — 5–8 cloves</td><td><strong>0 — none</strong></td></tr>
            <tr><td>10 kg (22 lb)</td><td>~10 g — 2–3 cloves</td><td>~50 g — 10–16 cloves</td><td><strong>0 — none</strong></td></tr>
            <tr><td>20 kg (44 lb)</td><td>~20 g — 4–6 cloves</td><td>~100 g — a whole bulb</td><td><strong>0 — none</strong></td></tr>
            <tr><td>30 kg (66 lb)</td><td>~30 g — 6–10 cloves</td><td>~150 g — 1.5 bulbs</td><td><strong>0 — none</strong></td></tr>
          </tbody>
        </table>
<p>Garlic has no separately measured canine figure, so the <a href="/tools/toxic-food-dose-calculator/">toxic food dose calculator</a> derives it from the onion threshold using Merck's 3&ndash;5&times; ratio and labels it as derived, then gives you grams per kilogram for your dog.</p>
        <p>Read that last column seriously. The space between "no visible signs" and "anaemia" is
        where the danger lives, and it is invisible from the outside.</p>

        <h2>Why the dose range is so wide</h2>
        <p>Compare two sources on garlic and you will find thresholds that differ by a factor of
        ten. That is not sloppy writing — it reflects four real variables:</p>
        <ul>
          <li><strong>Form.</strong> Garlic powder is roughly three to five times more concentrated
            than fresh by weight, and garlic oil more so again. A "pinch" of powder is not a pinch of clove.</li>
          <li><strong>Breed.</strong> Some dogs are predisposed to oxidative red-cell damage — Akitas,
            Shiba Inus, and several Japanese and Alaskan breeds carry a documented higher risk. The same
            dose is not the same dose across breeds.</li>
          <li><strong>Timing.</strong> The damage unfolds over 2–4 days as damaged red cells are cleared.
            A meal that seems fine can still produce anaemia later in the week.</li>
          <li><strong>What it was eaten with.</strong> Food in the stomach slows absorption, which spreads
            the exposure out but does not reduce the total.</li>
        </ul>
        <p>This is also why the garlic-as-flea-remedy advice keeps circulating despite being both
        ineffective and unsafe. The doses those recipes recommend — a clove a day for a medium dog —
        sit squarely in the range where red-cell damage is measurable.</p>
        <p class="note">Small breeds reach toxicity fastest. With powdered garlic, the margin
        for error is tiny — treat the safe amount as <strong>zero</strong>.</p>

        <h2>Signs of garlic poisoning</h2>
        <ul>
          <li>Lethargy and weakness</li>
          <li>Pale or yellowish gums</li>
          <li>Rapid breathing, elevated heart rate</li>
          <li>Red or brown urine</li>
          <li>Vomiting, diarrhea, drooling</li>
          <li>Loss of coordination in severe cases</li>
        </ul>
        <p>Symptoms typically develop over <strong>2–4 days</strong>, so contact a vet promptly
        even if your dog looks normal right after eating it.</p>

        <h2>What to do if your dog ate garlic</h2>
        <ol>
          <li><strong>Estimate the amount and form</strong> (fresh clove, powder, or cooked in
            food) and note the time.</li>
          <li><strong>Call your veterinarian or an animal poison hotline</strong> right away.
            Early decontamination and supportive care prevent the worst damage.</li>
          <li><strong>Bring the food label</strong> if garlic came from a packaged product.</li>
          <li><strong>Do not induce vomiting at home</strong> unless directed by a professional.</li>
        </ol>

        <h2>Garlic vs. onion</h2>
        <p>Both are Allium-family toxins with the same mechanism. Garlic is the more potent of
        the two gram for gram, but onion is far more common in ordinary food — it hides in stock,
        gravy, ready meals and takeaway — while garlic gets fed deliberately by owners who believe
        the flea-remedy myth. Two different routes to the same anaemia. For the broader picture, see our
        <a href="/dog-nutrition/can-dogs-eat-onion/">onion</a> page, plus other kitchen dangers
        like <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes</a> and
        <a href="/dog-nutrition/can-dogs-eat-chocolate/">chocolate</a>.</p>
        """,
        "faq": [
            ("Is a little garlic good for dogs?", "No. Despite persistent folklore, there is no safe or beneficial dose supported by veterinary science, and the anemia risk is well documented."),
            ("Can garlic kill fleas on dogs?", "Not reliably — and feeding garlic to achieve it poisons the dog instead. Use veterinarian-approved flea prevention."),
            ("My dog ate garlic bread. Is that dangerous?", "Yes — garlic plus butter and salt. Contact your vet with the amount; small dogs are most at risk."),
            ("How much garlic powder is toxic?", "Powder is concentrated; even a small pinch can matter for a toy or small breed. Assume any intentional garlic feeding is unsafe."),
            ("How long until symptoms show?", "Usually 2–4 days. The delay is exactly why early veterinary advice matters."),
            ("Is cooked or roasted garlic safer?", "No. Cooking does not remove the organosulfides."),
            ("What about garlic oil or supplements?", "Avoid them. Oils and concentrates can deliver a large dose in a small volume."),
            ("Can cats eat garlic?", "Cats are even more sensitive to Allium toxins than dogs. Keep all forms away from them."),
        ],
        "related": ["can-dogs-eat-onion", "can-dogs-eat-grapes", "can-dogs-eat-chocolate", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten garlic, contact your veterinarian or a pet poison hotline right away.",
    },
    {
        "slug": "can-dogs-eat-macadamia-nuts",
        "url": "/dog-nutrition/can-dogs-eat-macadamia-nuts/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Macadamia Nuts? No — They Are Toxic",
        "description": "Macadamia nuts are toxic to dogs, causing weakness, tremors, vomiting, and fever within 12 hours. Even a small amount is dangerous. Learn the signs and what to do.",
        "lede": "No — macadamia nuts are one of the most toxic nuts for dogs. Within 12 hours of eating even a small number, dogs can develop back-leg weakness, tremors, vomiting, and fever. There is no safe amount.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>no</strong>. Macadamia nuts are among the most toxic nuts
        for dogs, and unlike many kitchen hazards, the danger is not limited to a particular
        part of the nut — the whole kernel is poisonous. The exact toxin has never been
        identified, but the clinical picture is well documented: dogs who eat macadamias
        develop a distinctive combination of weakness, tremors, and fever.</p>

        <h2>What macadamia nuts do to dogs</h2>
        <p>Symptoms usually start <strong>within 3–12 hours</strong> of eating the nuts and
        typically include:</p>
        <ul>
          <li><strong>Hind-leg weakness</strong> — the classic sign; dogs wobble, stumble, or
            struggle to stand</li>
          <li>Muscle tremors and shaking</li>
          <li>Vomiting and abdominal pain</li>
          <li>Elevated body temperature (fever)</li>
          <li>Stiffness, lameness, or reluctance to move</li>
          <li>In severe cases: inability to walk, collapse</li>
        </ul>
        <p>Most dogs recover within 24–48 hours with supportive veterinary care, but severe
        cases — especially large ingestions or nut-and-chocolate combinations — can be
        life-threatening without treatment.</p>

        <h2>How many macadamia nuts are dangerous?</h2>
        <p>Very few. Toxicity has been reported at doses as low as roughly
        <strong>1 gram of nut per kg of body weight</strong> — for a 10 kg dog that is only
        a couple of kernels. Chocolate-covered macadamias are doubly dangerous because
        chocolate brings its own, separate <a href="/dog-nutrition/can-dogs-eat-chocolate/">
        toxicity</a>.</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Rough concerning amount</th><th>Safe amount</th></tr></thead>
          <tbody>
            <tr><td>5 kg (11 lb)</td><td>as few as 1 kernel</td><td><strong>0 — none</strong></td></tr>
            <tr><td>10 kg (22 lb)</td><td>~1–2 kernels</td><td><strong>0 — none</strong></td></tr>
            <tr><td>20 kg (44 lb)</td><td>~2–4 kernels</td><td><strong>0 — none</strong></td></tr>
            <tr><td>30 kg (66 lb)</td><td>~4–6 kernels</td><td><strong>0 — none</strong></td></tr>
          </tbody>
        </table>
<p>The 0.7&nbsp;g/kg figure is where signs start, and three nuts is enough for a 10&nbsp;kg dog — the <a href="/tools/toxic-food-dose-calculator/">toxic food dose calculator</a> works it out for your dog's weight, and takes the chocolate half of a chocolate-covered macadamia separately.</p>
        <p class="note">Because one dropped cookie or a stolen handful can cross the line,
        treat the safe amount as <strong>zero</strong> for dogs of every size.</p>

        <h2>Why this one gets misdiagnosed</h2>
        <p>Macadamia poisoning has an unusual profile: a low dose causes dramatic signs, and then the dog gets better on its own. That combination is exactly what makes it easy to mistake for something else.</p>
        <p>Picture the presentation. A dog comes in unable to use its back legs properly, trembling, with a temperature of 39.5–40.5 °C. The differential list a vet runs through looks like this:</p>
        <ul>
          <li><strong>Disc disease (IVDD)</strong> — the most common guess. But a slipped disc is painful, usually develops over hours to days, and does not cause fever.</li>
          <li><strong>Hypoglycaemia</strong> — possible in toy breeds and puppies, but the blood glucose is normal here.</li>
          <li><strong>Tick paralysis</strong> — ascending weakness, and only in regions with the right tick.</li>
          <li><strong>Macadamia toxicosis</strong> — sudden onset 3–12 hours after eating, hind limbs worst affected, <em>no spinal pain on palpation</em>, and fever.</li>
        </ul>
        <p>The distinguishing features are the ones an owner can supply: <strong>sudden onset, no pain, and a timeline that traces back to a specific snack</strong>. A dog with disc disease hurts when you press along the spine. A dog with macadamia poisoning does not — it just cannot coordinate its back end, and it is running a temperature.</p>
        <p>That is why the single most useful sentence you can say at the clinic is what the dog ate and when. With that information the diagnosis is straightforward and the treatment is supportive: fluids, rest, and time. Without it, a dog can end up having spinal X-rays for a nut.</p>
        <p>Prognosis is genuinely good — most dogs are normal again within 24 to 48 hours, and permanent damage is rare. The exception is the dog that ate chocolate-covered macadamias, where <a href="/tools/chocolate-toxicity-calculator/">theobromine is added on top</a> and the picture changes completely.</p>

        <h2>Hidden sources to watch for</h2>
        <ul>
          <li><strong>Cookies, biscotti, and white-chocolate macadamia treats</strong> — a
            common bakery item dogs steal off counters</li>
          <li><strong>Trail mix and nut mixes</strong> — macadamias often travel with raisins
            and chocolate, both also toxic</li>
          <li><strong>Macadamia nut butter and oils</strong> — concentrated and easy to
            over-serve</li>
          <li><strong>Guest snacking and holiday baking</strong> — most exposures happen when
            visitors drop food</li>
        </ul>

        <h2>What to do if your dog ate macadamia nuts</h2>
        <ol>
          <li><strong>Estimate the amount</strong> — how many kernels, and whether they were
            chocolate-covered or mixed with raisins.</li>
          <li><strong>Call your veterinarian or a pet poison hotline immediately</strong>,
            even if your dog seems fine — symptoms can take hours to appear and early
            decontamination works best.</li>
          <li><strong>Keep the packaging</strong> so the clinic can confirm the product.</li>
          <li><strong>Do not induce vomiting at home</strong> unless a professional directs
            you to.</li>
        </ol>

        <h2>Are other nuts safe?</h2>
        <p>Macadamias are uniquely toxic, but most nuts are still poor choices for dogs:
        they are high in fat (pancreatitis risk), often salted, and can cause choking.
        Moldy walnuts and pecans carry additional toxins. Safer crunchy treats are plain
        <a href="/dog-nutrition/can-dogs-eat-carrots/">carrots</a> or
        <a href="/dog-nutrition/can-dogs-eat-green-beans/">green beans</a>.</p>
        """,
        "faq": [
            ("Can dogs eat macadamia nuts in any amount?", "No. Toxicity has been reported at doses as low as about 1 g per kg of body weight — a couple of kernels can sicken a small dog. Treat the safe amount as zero."),
            ("How quickly do symptoms appear?", "Usually within 3–12 hours. Hind-leg weakness and tremors are the classic signs, often with vomiting and fever."),
            ("Are macadamia cookies dangerous too?", "Yes — and white-chocolate macadamia cookies add chocolate and sugar on top. Contact your vet with how much was eaten."),
            ("Can a dog recover from macadamia poisoning?", "Most dogs recover within 24–48 hours with supportive care, but severe cases need hospitalization — so do not wait it out at home."),
            ("What makes macadamias toxic to dogs?", "The exact toxin is still unidentified, but the weakness-tremor-fever syndrome it causes is well documented by veterinary toxicologists."),
            ("Are other nuts safe for dogs?", "Macadamias are uniquely toxic, but most nuts are high-fat, often salted, and a choking risk. Moldy walnuts and pecans add further toxins. Use carrots or green beans instead."),
            ("My dog ate one macadamia nut — should I worry?", "Yes, call your vet. One kernel can matter for a small dog, and professional advice is free compared with late treatment."),
            ("Is macadamia nut butter or oil safe?", "No. It is the same nut in concentrated form, and easy to over-serve. Keep all macadamia products away from dogs."),
        ],
        "related": ["can-dogs-eat-chocolate", "can-dogs-eat-grapes", "foods-toxic-to-dogs", "can-dogs-eat-carrots"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten macadamia nuts, contact your veterinarian or a pet poison hotline right away.",
    },
    {
        "slug": "can-dogs-eat-cherries",
        "url": "/dog-nutrition/can-dogs-eat-cherries/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Cherries? Flesh Yes — Pits Never",
        "description": "Cherry flesh is not toxic to dogs, but the pits, stems, and leaves contain cyanide compounds and pose choking risks. Here is how the risk actually works.",
        "lede": "Cherry flesh itself is not toxic, but the pits, stems, and leaves contain cyanide compounds — and pits can also choke a dog or block the intestine. The practical answer: no cherries with pits, ever.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>the flesh, maybe — the rest, never.</strong> Cherry fruit
        itself is not poisonous to dogs, but every other part of the fruit — the
        <strong>pit, stem, and leaves</strong> — contains cyanogenic compounds that release
        cyanide when chewed and broken down. Pits also create a serious physical hazard:
        they are the right size to lodge in a dog's throat or intestine.</p>

        <h2>The cyanide issue, explained simply</h2>
        <p>Cherry pits and leaves contain <strong>cyanogenic glycosides</strong> — natural
        plant chemicals that convert to cyanide when the plant tissue is crushed or chewed.
        A single pit is unlikely to poison a large dog because the pit usually passes
        intact, but the risk is real when pits are chewed, when a small dog eats several,
        or when a dog gets into stems and leaves.</p>
        <p>Signs of cyanide poisoning are rapid and severe: bright-red gums, dilated pupils,
        difficulty breathing, and collapse. This is an <strong>emergency</strong> — go to a
        vet immediately.</p>

        <h2>Wilted leaves are more dangerous than the pits</h2>
        <p>Every cherry page warns about pits. Almost none mentions the part of the tree a dog is far more likely to eat in quantity: the <strong>fallen leaves</strong>.</p>
        <p>Cherry leaves, stems and bark contain cyanogenic glycosides too — and here is the counter-intuitive part, familiar to anyone who keeps livestock: <strong>wilting concentrates them</strong>. Fresh leaves are less of a problem because the cyanide-releasing enzyme and its substrate are held apart in intact cells. Once a leaf wilts, bruises, or freezes, cell structure breaks down and the two mix. A pile of wilted cherry leaves on a lawn is a more efficient cyanide delivery system than a single pit.</p>
        <table>
          <thead><tr><th>Material</th><th>Cyanide potential</th><th>For a 10 kg dog (10–20 mg is dangerous)</th></tr></thead>
          <tbody>
            <tr><td>Cherry flesh</td><td>None</td><td>No risk</td></tr>
            <tr><td>Whole pit, swallowed intact</td><td>Low — passes through</td><td>Obstruction risk, not poisoning</td></tr>
            <tr><td>Pit, chewed or crushed</td><td>High per pit</td><td>1–3 crushed pits</td></tr>
            <tr><td>Fresh leaves</td><td>Low–moderate</td><td>Unlikely from casual nibbling</td></tr>
            <tr><td>Wilted or frost-damaged leaves</td><td>High</td><td>Tens of grams of leaf</td></tr>
          </tbody>
        </table>
        <p>The practical upshot is a seasonal one. In summer, the risk is a dropped cherry. In autumn, it is the raked pile and the windfall under the tree — and a dog that grazes on lawn clippings can reach a meaningful dose from leaves alone. If you have a fruiting cherry tree and a dog, clear the fallen leaves rather than letting them lie.</p>
        <p>Signs of cyanide poisoning are worth memorising because they are fast and unmistakable: bright red gums, dilated pupils, rapid shallow breathing, distress, then collapse — usually within 15 to 60 minutes of eating. There is no home remedy. Go.</p>

        <h2>The pit is also a physical hazard</h2>
        <div class="callout warn">Even without toxicity, a swallowed cherry pit can obstruct
        a dog's intestine — the same life-threatening blockage caused by a corn cob. Small
        dogs are at the highest risk, and a blocked gut often needs surgery.</div>

        <h2>What about processed cherries?</h2>
        <ul>
          <li><strong>Fresh cherries with pits</strong> — the biggest hazard; never hand a
            dog a whole cherry.</li>
          <li><strong>Pitted fresh cherry flesh</strong> — the only technically safe form,
            and even then, only in small amounts because of the sugar.</li>
          <li><strong>Maraschino and glacé cherries</strong> — sugar-loaded and sometimes
            alcohol-tinged; skip them.</li>
          <li><strong>Cherry pie filling and cherry yogurt</strong> — sugar plus flavorings;
            some products may contain xylitol, so check labels carefully.</li>
          <li><strong>Cherries in trail mix</strong> — usually dried, sweetened, and mixed
            with raisins or nuts, both worse hazards.</li>
        </ul>

        <h2>How much cherry flesh is okay?</h2>
        <p>If you do share pitted cherry flesh, keep it to a couple of cherries for a medium
        dog — fruit sugar adds up. Safer fruit treats with more reward and less hassle
        include <a href="/dog-nutrition/can-dogs-eat-blueberries/">blueberries</a>,
        <a href="/dog-nutrition/can-dogs-eat-strawberries/">strawberries</a>, and
        <a href="/dog-nutrition/can-dogs-eat-watermelon/">watermelon</a> (seedless).</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Occasional pitted-flesh amount</th></tr></thead>
          <tbody>
            <tr><td>Under 5 kg (toy / small)</td><td>½ cherry, pitted</td></tr>
            <tr><td>5–10 kg (11–22 lb)</td><td>1 cherry, pitted</td></tr>
            <tr><td>10–25 kg (22–55 lb)</td><td>2–3 cherries, pitted</td></tr>
            <tr><td>Over 25 kg (55 lb)</td><td>3–4 cherries, pitted</td></tr>
          </tbody>
        </table>
        <p class="note">In practice, most vets suggest skipping cherries entirely — other
        fruits give the same joy with none of the pit risk.</p>

        <h2>What to do if your dog ate cherries</h2>
        <ol>
          <li><strong>Figure out what was eaten</strong> — flesh only, or pits, stems, or
            leaves too, and roughly how many.</li>
          <li><strong>Pits swallowed whole</strong>: call your vet to discuss monitoring for
            obstruction and whether decontamination makes sense.</li>
          <li><strong>Pits chewed, or leaves/stems eaten</strong>: treat as an emergency —
            cyanide signs move fast.</li>
          <li><strong>Watch for 24–48 hours</strong>: vomiting, loss of appetite, constipation,
            or straining can signal an intestinal blockage and need same-day care.</li>
        </ol>
        """,
        "faq": [
            ("Can dogs eat cherries without the pit?", "The flesh itself is not toxic, so a pitted cherry in small amounts is technically safe — but the sugar adds up and other fruits are better choices."),
            ("What happens if a dog eats a cherry pit?", "A whole pit usually passes, but it can obstruct the intestine — especially in small dogs. Chewed pits can release cyanide. Call your vet with how many and whether they were chewed."),
            ("Are cherry stems and leaves dangerous?", "Yes. They contain the same cyanogenic compounds as pits. Treat ingestion as urgent, especially if a dog chewed them."),
            ("Can dogs eat maraschino cherries?", "No. They are sugar-loaded, sometimes alcohol-tinged, and add nothing nutritionally. Skip them."),
            ("Is cherry pie filling safe for dogs?", "No. It is heavy in sugar and flavorings, and some cherry products may contain xylitol, which is highly toxic. Check labels and keep all pie filling away."),
            ("How many cherries are toxic?", "Toxicity depends on whether pits are chewed and the dog's size. There is no established safe pit count — prevention is keeping cherries out of reach."),
            ("What are the signs of cyanide poisoning in dogs?", "Bright-red gums, dilated pupils, rapid or labored breathing, and collapse. This is an immediate veterinary emergency."),
            ("My dog ate one cherry off the floor — what now?", "Most likely fine, but watch for vomiting or behavior change over 24–48 hours and call your vet if anything seems off, especially for a small dog."),
        ],
        "related": ["can-dogs-eat-grapes", "can-dogs-eat-blueberries", "can-dogs-eat-strawberries", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten cherry pits, stems, or leaves, or shows breathing changes, contact your veterinarian immediately.",
    },
    {
        "slug": "can-dogs-eat-peaches",
        "url": "/dog-nutrition/can-dogs-eat-peaches/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Peaches? Flesh Yes — Pit Is a Hazard",
        "description": "Fresh peach flesh is fine for dogs in small amounts, but the pit holds cyanide compounds and can block the gut. Skip the canned syrup. Portion guide inside.",
        "lede": "Fresh peach flesh is safe for dogs in small amounts, but the pit is a double hazard: it contains cyanide compounds and can choke a dog or block the intestine. Canned peaches in syrup are out entirely.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>the flesh, yes in moderation — the pit, never.</strong>
        Peaches are stone fruits like <a href="/dog-nutrition/can-dogs-eat-cherries/">cherries</a>
        and <a href="/dog-nutrition/can-dogs-eat-plums/">plums</a>: the juicy flesh is
        harmless, but the hard pit in the middle carries the same two risks — cyanogenic
        compounds and a shape that can physically block a dog's digestive tract.</p>

        <h2>What's actually in a peach that helps or harms</h2>
        <p>Fresh peach flesh is mostly water and natural sugar with some fiber and vitamins
        A and C. In small amounts it is a perfectly fine treat. The problems are everything
        around the flesh:</p>
        <ul>
          <li><strong>The pit (stone)</strong> — contains cyanogenic glycosides, the same
            compounds as cherry and plum pits, and its rough, large shape is ideal for
            lodging in a throat or intestine.</li>
          <li><strong>The skin</strong> — not toxic, but it is where pesticide residue sits;
            wash well or peel if you share.</li>
          <li><strong>The sugar</strong> — one peach carries a lot of fruit sugar for a
            small dog; portion by weight, below.</li>
        </ul>

        <h2>Canned peaches are a firm no</h2>
        <div class="callout warn">Canned peaches sit in heavy syrup: concentrated sugar that
        upsets the stomach and adds empty calories, plus preservatives. Frozen-thawed fresh
        peach (pitted) is the only acceptable alternative when fresh is out of season.</div>

        <p>One more trap: "light syrup" and "in juice" sound safer than heavy syrup, but they are not. A 100 g serving of peaches in juice still carries around 12 g of sugar, and most of it sits in the liquid. If you must use canned, drain and rinse — or better, buy frozen peach slices with nothing added and thaw them.</p>
        <p>A medium peach weighs about 150 g and carries roughly 13 g of sugar. For a 5 kg dog, whose daily calorie need is around 200 kcal, the 10% treat allowance works out to about 20 kcal — roughly 75 g of peach flesh, half a peach. That is the whole budget for the day.</p>

        <h2>How much peach is safe?</h2>
        <p>Keep treats under 10% of daily calories. A practical portion guide:</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Safe occasional amount (pitted flesh)</th></tr></thead>
          <tbody>
            <tr><td>Under 5 kg (toy / small)</td><td>1–2 small slices</td></tr>
            <tr><td>5–10 kg (11–22 lb)</td><td>2–3 slices</td></tr>
            <tr><td>10–25 kg (22–55 lb)</td><td>up to ¼ peach</td></tr>
            <tr><td>Over 25 kg (55 lb)</td><td>up to ½ peach</td></tr>
          </tbody>
        </table>
        <p class="note">Always remove the pit first, and cut the flesh into bite-size
        pieces so nothing gets gulped down whole.</p>

        <h2>The pit's two risks do not happen at the same time</h2>
        <p>Most pages list "cyanide and blockage" as though they were one problem. They are not, and understanding why changes what you do in the first hour.</p>
        <p><strong>Cyanide needs the kernel to be damaged.</strong> Amygdalin sits inside the pit's cells; the enzyme that liberates cyanide sits in a separate compartment. Only when the kernel is crushed, chewed or blended do the two meet. A dog that swallows a peach pit whole therefore gets very little cyanide exposure — chemically, the stone passes through mostly intact.</p>
        <p><strong>Obstruction does not care about chemistry.</strong> A whole peach pit is 3–4 cm of hard, ridged stone. It does not soften, and it is exactly the size that lodges at the pylorus or in the small intestine, especially in dogs under about 10 kg.</p>
        <table>
          <thead><tr><th>What happened</th><th>Main risk</th><th>Time window</th><th>Action</th></tr></thead>
          <tbody>
            <tr><td>Swallowed whole, small dog</td><td>Obstruction</td><td>12–48 h</td><td>Vet visit; X-ray or ultrasound</td></tr>
            <tr><td>Chewed or crushed pit</td><td>Cyanide exposure</td><td>15–60 min</td><td>Emergency vet, immediately</td></tr>
            <tr><td>Flesh only, no pit</td><td>Nothing beyond sugar</td><td>—</td><td>Monitor stool</td></tr>
          </tbody>
        </table>
        <p>Cyanide poisoning in dogs is fast and visible: dilated pupils, bright red gums, rapid breathing, wobbliness, collapse. It is not a "watch overnight" situation. If the pit was chewed, go now.</p>
        <p>For the whole-stone case, the common mistake is waiting for symptoms. Vomiting that starts a day later usually means the bowel is already inflamed around a blockage, and surgery gets harder from there.</p>

        <h2>What to do if your dog ate a peach pit</h2>
        <ol>
          <li><strong>Don't panic — assess.</strong> Was the pit swallowed whole or chewed?
            How big is your dog?</li>
          <li><strong>Pit swallowed whole</strong>: call your vet for guidance; watch for
            24–48 hours for vomiting, appetite loss, constipation, or straining — signs of
            obstruction that need same-day care.</li>
          <li><strong>Pit chewed</strong>: contact a vet promptly — cyanide release is the
            concern, and signs (bright-red gums, labored breathing, dilated pupils) move
            fast.</li>
          <li><strong>Do not induce vomiting</strong> at home unless a professional tells
            you to.</li>
        </ol>

        <h2>Frequently asked questions</h2>
        """,
        "faq": [
            ("Can dogs eat peach flesh?", "Yes — fresh, pitted flesh in small amounts is safe for most dogs. Portion by weight and cut into pieces."),
            ("Is the peach pit dangerous?", "Yes, twice over: it contains cyanogenic compounds like cherry and plum pits, and its size makes it a choking and intestinal-obstruction hazard."),
            ("Can dogs eat canned peaches?", "No. The syrup is concentrated sugar with preservatives — a stomach upset and obesity risk. Offer fresh (or frozen-thawed) pitted flesh only."),
            ("Are peaches with skin okay?", "The skin is not toxic, but it holds pesticide residue. Wash thoroughly, or peel it if you want to be extra careful."),
            ("What if my dog swallowed a whole peach pit?", "Call your vet with your dog's size and when it happened, then watch for 24–48 hours for obstruction signs such as vomiting or straining. Small dogs are at the highest risk."),
            ("Can puppies eat peach flesh?", "A tiny piece is fine, but puppies have sensitive stomachs and less predictable swallowing — cut very small or skip fruit and use their regular treats."),
            ("Are dried peaches safe?", "Technically the flesh is not toxic, but dried fruit is sugar-dense and easy to over-serve. Fresh flesh is the better form."),
            ("Is peach yogurt or ice cream okay?", "No. Dairy plus added sugar, and some products contain xylitol, which is highly toxic to dogs. Keep flavored human desserts away."),
        ],
        "related": ["can-dogs-eat-cherries", "can-dogs-eat-plums", "can-dogs-eat-apples", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has swallowed a peach pit or shows breathing changes, contact your veterinarian right away.",
    },
    {
        "slug": "can-dogs-eat-plums",
        "url": "/dog-nutrition/can-dogs-eat-plums/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Plums? Flesh Yes — Pit Is a Hazard",
        "description": "Plum flesh is not toxic, but the pit contains cyanide compounds and can obstruct the intestine. Prunes are a concentrated sugar trap. Portion guide inside.",
        "lede": "Plum flesh is not toxic, but the pit carries the same cyanide and obstruction risks as peach and cherry pits — and plums are small enough that a dog often swallows the fruit whole. Prunes are a sugar trap.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>pitted flesh, occasionally — never the pit.</strong> Plums
        are stone fruits, in the same family of risk as
        <a href="/dog-nutrition/can-dogs-eat-peaches/">peaches</a> and
        <a href="/dog-nutrition/can-dogs-eat-cherries/">cherries</a>: sweet, safe flesh
        wrapped around a hard pit that contains cyanogenic compounds and is small enough to
        be swallowed whole — which makes it, in some ways, more dangerous than a peach pit
        for small dogs.</p>

        <h2>Why plums trip up dog owners</h2>
        <p>Plums are the perfect size for a dog to gulp in one bite — pit and all. That is
        exactly the wrong way for a dog to eat one. The two failure modes:</p>
        <ul>
          <li><strong>Obstruction</strong> — a swallowed pit can lodge in the throat or
            intestine. Small dogs are at the highest risk, and a blocked gut often needs
            surgery.</li>
          <li><strong>Cyanide compounds</strong> — if the pit is chewed, the cyanogenic
            glycosides inside release cyanide. Signs come on fast: bright-red gums, dilated
            pupils, difficulty breathing, collapse. That is an emergency.</li>
        </ul>
        <p>Fallen fruit under a plum tree is the classic exposure — sweep it up if you have
        a tree in the yard.</p>

        <h2>Prunes and dried plums: a sugar trap</h2>
        <div class="callout warn">Prunes are plum flesh with the water removed — which
        concentrates the sugar. A couple of prunes can be a serious calorie load for a small
        dog, and dried fruit in general upsets stomachs. They also sometimes appear in baked
        goods alongside raisins, which are outright toxic. Skip prunes; use fresh pitted
        flesh if you share plums at all.</div>

        <h2>Prunes are a laxative, not a treat</h2>
        <p>Dried plums deserve their own section because they are a different product, not just a smaller plum. Prunes are about <strong>14–15% sorbitol by weight</strong>, a sugar alcohol that the dog's gut cannot fully absorb. Unabsorbed sorbitol pulls water into the bowel — which is exactly why prunes work as a human laxative, and exactly why they cause diarrhoea in dogs.</p>
        <p>A single dried plum weighs around 9 g and carries roughly 1.3 g of sorbitol. Dogs show loose stool from roughly <strong>1 g of sorbitol per kg</strong> of body weight:</p>
        <table>
          <thead><tr><th>Dog weight</th><th>Sorbitol that upsets the gut</th><th>That is roughly</th></tr></thead>
          <tbody>
            <tr><td>3 kg</td><td>3 g</td><td>2 prunes</td></tr>
            <tr><td>5 kg</td><td>5 g</td><td>4 prunes</td></tr>
            <tr><td>10 kg</td><td>10 g</td><td>8 prunes</td></tr>
            <tr><td>25 kg</td><td>25 g</td><td>19 prunes</td></tr>
          </tbody>
        </table>
        <p>Four prunes for a spaniel-sized dog. That is a handful on the kitchen counter, and it is one of the most common reasons a dog ends up with an unexplained bout of diarrhoea. Prunes also concentrate the sugar and the potassium of the fresh fruit, which matters for dogs on a kidney diet.</p>

        <h2>How much plum is okay?</h2>
        <p>If you share, remove the pit, cut the flesh up, and keep it small:</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Safe occasional amount (pitted flesh)</th></tr></thead>
          <tbody>
            <tr><td>Under 5 kg (toy / small)</td><td>1 small slice</td></tr>
            <tr><td>5–10 kg (11–22 lb)</td><td>1–2 slices</td></tr>
            <tr><td>10–25 kg (22–55 lb)</td><td>up to ½ plum, pitted</td></tr>
            <tr><td>Over 25 kg (55 lb)</td><td>up to 1 plum, pitted and cut</td></tr>
          </tbody>
        </table>
        <p class="note">Honestly, most dogs don't need plums —
        <a href="/dog-nutrition/can-dogs-eat-blueberries/">blueberries</a> or
        <a href="/dog-nutrition/can-dogs-eat-watermelon/">watermelon</a> are easier and
        safer fruit treats.</p>

        <h2>The drunk-dog problem: fermented fallen fruit</h2>
        <p>There is a second plum hazard that almost no owner thinks about, and it only happens in autumn: fallen fruit ferments. Wild yeast on the skin turns the sugar into ethanol, and a plum that has been lying on the grass for a day or two can reach <strong>1–2% alcohol by volume</strong>.</p>
        <p>The maths is uncomfortable. A 5 kg dog eating 200 g of fermented plums takes in 2–4 g of ethanol — roughly <strong>0.4 to 0.8 g/kg</strong>, which is squarely in the range where dogs show signs: unsteady walking, vomiting, drowsiness, low body temperature, and sometimes a drop in blood sugar.</p>
        <p>The same applies to apples, pears and cherries under a tree. If a dog has access to a fruiting plum tree in late summer, the practical answer is to rake and bin the windfalls daily — not to train the dog out of a habit that tastes like sugar.</p>

        <h2>What to do if your dog ate a plum pit</h2>
        <ol>
          <li><strong>Establish the facts</strong> — how many pits, swallowed whole or
            chewed, and your dog's size.</li>
          <li><strong>Whole pit swallowed</strong>: call your vet; then monitor for 24–48
            hours for vomiting, appetite loss, constipation, or straining.</li>
          <li><strong>Pit chewed or several eaten</strong>: treat as urgent — cyanide signs
            escalate quickly.</li>
          <li><strong>Keep the scene safe</strong>: clear any fallen fruit so it doesn't
            happen twice.</li>
        </ol>

        <h2>Frequently asked questions</h2>
        """,
        "faq": [
            ("Can dogs eat plum flesh?", "Yes — pitted, cut into pieces, in small amounts. The flesh itself is not toxic."),
            ("Is the plum pit toxic to dogs?", "Yes. Like peach and cherry pits, it contains cyanogenic compounds, and its size makes it a serious choking and obstruction hazard for small dogs."),
            ("Can dogs eat prunes (dried plums)?", "It's best not to. Prunes are sugar-concentrated, easy to over-serve, and commonly cause stomach upset. Fresh pitted flesh is the better form."),
            ("My dog ate a whole plum off the ground — what should I do?", "Call your vet with your dog's size and timing, then watch for 24–48 hours for obstruction signs. If the pit was chewed, treat it as urgent."),
            ("What are the signs of cyanide poisoning from fruit pits?", "Bright-red gums, dilated pupils, rapid or labored breathing, and collapse. Go to a vet immediately — this is an emergency."),
            ("Is plum skin safe for dogs?", "The skin is not toxic, but like peaches it holds pesticide residue. Wash thoroughly before sharing."),
            ("Can dogs eat plum jam or yogurt?", "No. Added sugar, and jams often contain other fruits or sweeteners — check for xylitol, which is highly toxic. Keep all sweetened products away."),
            ("How do I stop my dog eating fallen plums in the yard?", "Pick up fallen fruit daily during the season, fence off the tree if needed, and train a solid 'leave it' — prevention beats emergency vet visits."),
        ],
        "related": ["can-dogs-eat-peaches", "can-dogs-eat-cherries", "can-dogs-eat-grapes", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has swallowed a plum pit or shows breathing changes, contact your veterinarian right away.",
    },
    {
        "slug": "can-dogs-eat-xylitol",
        "url": "/dog-nutrition/can-dogs-eat-xylitol/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Xylitol? No — It Can Be Deadly Fast",
        "description": "Xylitol, found in sugar-free gum and some peanut butters, triggers a fatal insulin surge in dogs. Check every label — and what to do if your dog ate it.",
        "lede": "No — xylitol (birch sugar) is one of the deadliest common ingredients for dogs. A tiny amount triggers a rapid insulin surge, crash blood sugar, and possible liver failure within hours. Check every label.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>absolutely not.</strong> Xylitol — also labeled "birch
        sugar" or "birch sap" — is an artificial sweetener that is harmless to humans but
        one of the most dangerous substances a dog can swallow. It does not take much: a
        few pieces of sugar-free gum can put a small dog in crisis within an hour.</p>

        <h2>Why xylitol is so dangerous</h2>
        <p>In humans, xylitol is absorbed slowly and barely affects insulin. In dogs, the
        body mistakes it for real sugar and releases a <strong>massive insulin surge</strong>.
        The result happens in two stages:</p>
        <ul>
          <li><strong>Stage 1 — hypoglycemia (low blood sugar)</strong>, within 30–60
            minutes: vomiting, weakness, wobbling, collapse, tremors, seizures. This stage
            can be fatal on its own.</li>
          <li><strong>Stage 2 — liver failure</strong>, which can develop 12–72 hours after
            larger doses, and can be fatal even with intensive care.</li>
        </ul>
        <p>A concerning dose can be around <strong>50 mg of xylitol per kg of body
        weight</strong> for blood-sugar crash, and roughly 10 times that for liver injury.
        One piece of many sugar-free gums contains 300–1,000 mg — so <strong>one or two
        pieces can seriously harm a small dog</strong>.</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Rough concerning amount</th><th>Safe amount</th></tr></thead>
          <tbody>
            <tr><td>5 kg (11 lb)</td><td>~250 mg (part of one gum piece)</td><td><strong>0 — none</strong></td></tr>
            <tr><td>10 kg (22 lb)</td><td>~500 mg (about one gum piece)</td><td><strong>0 — none</strong></td></tr>
            <tr><td>20 kg (44 lb)</td><td>~1,000 mg (1–2 gum pieces)</td><td><strong>0 — none</strong></td></tr>
            <tr><td>30 kg (66 lb)</td><td>~1,500 mg (2–3 gum pieces)</td><td><strong>0 — none</strong></td></tr>
          </tbody>
        </table>
<p>If you are holding a packet rather than a number, the <a href="/tools/toxic-food-dose-calculator/">toxic food dose calculator</a> converts grams of xylitol into milligrams per kilogram for your dog's weight and says which of the three thresholds you are in.</p>

        <h2>Product by product: how much is actually in what</h2>
        <p>"A few pieces of gum" is not a dose. The amount of xylitol per unit varies by more than a hundredfold between products, and that spread is why two dogs of the same weight can have completely different outcomes from what sounds like the same story.</p>
        <table>
          <thead><tr><th>Product</th><th>Xylitol per unit</th><th>A 5 kg dog's threshold (250 mg)</th></tr></thead>
          <tbody>
            <tr><td>Sugar-free chewing gum</td><td>0.2–1.0 g per piece</td><td>A quarter of one piece</td></tr>
            <tr><td>Sugar-free mints</td><td>0.02–0.1 g per mint</td><td>3–10 mints</td></tr>
            <tr><td>Xylitol-sweetened peanut butter</td><td>0.5–2 g per 2 tbsp</td><td>Half a teaspoon</td></tr>
            <tr><td>Chewable vitamins and gummies</td><td>0.5–2 g per tablet</td><td>One tablet</td></tr>
            <tr><td>Toothpaste with xylitol</td><td>0.1–0.3 g per brush</td><td>One brush's worth</td></tr>
            <tr><td>Sugar-free baked goods</td><td>1–5 g per serving</td><td>A single bite</td></tr>
          </tbody>
        </table>
        <p>Two entries deserve a second look. <strong>Chewable vitamins</strong> are the quiet one — they sit on a low shelf, they look like dog treats, and a "one a day for humans" product is a multi-gram dose for a small animal. And <strong>peanut butter</strong> is the trap that surprises people, because it is the one food owners routinely use to hide pills. Half a teaspoon of the wrong brand is the threshold for a 5 kg dog.</p>
        <p>This is also why the vet asks for the package rather than the story. "He ate some gum" could mean 200 mg or 3,000 mg, and the treatment differs accordingly.</p>
        <p>Not every "-ol" behaves like xylitol, and the distinction matters when you are reading a label in a hurry. <strong>Sorbitol and maltitol</strong> mostly cause loose stool; they do not trigger the insulin surge. <strong>Erythritol</strong> has no reported hypoglycaemia in dogs, though the data is thin. <strong>Xylitol</strong> is the outlier — the only common sweetener that causes both a blood-sugar crash and liver injury. If a label says xylitol, birch sugar, or E967, stop and call. If it says sorbitol or maltitol, you are watching for diarrhoea rather than an emergency.</p>

        <h2>Where xylitol hides — check these labels</h2>
        <div class="callout warn">Xylitol appears in more products every year. Scan
        ingredient lists on: sugar-free gum and mints, candy, breath strips, sugar-free
        peanut and other nut butters, sugar-free desserts and protein bars, chewable and
        gummy vitamins, mouthwash and toothpaste, some liquid medications, and products
        labeled "birch sugar."</div>
        <p><strong>Peanut butter deserves special attention</strong>: some brands add
        xylitol. Always check before sharing — plain, xylitol-free peanut butter is the
        only kind dogs may have, in small amounts.</p>

        <h2>What to do if your dog ate xylitol</h2>
        <ol>
          <li><strong>Treat it as an emergency</strong> — this is not a wait-and-see
            situation. Contact a veterinarian or pet poison hotline immediately, day or
            night.</li>
          <li><strong>Bring the product label</strong> — the exact product (gum, butter,
            candy) and the xylitol grams per serving let the vet calculate the risk.</li>
          <li><strong>Do not wait for symptoms</strong> — treatment before the blood sugar
            crashes is dramatically more effective.</li>
          <li><strong>Do not induce vomiting</strong> at home unless a professional
            directs you to; a collapsing dog should go straight to the clinic.</li>
          <li><strong>Watch for 72 hours</strong> if the vet advises home monitoring:
            lethargy, vomiting, or yellow gums in the following days can signal liver
            injury.</li>
        </ol>

        <h2>Frequently asked questions</h2>
        """,
        "faq": [
            ("What is xylitol and why is it deadly for dogs?", "It is a sugar alcohol sweetener, sometimes labeled birch sugar. In dogs it triggers a massive insulin release, crashing blood sugar within 30–60 minutes, and larger doses can cause fatal liver failure."),
            ("How much xylitol is toxic to dogs?", "Blood-sugar crash can occur around 50 mg per kg of body weight; liver injury at roughly ten times that. One or two pieces of sugar-free gum can seriously harm a small dog."),
            ("Is xylitol in peanut butter?", "Some brands add it — always check the ingredient list before sharing peanut butter. Look for xylitol, birch sugar, or birch sap on the label."),
            ("What are the first signs of xylitol poisoning?", "Vomiting, sudden weakness, wobbling, collapse, tremors, and seizures — usually within an hour of eating it. Liver injury can follow days later."),
            ("My dog ate sugar-free gum — what should I do?", "Treat it as an emergency. Call a vet or pet poison hotline immediately with the brand and how many pieces — do not wait for symptoms."),
            ("Can dogs recover from xylitol poisoning?", "Yes, if treated early. Dogs treated before or during the blood-sugar crash often recover with glucose support; liver failure cases have a much worse outlook, which is why speed matters."),
            ("Is xylitol bad for cats too?", "Cats appear far less sensitive and rarely eat it, but keep all sweetened products away from every pet anyway."),
            ("Is erythritol or stevia safe for dogs?", "Erythritol and stevia are not known to cause xylitol-type poisoning, but sugar alcohols can cause diarrhea. The safest policy: no sweetened products for dogs at all."),
        ],
        "related": ["can-dogs-eat-peanut-butter", "foods-toxic-to-dogs", "can-dogs-eat-chocolate", "can-dogs-eat-yogurt"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. Xylitol ingestion is an emergency — contact your veterinarian or a pet poison hotline immediately.",
    },
    {
        "slug": "can-dogs-eat-alcohol",
        "url": "/dog-nutrition/can-dogs-eat-alcohol/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Drink Alcohol? No — Even Sips Are Toxic to Dogs",
        "description": "Even a sip can poison a dog: ethanol crashes blood sugar and body temperature. Signs by stage, the hidden sources, and why body weight changes everything.",
        "lede": "No — dogs cannot tolerate alcohol at all. Their small body size means even a sip of a strong drink can cause vomiting, disorientation, low blood sugar, and seizures. Rising dough and fermented foods count too.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>no — never.</strong> Dogs are far more sensitive to alcohol
        than people because of their small body size and faster absorption. There is no
        "just a sip" safe amount: what feels trivial to a human can measurably intoxicate
        a small dog, and severe cases progress to seizures and coma.</p>

        <h2>What alcohol does to a dog</h2>
        <p>Ethanol depresses the central nervous system. In dogs the effect arrives faster
        and hits harder than in humans:</p>
        <ul>
          <li>Vomiting and drooling</li>
          <li>Wobbling, disorientation, glassy eyes</li>
          <li><strong>Low blood sugar</strong> and <strong>low body temperature</strong> —
            two of the most dangerous effects and easy to miss</li>
          <li>Slow breathing, depressed heart rate</li>
          <li>Seizures, and in severe cases, coma or death</li>
        </ul>
        <p>Signs usually appear within <strong>30–60 minutes</strong>, but the full picture
        can take hours — a dog that "slept it off" can still be in trouble.</p>

        <h2>Alcohol hides in places owners don't expect</h2>
        <ul>
          <li><strong>Raw bread dough with yeast</strong> — the most overlooked source: the
            dough keeps rising inside the warm stomach, producing alcohol (and dangerous
            stomach expansion at the same time). See our
            <a href="/dog-nutrition/can-dogs-eat-bread/">bread</a> page for the details.</li>
          <li><strong>Rotten or fermenting fruit</strong> — fallen apples or windfall plums
            fermenting under trees can intoxicate a scavenging dog.</li>
          <li><strong>Desserts</strong> — rum cake, tiramisu, liqueur chocolates
            (chocolate adds its own <a href="/dog-nutrition/can-dogs-eat-chocolate/">
            toxicity</a>).</li>
          <li><strong>Mouthwash and some medications</strong> — many contain significant
            ethanol.</li>
          <li><strong>Spilled drinks at parties</strong> — the classic exposure: guests,
            dropped cups, unattended glasses.</li>
        </ul>

        <h2>What the usual sources actually contain</h2>
        <p>These are typical label ranges rather than a guarantee. The point is that alcohol
        turns up at concentrations nobody expects to have to think about:</p>
        <table>
          <thead><tr><th>Source</th><th>Typical ethanol</th><th>Why it catches owners out</th></tr></thead>
          <tbody>
            <tr><td>Mouthwash</td><td>5&ndash;27%</td><td>A capful measured for a human mouth is a real dose for a 5 kg dog.</td></tr>
            <tr><td>Hand sanitiser</td><td>60&ndash;85%</td><td>Gel licked off a palm or a paw after a walk.</td></tr>
            <tr><td>Vanilla extract</td><td>about 35%</td><td>Measured by the teaspoon in baking, and the bottle sits at nose height.</td></tr>
            <tr><td>Spirits (vodka, rum, whiskey)</td><td>about 40%</td><td>Dropped glasses, unfinished drinks left within reach at a party.</td></tr>
            <tr><td>Wine</td><td>11&ndash;14%</td><td>A knocked-over glass, or a bowl left out after dinner.</td></tr>
            <tr><td>Beer and hard seltzer</td><td>4&ndash;6%</td><td>Low percentage, large volume &mdash; a whole can is still a lot of ethanol.</td></tr>
            <tr><td>&ldquo;Non-alcoholic&rdquo; beer</td><td>up to 0.5%</td><td>Plus hops, which are separately dangerous to dogs.</td></tr>
            <tr><td>Kombucha</td><td>0.5% or less when fresh</td><td>Rises if the bottle keeps fermenting in a warm kitchen.</td></tr>
            <tr><td>Overripe or fallen fruit</td><td>varies</td><td>Ferments on the ground; windfall apples and plums are the classic case.</td></tr>
          </tbody>
        </table>
<p>Volume is not the dose, which is why drinks get measured wrong: the <a href="/tools/toxic-food-dose-calculator/">toxic food dose calculator</a> takes the millilitres and the strength and returns grams of pure ethanol per kilogram against the 5.5&ndash;7.9&nbsp;g/kg lethal figure.</p>

        <h2>Why a small dog is not a small human</h2>
        <p>The percentage is only half of the story. The other half is the dog's weight.
        One 355 ml can of 5% beer holds roughly 14 g of ethanol. Given to an 8 kg dog, that
        is about 1.75 g per kilogram of body weight; given to a 30 kg dog, it is about
        0.47 g/kg &mdash; the same drink delivering nearly four times the dose per kilogram.
        That arithmetic, not the drink, is why a Chihuahua and a Labrador are not facing the
        same emergency after the same spill.</p>

        <h2>How much is dangerous?</h2>
        <p>Because toxicity starts at doses far below what a human would notice, the safe
        amount is <strong>zero</strong>. Rough scale: serious signs can develop in a 10 kg
        dog from the ethanol in a fraction of a standard beer or a few sips of spirits —
        and mixed drinks, dessert alcohols, and raw dough concentrate it further.</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Safe amount</th></tr></thead>
          <tbody>
            <tr><td>Any weight</td><td><strong>0 — no alcohol in any form, ever</strong></td></tr>
          </tbody>
        </table>

        <h2>Alcohol poisoning in dogs: how it progresses</h2>
        <p>Signs arrive in a fairly predictable order, usually within 30&ndash;60 minutes of
        the dog drinking. Which stage you are looking at decides how fast you move:</p>
        <table>
          <thead><tr><th>Stage</th><th>What you see</th><th>What it means</th></tr></thead>
          <tbody>
            <tr><td>Early</td><td>Drooling, vomiting, a wobble in the back legs, glassy eyes</td><td>Call your vet now. Keep the dog warm, quiet and off stairs.</td></tr>
            <tr><td>Moderate</td><td>Disorientation, weakness, tremors, cold ears and pale gums</td><td>Blood sugar and body temperature are falling. This needs a clinic, not a wait-and-see.</td></tr>
            <tr><td>Severe</td><td>Slow or irregular breathing, seizures, unresponsiveness</td><td>Emergency. A small dog can arrive here within an hour of a large dose.</td></tr>
          </tbody>
        </table>
        <p>A dog that appears to have &ldquo;slept it off&rdquo; can still be hypoglycaemic
        hours later. Recovery is not a straight line, which is why the overnight watch
        matters even after the wobble passes.</p>

        <h2>What to do if your dog drank alcohol</h2>
        <ol>
          <li><strong>Call a veterinarian or pet poison hotline immediately</strong>, even
            for a small amount — early support (warmth, fluids, blood-sugar management)
            prevents the worst outcomes.</li>
          <li><strong>Keep the dog warm</strong> — alcohol drops body temperature.</li>
          <li><strong>Note what was drunk</strong> — the type of drink, how much, and when.</li>
          <li><strong>Do not induce vomiting</strong> at home unless directed; a wobbly or
            drowsy dog can aspirate.</li>
          <li><strong>Stay watchful overnight</strong> — effects can deepen for hours.</li>
        </ol>

        <h2>What the vet will do</h2>
        <p>There is no antidote for ethanol. Treatment is supportive, and it targets the two
        things alcohol attacks: warmth and blood sugar. Expect intravenous fluids, dextrose
        if blood glucose is low, active warming, and monitoring for seizures and heart-rate
        changes. Activated charcoal buys little here &mdash; ethanol is absorbed within the
        first hour, long before charcoal could bind much of it. That is also why vomiting
        at home is the wrong instinct: by the time a dog looks drunk, the alcohol is already
        in the bloodstream.</p>

        <h2>Frequently asked questions</h2>
        """,
        "faq": [
            ("Can a dog have a tiny sip of beer?", "No. Even small amounts can lower a dog's blood sugar and body temperature, and small dogs reach toxic levels with very little. There is no safe sip."),
            ("What happens if a dog licks spilled wine or beer?", "A single lick of a low-alcohol drink may cause little more than drool in a large dog, but call your vet for guidance, watch closely for an hour, and keep the dog warm."),
            ("Is raw bread dough really an alcohol risk?", "Yes — yeast ferments inside the warm stomach, producing ethanol while the dough expands. It is a double emergency: alcohol poisoning plus dangerous bloating."),
            ("Can dogs get drunk?", "They can be intoxicated, but it is far more dangerous than in humans — dogs develop hypoglycemia and hypothermia and can seize or slip into a coma."),
            ("My dog ate fermented fruit off the ground — what now?", "Call your vet, keep the dog warm, and watch for wobbling or vomiting. Larger amounts or small dogs need same-day care."),
            ("Is beer safe as a 'cool' summer treat for dogs?", "No. There are special non-alcoholic 'dog beers' on the market with no ethanol; real beer must stay out of reach."),
            ("How long does alcohol stay in a dog's system?", "Signs typically peak within the first hours but can last much longer depending on the dose. Overnight monitoring is standard advice."),
            ("Can dogs drink non-alcoholic beer?", "True non-alcoholic versions without ethanol and without xylitol or hops are generally low risk, but plain water is always the right drink for a dog."),
            ("Are hops dangerous to dogs too?", "Yes. Hops — fresh, spent or in home-brew kits — can trigger malignant hyperthermia in dogs, a rapid and potentially fatal rise in body temperature. It is a separate emergency from the ethanol in beer, and both can be present at once."),
            ("My dog ate rum cake or tiramisu. Does baking burn the alcohol off?", "Not all of it. A baked dessert can retain a meaningful share of the alcohol it was made with, and a small dog does not need much. Treat it as an exposure: call your vet with the dog's weight, the dessert and roughly how much was eaten."),
        ],
        "related": ["can-dogs-eat-bread", "can-dogs-eat-chocolate", "foods-toxic-to-dogs", "can-dogs-eat-cherries"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has consumed alcohol or raw yeast dough, contact your veterinarian or a pet poison hotline immediately.",
    },
    {
        "slug": "can-dogs-eat-caffeine",
        "url": "/dog-nutrition/can-dogs-eat-caffeine/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Have Caffeine? No — Coffee, Tea, Pills Are Toxic",
        "description": "Caffeine is toxic to dogs — coffee, tea, energy drinks, pills, even used grounds. Small dogs reach toxic levels fast. Signs, dose table, and next steps.",
        "lede": "No — caffeine in every form (coffee, tea, energy drinks, pills, grounds) is toxic to dogs. It speeds the heart and nervous system, and small dogs reach dangerous levels with just a lap or two of coffee.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>no — never, in any form.</strong> Caffeine is a stimulant
        that dogs metabolize far more slowly than humans, so it hits their heart and nervous
        system much harder. There is no safe sip of coffee, tea, energy drink, or soda — and
        some of the most dangerous exposures come from things dogs find on the floor:
        <strong>used coffee grounds, tea bags, and dropped pills</strong>.</p>

        <h2>What caffeine does to a dog</h2>
        <p>Caffeine overstimulates the heart and nervous system. Signs typically start
        within <strong>30–60 minutes</strong> and can last many hours:</p>
        <ul>
          <li>Restlessness, pacing, hyperactivity</li>
          <li>Rapid breathing and racing heart rate</li>
          <li>Muscle tremors and twitching</li>
          <li>Vomiting and diarrhea</li>
          <li>Elevated body temperature</li>
          <li>Seizures and collapse in severe cases</li>
        </ul>

        <h2>How much caffeine is dangerous?</h2>
        <p>Mild signs can start around <strong>20 mg of caffeine per kg of body weight</strong>,
        with serious toxicity near 40–60 mg/kg. To put that in scale:</p>
        <table class="dose">
          <thead><tr><th>Source</th><th>Rough caffeine content</th></tr></thead>
          <tbody>
            <tr><td>Brewed coffee (per 250 ml cup)</td><td>~100 mg</td></tr>
            <tr><td>Espresso shot</td><td>~60–80 mg</td></tr>
            <tr><td>Black tea (per cup)</td><td>~45 mg</td></tr>
            <tr><td>Energy drink (per can)</td><td>~80–160 mg</td></tr>
            <tr><td>Cola (per 330 ml can)</td><td>~30–35 mg</td></tr>
            <tr><td>Used coffee grounds (per tablespoon)</td><td>~25–50 mg</td></tr>
            <tr><td>Caffeine pill</td><td>100–200 mg</td></tr>
          </tbody>
        </table>
<p>Cups, tablets and milligrams are three different inputs for the same question — the <a href="/tools/toxic-food-dose-calculator/">toxic food dose calculator</a> converts all of them to mg per kilogram and puts the result against the 140&nbsp;mg/kg canine MLD50.</p>
        <p class="note">A 5 kg (11 lb) dog can show mild signs from roughly 100 mg —
        <strong>a single cup of coffee or half an energy drink</strong>. That is why spilled
        mugs and trash-bin grounds are the most common real-world exposures.</p>

        <h2>Why dogs are not small humans</h2>
        <p>The usual line is that dogs "metabolize caffeine more slowly". True, but too vague to be useful. The numbers matter, and so does the arithmetic behind them.</p>
        <p>Caffeine is cleared by liver enzymes in the cytochrome P450 family, mainly CYP1A2. In dogs the reported elimination half-life is roughly <strong>4.5 to 6 hours</strong>, versus 3 to 7 hours in people — so the half-life alone does not explain the danger.</p>
        <p>What explains it is <strong>dose per kilogram combined with body size</strong>. A 250 ml cup of coffee carries about 100 mg of caffeine. For a 70 kg human that is 1.4 mg/kg, a routine dose. For a 5 kg dog the same cup is 20 mg/kg — precisely the threshold where clinical signs begin. Same cup, same molecule, fourteen times the relative dose.</p>
        <p>A 3 kg cat is worse again: 33 mg/kg from one cup, already in tremor territory. This is why "just a sip" is not a small thing for a small animal.</p>

        <h3>Where the lethal line sits</h3>
        <p>The published LD50 for caffeine in dogs is around <strong>140–150 mg/kg</strong>. Converted into everyday objects:</p>
        <table class="dose">
          <thead><tr><th>Dog weight</th><th>Mild signs (20 mg/kg)</th><th>Severe (40–60 mg/kg)</th><th>LD50 range (140 mg/kg)</th></tr></thead>
          <tbody>
            <tr><td>3 kg</td><td>~60 mg — half a cup of coffee</td><td>~150 mg — 1.5 cups</td><td>~420 mg — 4 cups</td></tr>
            <tr><td>5 kg</td><td>~100 mg — 1 cup</td><td>~250 mg — 2.5 cups</td><td>~700 mg — 7 cups</td></tr>
            <tr><td>10 kg</td><td>~200 mg — 2 cups</td><td>~500 mg — 5 cups</td><td>~1,400 mg — 14 cups</td></tr>
            <tr><td>25 kg</td><td>~500 mg — 5 cups</td><td>~1,250 mg — 12 cups</td><td>~3,500 mg — 35 cups</td></tr>
          </tbody>
        </table>
        <p>Two things this table makes obvious. First, mild signs are reachable with one cup for a small dog — not a theoretical risk. Second, the lethal dose is far away for a large dog but easily closed by <strong>pills</strong>, where one tablet is 100–200 mg. A dropped 200 mg caffeine pill is 40 mg/kg for a 5 kg dog: squarely severe, from a single tablet on the floor.</p>

        <h2>Hidden caffeine sources to watch for</h2>
        <ul>
          <li>Coffee, espresso, tea, and energy drinks — including half-finished mugs</li>
          <li><strong>Used grounds and tea bags</strong> in the trash or compost</li>
          <li>Caffeine and pre-workout pills — potent single doses</li>
          <li>Cola and other caffeinated sodas</li>
          <li>Chocolate-caffeine combinations — mocha desserts and coffee chocolate bars
            stack both toxicities (see our
            <a href="/dog-nutrition/can-dogs-eat-chocolate/">chocolate</a> page)</li>
        </ul>

        <h3>"Decaf" is not zero</h3>
        <p>Decaffeinated coffee still contains 2–15 mg of caffeine per cup, depending on the process used. For a 3 kg dog that is up to 5 mg/kg — below the threshold for clinical signs, but not nothing, and repeated laps from a mug add up. Decaf is not a safe dog drink; it is a lower-risk one that still should not be offered.</p>
        <p>The same applies to tea. Herbal infusions that contain no Camellia sinensis are a different question, but "herbal" on a label does not guarantee safety either — see our guide to <a href="/dog-nutrition/foods-toxic-to-dogs/">foods toxic to dogs</a> for the plant list that matters.</p>

        <h2>What to do if your dog had caffeine</h2>
        <ol>
          <li><strong>Call your veterinarian or a pet poison hotline immediately</strong> —
            even if the amount seems small and your dog seems fine.</li>
          <li><strong>Identify the source and amount</strong> — coffee vs. grounds vs.
            pills matters a lot for dosing.</li>
          <li><strong>Note the time</strong> — early decontamination (within the first
            hour) is the most effective.</li>
          <li><strong>Do not induce vomiting</strong> at home unless a professional tells
            you to.</li>
          <li><strong>Expect monitoring</strong> — because caffeine acts over many hours,
            serious cases are watched at the clinic for tremors and heart rhythm.</li>
        </ol>

        <h2>Frequently asked questions</h2>
        """,
        "faq": [
            ("Can dogs drink a little bit of coffee?", "No. Even one cup can cause tremors and a racing heart in a small dog, and caffeine acts for many hours. There is no safe sip."),
            ("Is decaf coffee safe for dogs?", "It is much lower in caffeine but not zero, and coffee compounds can still upset the stomach. Decaf is not a treat — stick to water."),
            ("Can dogs drink tea?", "No. Black and green tea contain real caffeine, and herbal teas can contain plants that are also unsafe. Skip all tea."),
            ("What about energy drinks or cola?", "Both contain caffeine plus large amounts of sugar — energy drinks can hold 80–160 mg per can, more than a cup of coffee. Never give either."),
            ("My dog ate used coffee grounds from the trash — is that bad?", "Yes — grounds are concentrated caffeine and a common emergency. Call your vet or a poison hotline right away with how much and when."),
            ("How much caffeine is toxic to dogs?", "Mild signs can start around 20 mg per kg of body weight; serious toxicity near 40–60 mg/kg. For a 5 kg dog, roughly one cup of coffee."),
            ("What are the signs of caffeine poisoning in dogs?", "Restlessness, rapid breathing, racing heart, tremors, vomiting, and seizures — usually starting within 30–60 minutes."),
            ("Is caffeine bad for cats too?", "Yes — cats are also sensitive and slower to metabolize it. Keep coffee, tea, and energy drinks away from every pet."),
        ],
        "related": ["can-dogs-eat-chocolate", "can-dogs-eat-alcohol", "foods-toxic-to-dogs", "can-dogs-eat-milk"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has consumed caffeine, contact your veterinarian or a pet poison hotline right away.",
    },
    {
        "slug": "can-dogs-eat-raw-dough",
        "url": "/dog-nutrition/can-dogs-eat-raw-dough/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Raw Dough? No — It's a Double Emergency",
        "description": "Raw yeast dough keeps rising in a dog's warm stomach — painful bloat and alcohol poisoning at once. A drop-everything emergency. Baked bread is different.",
        "lede": "No — raw yeast dough keeps rising inside a dog's warm stomach, causing painful bloat and alcohol poisoning at the same time. It is one of the few kitchen hazards that is a true drop-everything emergency.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>no — and this one is urgent.</strong> Raw dough made with
        yeast is a rare double hazard: the yeast keeps fermenting <em>inside</em> the dog's
        warm stomach, producing <strong>ethanol (alcohol)</strong> and
        <strong>expanding gas</strong> at the same time. The result is alcohol poisoning and
        a bloated, twisted stomach — two emergencies in one.</p>

        <h2>The double emergency, explained</h2>
        <ul>
          <li><strong>Alcohol poisoning</strong> — fermentation produces ethanol right in
            the stomach; dogs absorb it fast. Signs: wobbling, disorientation, drooling,
            low blood sugar and low body temperature (see our
            <a href="/dog-nutrition/can-dogs-eat-alcohol/">alcohol</a> page).</li>
          <li><strong>Stomach bloat</strong> — the dough can expand to several times its
            size. A severely distended stomach is painful, can press on the diaphragm and
            make breathing hard, and in the worst case contributes to gastric torsion —
            a life-threatening twist that needs surgery.</li>
        </ul>

        <h2>Which doughs are the problem?</h2>
        <div class="callout warn">The danger is yeast dough — bread, pizza, rolls, cinnamon
        buns, pretzel dough, and anything left to rise. Baked bread is a different story:
        see our <a href="/dog-nutrition/can-dogs-eat-bread/">bread</a> page for what baked
        bread is safe.</div>
        <ul>
          <li><strong>Bread and roll dough</strong> — the classic holiday-baking exposure.</li>
          <li><strong>Pizza dough</strong> — often sits out to rise at dog height.</li>
          <li><strong>Cinnamon bun and sweet dough</strong> — yeast plus sugar plus raisins
            in some recipes (raisins are <a href="/dog-nutrition/can-dogs-eat-grapes/">
            toxic</a> on their own).</li>
          <li><strong>Non-yeast doughs</strong> — cookie dough is not a bloat/alcohol risk,
            but raw eggs carry salmonella and raw flour has its own (rare) bacterial risk;
            keep all raw dough away.</li>
        </ul>

        <h2>What to do if your dog ate raw yeast dough</h2>
        <ol>
          <li><strong>Call an emergency veterinarian immediately</strong> — do not wait for
            symptoms. This is a same-hour problem, not a watch-it-overnight problem.</li>
          <li><strong>Do not induce vomiting</strong> unless a professional directs you —
            with a distending stomach, vomiting is risky and timing matters.</li>
          <li><strong>Do not give water or food</strong> until the vet advises — fluid can
            feed the rise.</li>
          <li><strong>Note the amount and timing</strong> — how much dough, what kind, and
            when.</li>
          <li><strong>Watch for the red flags</strong> while arranging transport: swollen,
            drum-tight belly; unproductive retching; drooling; weakness; wobbling.</li>
        </ol>

        <h2>Frequently asked questions</h2>
        """,
        "faq": [
            ("Why is raw dough dangerous for dogs?", "Yeast keeps fermenting in the warm stomach, producing alcohol (poisoning) and expanding gas (painful bloat) at the same time — two emergencies in one."),
            ("Is baked bread safe if raw dough is not?", "Plain, fully baked bread in small amounts is generally fine. The hazard is the raw yeast state — see our bread page for the full picture."),
            ("Can pizza dough hurt a dog?", "Yes — it is a yeast dough and a very common exposure because it often rises at counter height. Treat ingestion as an immediate emergency."),
            ("What are the signs of dough bloat in dogs?", "A swollen, drum-tight belly, unproductive retching, drooling, restlessness, weakness, and wobbling. These need an emergency vet now."),
            ("How quickly does raw dough cause problems?", "Rising and fermentation start within minutes and signs can appear within the first hour. Early veterinary treatment — before the dough has risen fully — works best."),
            ("Is cookie dough as dangerous as bread dough?", "Different risk: no yeast means no bloat or alcohol, but raw eggs carry salmonella and raw flour has rare bacterial risk. Still keep it away."),
            ("Can dogs eat dough that has already been baked into bread?", "Yes, in small amounts if plain — no garlic, onion, raisins, or heavy butter and salt. Large amounts of any bread still cause bloating."),
            ("How do I keep my dog safe while baking?", "Keep rising dough covered and out of reach, never leave dough unattended on the counter, and take out the trash promptly — rising-dough smells are irresistible to dogs."),
        ],
        "related": ["can-dogs-eat-bread", "can-dogs-eat-alcohol", "can-dogs-eat-grapes", "foods-toxic-to-dogs"],
        "sources": [
            ("ASPCA Animal Poison Control — People Foods to Avoid Feeding Your Pets",
             "https://www.aspca.org/pet-care/aspca-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Food Hazards",
             "https://www.merckvetmanual.com/toxicology/food-hazards"),
            ("Cornell Riney Canine Health Center — Canine Health Information",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. Raw yeast dough ingestion is an emergency — contact your veterinarian immediately.",
    },
    {
        "slug": "can-dogs-eat-almonds",
        "url": "/dog-nutrition/can-dogs-eat-almonds/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Almonds? Not Recommended — Here's Why",
        "description": "Almonds are not toxic to dogs like macadamia nuts, but they are still a bad treat: choking risk, pancreatitis from fat, and salted flavorings. What to know.",
        "lede": "Almonds are not poisonous to dogs the way macadamia nuts are, but vets still say no: they are a choking hazard, hard to digest, and loaded with fat that can trigger pancreatitis. Salted or flavored almonds are worse.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>not recommended — and one nut is one too many for small
        dogs.</strong> Almonds are not truly toxic the way <a
        href="/dog-nutrition/can-dogs-eat-macadamia-nuts/">macadamia nuts</a> are, which is
        why you will see conflicting answers online. But veterinarians still advise against
        them for three solid reasons: obstruction risk, digestive upset, and the fatty,
        salty ways we usually eat them.</p>

        <h2>Why vets say no to almonds</h2>
        <ul>
          <li><strong>Choking and obstruction.</strong> Almonds are the right size and shape
          to lodge in a small dog's throat or intestine, especially whole and unchewed.</li>
          <li><strong>GI upset.</strong> Dogs digest nuts poorly. A handful can cause vomiting,
          diarrhea, and gas within hours.</li>
          <li><strong>Pancreatitis.</strong> Almonds are high in fat. A large or repeated dose
          can inflame the pancreas — a painful, sometimes life-threatening condition.</li>
          <li><strong>Seasonings.</strong> Salted, wasabi, cocoa-dusted, or honey-roasted
          almonds add sodium and sometimes <a
          href="/dog-nutrition/can-dogs-eat-xylitol/">xylitol-sweetened</a> coatings.</li>
        </ul>

        <h2>Sweet almonds vs bitter almonds: a fifty-fold difference</h2>
        <p>Search "are almonds toxic to dogs" and you get two confident, opposite answers. Both are quoting real chemistry — they are just talking about different nuts.</p>
        <p>Almonds contain amygdalin, the same cyanogenic compound found in cherry and apricot kernels. But the amount varies enormously by variety:</p>
        <table>
          <thead><tr><th>Type</th><th>Amygdalin</th><th>Realistic risk to a dog</th></tr></thead>
          <tbody>
            <tr><td>Sweet almond (what shops sell)</td><td>under 0.1%</td><td>Effectively none from cyanide</td></tr>
            <tr><td>Bitter almond</td><td>3–5%</td><td>Genuine — a few nuts can matter</td></tr>
            <tr><td>Apricot / peach kernel</td><td>3–5%</td><td>Genuine — sold as "healthy" snacks</td></tr>
            <tr><td>Almond extract (concentrated)</td><td>high per ml</td><td>Small volume, real dose</td></tr>
          </tbody>
        </table>
        <p>Cyanide kills by blocking oxygen use in cells, so the signs are dramatic and fast: bright red gums, dilated pupils, rapid shallow breathing, wobbliness, collapse, within 15 to 60 minutes. The oral lethal dose for a dog is roughly <strong>1–2 mg of cyanide per kg</strong>, which works out to something like 5 to 20 bitter almonds for a 10 kg dog — a realistic handful if someone keeps them for baking.</p>
        <p>The practical split: <strong>the bag of supermarket almonds is not a cyanide risk</strong>, it is a choking, fat and salt risk. The things that genuinely are a cyanide risk are bitter almonds, apricot kernels, and concentrated extracts — and those are the ones people leave in low cupboards because they assume they are health food.</p>
        <p>If a dog ate from a bag of ordinary sweet almonds, the clock you are watching is the gut, not the poison line. If it chewed bitter almonds or apricot kernels, treat it as an emergency and call immediately.</p>
        <p>One more category worth naming, because it is sold as health food: <strong>apricot kernels</strong>. They are marketed online as "vitamin B17" or "amygdalin", with claims ranging from unfounded to dangerous, and they run 3–5% amygdalin — the same as bitter almonds. A small bag on a kitchen counter looks like a snack and behaves like a poison. If you keep them, keep them out of reach, and do not let the word "natural" imply "gentler".</p>

        <h2>Almonds by type: what your dog grabbed</h2>
        <table class="dose">
          <thead><tr><th>Type</th><th>Risk level</th><th>What to do</th></tr></thead>
          <tbody>
            <tr><td>Plain raw almond (1–2, large dog)</td><td>Low</td><td>Watch for GI upset</td></tr>
            <tr><td>Plain almond (small dog or puppy)</td><td>Moderate</td><td>Choking risk; call vet if several eaten</td></tr>
            <tr><td>Salted almonds</td><td>Moderate</td><td>Sodium risk; provide water, monitor</td></tr>
            <tr><td>Flavored / cocoa-dusted</td><td>High</td><td>Call vet — may contain toxic flavorings</td></tr>
            <tr><td>Almond butter (xylitol-free, small lick)</td><td>Low–moderate</td><td>Check label first; high fat</td></tr>
            <tr><td>Almond milk (small sip)</td><td>Low</td><td>Usually just GI upset risk</td></tr>
          </tbody>
        </table>

        <h2>Signs to watch after almond ingestion</h2>
        <p>Most healthy dogs that steal one or two plain almonds will be fine, but monitor
        for 24 hours. Call your vet if you see:</p>
        <ul>
          <li>Repeated vomiting or diarrhea</li>
          <li>Gagging, pawing at the mouth, or drooling (possible obstruction)</li>
          <li>Loss of appetite or a painful, hunched belly</li>
          <li>Lethargy lasting more than a few hours</li>
        </ul>
        <p class="note">Toy breeds and puppies are at the highest risk of obstruction. If a
        small dog eats a large quantity, treat it as a same-day veterinary visit.</p>

        <h2>Better nut-free and nut-adjacent treats</h2>
        <p>If you want crunch, skip the nut bowl entirely and reach for safe options:
        carrot coins, apple slices (no seeds), <a
        href="/dog-nutrition/can-dogs-eat-cucumber/">cucumber rounds</a>, or plain air-popped
        popcorn. For a protein-rich bite, small pieces of cooked chicken or <a
        href="/dog-nutrition/can-dogs-eat-salmon/">cooked salmon</a> beat any nut.</p>

        <h2>My dog ate almonds — next steps</h2>
        <ol>
          <li>Estimate the amount and type (salted? flavored? chocolate-covered?).</li>
          <li>Remove access and check for choking or immediate distress.</li>
          <li>For a few plain nuts in a large dog: monitor for 24 hours.</li>
          <li>For small dogs, large amounts, flavored nuts, or any concerning sign: call your
          vet or a pet poison hotline the same day.</li>
        </ol>
        """,
        "sources": [
            ("ASPCA — People Foods to Avoid Feeding Your Pets", "https://www.aspca.org/pet-care/animal-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Cornell Riney Canine Health Center — Dog Owners", "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "related": ["can-dogs-eat-macadamia-nuts", "can-dogs-eat-walnuts", "can-dogs-eat-peanut-butter", "can-dogs-eat-xylitol"],
        "faq": [
            ("Are almonds toxic to dogs?", "Not in the poisonous sense — almonds lack the unknown toxin found in macadamia nuts. But they still cause choking, GI upset, and pancreatitis risk, so vets recommend against feeding them."),
            ("What happens if my dog eats a few almonds?", "For a large dog, one to three plain almonds usually cause no more than mild stomach upset. Watch for vomiting or diarrhea over the next 24 hours and keep water available."),
            ("Are almonds dangerous for small dogs?", "Yes, more so. Their airway and intestine are narrow enough that whole almonds can cause choking or obstruction. If a toy breed eats a handful, call your vet."),
            ("Can dogs drink almond milk?", "A small lick of unsweetened almond milk is not toxic, but it offers no benefit and can cause loose stools. Never give sweetened versions, which may contain xylitol or excess sugar."),
            ("Is almond butter safe for dogs?", "Only xylitol-free almond butter, and only in tiny amounts — it is very high in fat. Always read the ingredient label; some nut butters contain xylitol, which is extremely toxic to dogs."),
            ("What about chocolate-covered almonds?", "Call your vet. This combines two problems: chocolate toxicity and almond fat. The darker the chocolate and smaller the dog, the more urgent it is."),
            ("Can almonds cause pancreatitis in dogs?", "Yes. High-fat foods — including a large almond haul from the trash — can trigger pancreatitis, with vomiting, abdominal pain, and lethargy. This needs veterinary treatment."),
            ("Which nuts are the worst for dogs?", "Macadamia nuts are the most toxic, followed by black walnuts (mold risk). Almonds, cashews, and peanuts are lower toxicity but still discouraged. Moldy nuts of any kind are dangerous."),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten a large quantity of almonds or shows distress, contact your veterinarian or a pet poison hotline.",
    },
    {
        "slug": "can-dogs-eat-walnuts",
        "url": "/dog-nutrition/can-dogs-eat-walnuts/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Walnuts? No — Especially Black Walnuts",
        "description": "Walnuts are a poor treat for dogs: high fat, choking risk, and black walnuts carry a toxic mold. English walnuts are less dangerous but still a firm no.",
        "lede": "Walnuts are not recommended for dogs at all. English walnuts mainly pose choking and pancreatitis risk, but black walnuts can carry a mold toxin that causes tremors and seizures. Moldy walnuts of any kind are an emergency.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>no — and black walnuts are a genuine emergency.</strong>
        Walnuts combine the usual nut problems (fat, choking, poor digestion) with a risk
        many owners never think about: <strong>tremorgenic mold</strong>, which grows on
        walnuts — especially black walnuts — as they sit on the ground or in a damp garage
        bag. That mold produces toxins that cause tremors and seizures in dogs.</p>

        <h2>Two different problems: English vs black walnuts</h2>
        <table class="dose">
          <thead><tr><th>Type</th><th>Main risk</th><th>Urgency</th></tr></thead>
          <tbody>
            <tr><td>English walnut (store-bought, fresh)</td><td>High fat, choking, GI upset</td><td>Monitor</td></tr>
            <tr><td>Black walnut (yard, fallen)</td><td>Tremorgenic mycotoxins</td><td>Same-day vet</td></tr>
            <tr><td>Moldy walnut (any kind)</td><td>Mycotoxins — tremors, seizures</td><td>Emergency</td></tr>
            <tr><td>Walnut shell</td><td>Obstruction, dental damage</td><td>Watch closely</td></tr>
            <tr><td>Candied / spiced walnuts</td><td>Sugar, salt, possibly xylitol</td><td>Call vet</td></tr>
          </tbody>
        </table>

        <h2>What tremorgenic mycotoxins do</h2>
        <p>Molds that grow on decaying nuts produce compounds that overstimulate the nervous
        system. Signs usually appear within 30 minutes to a few hours:</p>
        <ul>
          <li>Muscle tremors that progress to full-body shaking</li>
          <li>Panting, hyperthermia (dangerously high temperature)</li>
          <li>Ataxia (wobbly, drunken gait)</li>
          <li>Seizures in severe cases</li>
        </ul>
        <p class="note">A dog that eats moldy nuts — often stolen from a compost pile, yard,
        or garbage bin — needs veterinary care immediately. With prompt treatment, most
        dogs recover fully.</p>

        <h2>The everyday walnut problems</h2>
        <p>Even a fresh English walnut is a poor choice. Like <a
        href="/dog-nutrition/can-dogs-eat-almonds/">almonds</a> and <a
        href="/dog-nutrition/can-dogs-eat-macadamia-nuts/">macadamia nuts</a>, walnuts are
        calorie-dense and fatty: a steady walnut habit contributes to weight gain and can
        trigger pancreatitis, and a whole nut can obstruct a small dog's intestine. Shells
        add dental fractures and blockage risk.</p>

        <h2>Walnut season hazards</h2>
        <p>If you have a walnut tree — or a neighbor does — autumn is the risky season. Fallen
        walnuts sit on wet ground and mold quickly, and dogs find them fascinating. Rake and
        remove fallen nuts before your dog is let out, and teach a solid <em>leave it</em>
        cue.</p>

        <h2>My dog ate a walnut — what now?</h2>
        <ol>
          <li>Identify the type and condition: fresh store-bought, black, or visibly moldy?</li>
          <li>Estimate the quantity and whether shells were eaten.</li>
          <li>Fresh English walnut, one or two, large dog: monitor for 24 hours.</li>
          <li>Black walnut, moldy nut, many nuts, a small dog, or any tremor: call your vet
          or a pet poison hotline immediately.</li>
        </ol>

        <p>For a safe crunchy snack, stick with carrots, apple slices, or plain <a
        href="/dog-nutrition/can-dogs-eat-popcorn/">air-popped popcorn</a> — and keep the
        nut bowl for the humans.</p>
        """,
        "sources": [
            ("ASPCA — People Foods to Avoid Feeding Your Pets", "https://www.aspca.org/pet-care/animal-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Tremorgenic Neuromycotoxicosis in Dogs", "https://www.merckvetmanual.com/toxicology/mycotoxicoses/tremorgenic-neuromycotoxicosis-in-dogs"),
            ("Cornell Riney Canine Health Center — Dog Owners", "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "related": ["can-dogs-eat-almonds", "can-dogs-eat-macadamia-nuts", "can-dogs-eat-chocolate", "can-dogs-eat-xylitol"],
        "faq": [
            ("Are walnuts toxic to dogs?", "Black walnuts and moldy walnuts can be genuinely toxic due to tremorgenic mycotoxins. Fresh English walnuts are not poisonous, but they are still unhealthy — high fat, choking risk, and possible pancreatitis."),
            ("What if my dog ate one walnut off the floor?", "If it was a fresh, store-bought English walnut and your dog is large, watch for vomiting or diarrhea over 24 hours. If it came from a yard or tree and may have molded, call your vet."),
            ("Why are black walnuts worse for dogs?", "Black walnuts are strongly associated with tremorgenic mycotoxins — poisons from mold that cause tremors, high fever, and seizures. They also drop from trees and mold quickly on the ground."),
            ("Can dogs eat walnut shells?", "No. Shells can crack teeth, splinter, and cause intestinal obstruction. If your dog swallowed shell pieces, monitor for vomiting, constipation, or belly pain and call your vet if anything changes."),
            ("Is walnut oil or walnut butter safe?", "Neither is recommended. The oil is pure fat (pancreatitis risk), and nut butters may contain xylitol or added salt. Stick to dog-safe treats."),
            ("What are the signs of moldy walnut poisoning?", "Tremors that start within minutes to hours, wobbliness, panting, high body temperature, and possibly seizures. This is an emergency — go to a vet immediately."),
            ("Can puppies eat walnuts?", "No. Puppies are smaller, so doses hit harder, and their digestive systems are more sensitive. The obstruction risk is also higher."),
            ("Which nuts can dogs eat safely?", "None are truly 'safe' treats — peanuts are the least risky and plain, unsalted peanut butter (xylitol-free) is common in dog treats. But for crunch, choose carrots or apple slices instead."),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten black walnuts, moldy nuts, or shows tremors, contact your veterinarian or a pet poison hotline immediately.",
    },
    {
        "slug": "can-dogs-eat-ham",
        "url": "/dog-nutrition/can-dogs-eat-ham/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Ham? Small Nibbles Only — Here's Why",
        "description": "Ham is not toxic to dogs, but it is salty, fatty, and often processed with garlic or onion. Occasional small nibbles are okay; regular feeding is not.",
        "lede": "Ham is not poisonous, but it is one of the worst everyday meats for dogs: very salty, high in fat, and often cured with garlic or onion powder. A small plain nibble on a holiday is fine — a ham habit is not.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>only tiny, plain, occasional nibbles — and never as a
        regular treat.</strong> Ham is not toxic, but it concentrates three problems dogs
        do not handle well: <strong>sodium, fat, and seasonings</strong>. This page explains
        where the real risks are and how much ham, if any, fits into a dog's diet.</p>

        <h2>Why ham is a poor fit for dogs</h2>
        <ul>
          <li><strong>Sodium load.</strong> Cured ham can carry 1,000+ mg of sodium per 100 g.
          A dog's daily sodium requirement is a fraction of that; excess causes thirst,
          and in large amounts, sodium ion poisoning.</li>
          <li><strong>Fat and pancreatitis.</strong> Ham is fatty, and fat triggers
          pancreatitis — a painful emergency with vomiting and a hunched belly.</li>
          <li><strong>Curing ingredients.</strong> Many hams are rubbed or injected with
          garlic and onion powder — both toxic to dogs (see <a
          href="/dog-nutrition/can-dogs-eat-onion/">onion</a> and <a
          href="/dog-nutrition/can-dogs-eat-garlic/">garlic</a>).</li>
          <li><strong>Bone danger.</strong> Ham bones — cooked or smoked — splinter into
          fragments that can obstruct or puncture the gut.</li>
        </ul>

        <h2>Sodium, counted against a dog's daily need</h2>
        <p>"High in salt" means nothing without a number to compare it to. A 10 kg dog needs roughly <strong>200 mg of sodium a day</strong> in total, from all food combined. Cured ham runs 1,000–1,200 mg per 100 g.</p>
        <table>
          <thead><tr><th>Ham type (per 100 g)</th><th>Sodium</th><th>Days of a 10 kg dog's sodium need</th></tr></thead>
          <tbody>
            <tr><td>Cooked / boiled ham</td><td>~1,200 mg</td><td>6 days</td></tr>
            <tr><td>Honey-roast ham</td><td>~1,100 mg</td><td>5.5 days</td></tr>
            <tr><td>Prosciutto / dry-cured</td><td>~1,800–2,200 mg</td><td>9–11 days</td></tr>
            <tr><td>"Nitrate-free" deli ham</td><td>~1,000–1,300 mg</td><td>5–6.5 days</td></tr>
            <tr><td>Fresh pork loin (not cured)</td><td>~50–60 mg</td><td>a quarter of a day</td></tr>
          </tbody>
        </table>
        <p>The last row is the point. <strong>Ham is not risky because it is pork — it is risky because it is cured.</strong> A plain roasted pork loin is a perfectly reasonable lean meat for a dog; the same cut turned into ham is a salt bomb. If you want to share meat with your dog, share the unseasoned version.</p>
        <p>At the extreme end, sodium ion poisoning is real: vomiting, tremors, seizures and brain swelling, usually after a dog drinks salt water or eats several hundred milligrams per kilogram at once. A single slice will not do that. A dog that gets into a whole ham will.</p>

        <h2>Ham by form: what's on the plate</h2>
        <table class="dose">
          <thead><tr><th>Form</th><th>Verdict</th></tr></thead>
          <tbody>
            <tr><td>Plain cooked ham, 1–2 small cubes (large dog)</td><td>Okay as a rare treat</td></tr>
            <tr><td>Plain cooked ham, small dog</td><td>Half a cube, rarely</td></tr>
            <tr><td>Honey-glazed / maple ham</td><td>Skip — sugar and glaze</td></tr>
            <tr><td>Ham with glaze containing garlic/onion</td><td>No — toxic seasonings</td></tr>
            <tr><td>Deli / sliced ham (lunchmeat)</td><td>Avoid — highest sodium</td></tr>
            <tr><td>Prosciutto, bacon, salami</td><td>Avoid — salt plus fat plus spice</td></tr>
            <tr><td>Ham bone</td><td>Never — splinter and obstruction risk</td></tr>
            <tr><td>Ham fat trimmings</td><td>No — pancreatitis trigger</td></tr>
          </tbody>
        </table>
        <p class="note">Portion guide: keep any cured meat under roughly 10% of daily
        calories — and for most dogs, a holiday-sized taste is already at that limit.</p>

        <h2>"Nitrate-free" is a label, not a safety claim</h2>
        <p>Uncured hams are marketed with words like "no nitrates added" or "naturally cured", and shoppers reasonably read that as the safer option. Read the ingredient list and you often find celery powder or beetroot powder — both of which are rich in naturally occurring nitrate, which bacteria convert to nitrite in exactly the same way.</p>
        <p>So the cured-meat chemistry is largely unchanged: what differs is the regulatory threshold for how the product may be labelled, not whether nitrite ends up in the meat. And none of it changes the sodium number, which stays at 1,000 mg per 100 g or more.</p>
        <p>For a dog, that means "nitrate-free" ham is not a green light. It is the same treat with the same salt load and the same fat load. The decision should be about quantity and frequency, not about the curing story on the front of the pack.</p>

        <h2>Dogs who should never have ham</h2>
        <ul>
          <li>Dogs with <strong>heart disease or hypertension</strong> (sodium)</li>
          <li>Dogs with a history of <strong>pancreatitis</strong> (fat)</li>
          <li>Dogs on <strong>weight management</strong> plans</li>
          <li>Dogs with <strong>kidney disease</strong> (sodium and protein load)</li>
          <li>Any dog on a prescribed therapeutic diet</li>
        </ul>

        <h2>Signs your dog had too much ham</h2>
        <ul>
          <li>Excessive thirst and urination (sodium)</li>
          <li>Vomiting or diarrhea within hours (fat and salt)</li>
          <li>Hunched posture, praying position, belly pain (pancreatitis — vet now)</li>
          <li>Lethargy and loss of appetite lasting into the next day</li>
        </ul>

        <p>If you want a meat treat that is actually designed for dogs, plain cooked
        <a href="/dog-nutrition/can-dogs-eat-chicken/">chicken</a> or <a
        href="/dog-nutrition/can-dogs-eat-salmon/">salmon</a> gives the flavor without the
        salt and fat load.</p>
        """,
        "sources": [
            ("ASPCA — People Foods to Avoid Feeding Your Pets", "https://www.aspca.org/pet-care/animal-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Salt Toxicity", "https://www.merckvetmanual.com/toxicology/salt-toxicity-in-animals"),
            ("Cornell Riney Canine Health Center — Dog Owners", "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "related": ["can-dogs-eat-chicken", "can-dogs-eat-salmon", "can-dogs-eat-garlic", "foods-toxic-to-dogs"],
        "faq": [
            ("Can dogs eat ham at all?", "A small plain nibble occasionally is not harmful for a healthy dog. But ham is high in sodium and fat and often cured with garlic or onion powder, so it should never be a regular treat."),
            ("What happens if my dog eats a lot of ham?", "Expect thirst and possibly vomiting or diarrhea from the salt and fat. A large amount can trigger pancreatitis — watch for belly pain, hunched posture, and repeated vomiting, and call your vet."),
            ("Can dogs eat ham bones?", "No. Cooked or smoked ham bones splinter into sharp fragments that can obstruct or puncture the digestive tract. That risk applies to the bone itself, regardless of the meat."),
            ("Is deli ham okay for dogs?", "It is the worst form — lunchmeat carries the highest sodium plus preservatives. If you must share, use plain home-cooked ham instead and keep it to a tiny piece."),
            ("Can puppies eat ham?", "Better not. Puppies have smaller tolerances for salt and fat, and their developing digestive systems are more easily upset. Stick to puppy-formulated food and treats."),
            ("Is ham toxic like onion or chocolate?", "No — ham itself is not poisonous. The danger comes from sodium, fat, and the garlic or onion seasonings often used in curing and glazes."),
            ("My dog ate ham with the bone — what do I do?", "Watch for choking, gagging, vomiting, constipation, or belly pain over the next few days. Do not induce vomiting (bone fragments can cause damage coming back up). Call your vet for guidance, especially for a small dog."),
            ("What meat can dogs eat instead of ham?", "Plain, cooked, unseasoned chicken, turkey, or salmon. These give the same meaty flavor with a fraction of the salt and fat — and no curing ingredients."),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten a large amount of ham, a ham bone, or shows distress, contact your veterinarian.",
    },
    {
        "slug": "can-dogs-eat-ice-cream",
        "url": "/dog-nutrition/can-dogs-eat-ice-cream/",
        "pillar": "dog-nutrition",
        "title": "Can Dogs Eat Ice Cream? Mostly No — Safer Options Inside",
        "description": "Most dogs should skip ice cream: lactose, sugar, and dangerous flavorings like xylitol or chocolate. A tiny vanilla lick is low risk. Dog-friendly swaps.",
        "lede": "Ice cream is not toxic in itself, but between lactose upset, sugar, and flavorings like chocolate or xylitol, it is a treat to skip. A small lick of plain vanilla is low risk — a bowl is not, and some flavors are emergencies.",
        "eyebrow": "DOG NUTRITION",
        "experts": [
            "The veterinarians of the ASPCA Animal Poison Control Center",
            "The toxicology specialists at the Cornell Riney Canine Health Center",
        ],
        "checked": "2026-10-24",
        "body": """
        <p>Short answer: <strong>a tiny lick of plain vanilla is low risk — a bowl is not,
        and some flavors are outright dangerous.</strong> Ice cream stacks four problems:
        most adult dogs are lactose intolerant, it is sugar-dense, it is fatty, and its
        flavorings can include genuinely toxic ingredients.</p>

        <h2>The four problems with ice cream</h2>
        <ul>
          <li><strong>Lactose.</strong> After puppyhood, many dogs produce little lactase.
          Milk-based ice cream commonly causes gas, bloating, and diarrhea within hours.</li>
          <li><strong>Sugar.</strong> Regular sugar contributes to obesity and dental disease,
          and is off-limits for diabetic dogs.</li>
          <li><strong>Fat.</strong> Cream is rich enough to contribute to pancreatitis risk
          in susceptible dogs.</li>
          <li><strong>Toxic flavorings.</strong> Chocolate, coffee, macadamia, raisin, and
          xylitol-sweetened "sugar-free" varieties are all hazardous (see <a
          href="/dog-nutrition/can-dogs-eat-xylitol/">xylitol</a> and <a
          href="/dog-nutrition/can-dogs-eat-chocolate/">chocolate</a>).</li>
        </ul>

        <h2>Why lactose hits adult dogs so hard</h2>
        <p>"Lactose intolerant" gets used loosely, but for dogs it is close to the norm rather than the exception. Mammals are built to digest milk as puppies; after weaning, lactase activity falls, and in most dogs it drops sharply. They keep the ability to drink milk in the sense that nothing toxic happens — they lose the ability to break the sugar down cleanly.</p>
        <p>The arithmetic explains the mess. A single scoop of ice cream is roughly 65 g and carries about 4 g of lactose. Undigested lactose reaches the colon, draws water in by osmosis, and gets fermented by bacteria — which is why the result is gas, cramping and loose stool rather than vomiting.</p>
        <p>Timing matters when you are trying to work out what caused a bad night: lactose signs land <strong>8 to 12 hours</strong> after the scoop, not within the hour. If your dog is sick 30 minutes after eating, look for a toxic flavouring instead, not the dairy.</p>

        <h2>Flavors ranked: from okay-ish to emergency</h2>
        <table class="dose">
          <thead><tr><th>Flavor</th><th>Risk</th></tr></thead>
          <tbody>
            <tr><td>Plain vanilla (one small lick)</td><td>Low — monitor for GI upset</td></tr>
            <tr><td>Strawberry or plain fruit swirl</td><td>Low–moderate (sugar, lactose)</td></tr>
            <tr><td>Cookies and cream / caramel</td><td>Moderate — sugar plus sometimes chocolate bits</td></tr>
            <tr><td>Chocolate any form</td><td>Hazard — call vet for amounts eaten</td></tr>
            <tr><td>Coffee or mocha</td><td>Hazard — caffeine toxicity</td></tr>
            <tr><td>Rocky road / rum raisin</td><td>Hazard — raisins and alcohol</td></tr>
            <tr><td>Sugar-free (xylitol)</td><td>Emergency — even small amounts</td></tr>
            <tr><td>Vanilla with macadamia mix-in</td><td>Emergency — macadamia toxicity</td></tr>
          </tbody>
        </table>

        <h2>The "sugar-free" scoop that is a genuine emergency</h2>
        <p>This is the part that gets missed. Sugar-free ice cream, frozen yoghurt and "diet" popsicles are usually sweetened with <strong>xylitol</strong> or another sugar alcohol, and xylitol is one of the most dangerous things a dog can eat per gram.</p>
        <p>The thresholds are small enough to be frightening. Hypoglycaemia (a crash in blood sugar) can start at about <strong>0.1 g of xylitol per kg</strong> of dog; liver failure is reported from around <strong>0.5 g/kg</strong>. A typical sugar-free ice cream carries 5–10 g of xylitol per 100 g.</p>
        <table>
          <thead><tr><th>Dog weight</th><th>Xylitol dose for a sugar crash</th><th>That is roughly</th></tr></thead>
          <tbody>
            <tr><td>3 kg</td><td>0.3 g</td><td>6 g of sugar-free ice cream — a teaspoon</td></tr>
            <tr><td>5 kg</td><td>0.5 g</td><td>10 g — a teaspoon and a half</td></tr>
            <tr><td>10 kg</td><td>1.0 g</td><td>20 g — one tablespoon</td></tr>
            <tr><td>25 kg</td><td>2.5 g</td><td>50 g — half a scoop</td></tr>
          </tbody>
        </table>
        <p>Read that table again: for a 5 kg dog, <strong>a teaspoon and a half</strong> is the threshold, not a bowl. Signs appear within 30 to 60 minutes — wobbliness, weakness, collapse, sometimes vomiting — and this is a treat-at-the-vet case, not a monitor-at-home case.</p>
        <p>If you already know the dog ate a xylitol-sweetened product, call the vet before you finish reading this page, and take the packaging with you. Our <a href="/dog-nutrition/can-dogs-eat-xylitol/">xylitol page</a> has the full dose detail.</p>

        <h2>What about dog ice cream and frozen dog treats?</h2>
        <p>Pet-store "dog ice cream" and frozen yogurts made for dogs are lactose-reduced
        or dairy-free and sweetened appropriately — those are fine in moderation. Even
        simpler, DIY frozen treats work great: freeze plain <a
        href="/dog-nutrition/can-dogs-eat-yogurt/">xylitol-free yogurt</a> with mashed
        <a href="/dog-nutrition/can-dogs-eat-blueberries/">blueberries</a> in an ice cube
        tray, or freeze small cubes of <a
        href="/dog-nutrition/can-dogs-eat-watermelon/">seedless watermelon</a>.</p>

        <h2>My dog ate ice cream — what now?</h2>
        <ol>
          <li>Identify the flavor and estimated amount — especially chocolate, coffee,
          raisin, macadamia, or any sugar-free product.</li>
          <li>Toxic flavor: call your vet or a pet poison hotline immediately with details.</li>
          <li>Plain vanilla or fruit: expect possible loose stools; keep water available and
          monitor for 24 hours.</li>
          <li>Diabetic dogs: check glucose per your vet's protocol after any sugary treat.</li>
        </ol>
        <p class="note">Puppies and small dogs feel lactose and sugar effects fastest —
        the same lick that does nothing to a Labrador can scramble a Chihuahua's stomach.</p>
        """,
        "sources": [
            ("ASPCA — People Foods to Avoid Feeding Your Pets", "https://www.aspca.org/pet-care/animal-poison-control/people-foods-avoid-feeding-your-pets"),
            ("Merck Veterinary Manual — Adverse Reactions to Foods", "https://www.merckvetmanual.com/management-and-nutrition/nutrition-small-animals/nutrition-in-disease-management-in-small-animals"),
            ("Cornell Riney Canine Health Center — Dog Owners", "https://www.vet.cornell.edu/departments-centers-and-institutes/riney-canine-health-center/canine-health-information"),
        ],
        "related": ["can-dogs-eat-yogurt", "can-dogs-eat-milk", "can-dogs-eat-chocolate", "can-dogs-eat-xylitol"],
        "faq": [
            ("Can dogs eat a little bit of ice cream?", "One small lick of plain vanilla is low risk for a healthy adult dog. Expect possible gas or loose stools from lactose. Anything more than a lick invites stomach upset and unneeded sugar."),
            ("Is ice cream toxic to dogs?", "Plain ice cream is not toxic, but flavors containing chocolate, coffee, macadamia nuts, raisins, or xylitol absolutely are. Sugar-free ice cream is the most dangerous — xylitol can be fatal in small amounts."),
            ("What happens if my dog eats chocolate ice cream?", "Call your vet or a pet poison hotline with the amount eaten and your dog's weight. Chocolate toxicity depends on cocoa concentration and body size — dark chocolate ice cream is far more serious than a tiny taste of milk-chocolate swirl."),
            ("Can puppies have ice cream?", "No. Puppies are more sensitive to lactose and sugar, and their calorie budget is tiny. If you want to celebrate, use a puppy-safe frozen treat made for dogs."),
            ("Why does ice cream give my dog diarrhea?", "Most adult dogs are lactose intolerant — they lack the enzyme to digest milk sugar. The lactose ferments in the gut, producing gas, cramping, and loose stools within hours."),
            ("Can dogs eat dog ice cream from the pet store?", "Yes, in moderation. These products are formulated lactose-reduced or dairy-free without toxic sweeteners. Check the label for xylitol anyway, and treat it as an occasional reward."),
            ("What can I give my dog instead of ice cream?", "Freeze xylitol-free plain yogurt with mashed blueberries, or freeze seedless watermelon cubes. Frozen carrot coins also work as a crunchy summer treat."),
            ("My dog ate sugar-free ice cream — is that an emergency?", "Yes, if it contains xylitol (also called birch sugar). Go to a vet immediately and bring the packaging. Xylitol can cause life-threatening low blood sugar and liver failure in dogs."),
        ],
        "disclaimer": "This page is general safety information, not a substitute for veterinary care. If your dog has eaten ice cream containing chocolate, xylitol, or other hazardous ingredients, contact your veterinarian or a pet poison hotline immediately.",
    },
    # ---------------- Cat health & behaviour (batch 2, 2026-10-17) ----------------
    {
        "slug": "cat-hairballs",
        "pillar": "cat",
        "title": "Cat Hairballs — What's Normal and When to Worry",
        "url": "/cat/cat-hairballs/",
        "description": "How often cat hairballs are normal, how to tell a hairball from an asthma cough, what actually shifts them, and the warning signs that mean a vet today.",
        "lede": "A hairball now and then is normal grooming housekeeping. The pattern is what matters — how often, how easily, and whether your cat is otherwise fine.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>What a hairball actually is</h2>
        <p>A hairball is not a ball. It forms in the stomach and comes up as a compact, cigar-shaped tube of fur matted together with digestive fluid and sometimes a little food — long rather than round because it has just been squeezed through the oesophagus on the way out. The technical name, trichobezoar, simply means a mass of hair in the stomach.</p>
        <p>Two things follow from that anatomy. First, the fur gets in by grooming: a cat's tongue is covered in backward-facing hooks called papillae that comb loose undercoat out of the coat and into the mouth. Most of what is swallowed travels the whole gut and leaves in the stool — you are seeing only the fraction that does not. Second, bringing a hairball up is a <em>gut</em> event: the stomach contracts and pushes it up. That is why a cat who heaves every day and produces nothing is not dealing with a stubborn hairball. It is probably not dealing with a hairball at all.</p>

        <h2>Hairball or cough? The distinction that decides everything</h2>
        <p>This is the most useful thing on this page, because from across the room the two look nearly identical — and confusing them is one of the main reasons feline asthma goes undiagnosed for months. International Cat Care says it plainly in its asthma guidance: coughing in cats "can sometimes look like your cat is trying to be sick, and may be mistaken for 'hairballs' as your cat may retch or gag after coughing with their neck stretched out and body crouched low to the ground."</p>
        <table>
          <tr><th style="text-align:left">What you are looking at</th><th style="text-align:left">Hairball</th><th style="text-align:left">Cough (possible asthma)</th></tr>
          <tr><td>Sound</td><td>Wet retching and gagging that builds to a heave</td><td>Dry, harsh, repetitive — a run of short hacks</td></tr>
          <tr><td>Body</td><td>Crouched, head lowered toward the floor</td><td>Crouched low, neck stretched forward, shoulders braced</td></tr>
          <tr><td>What comes out</td><td>A tube of fur, sometimes with fluid or food</td><td>Nothing, or a little foam</td></tr>
          <tr><td>Afterwards</td><td>Cat shakes off, eats, carries on</td><td>Cat swallows, may wheeze or breathe faster for a while</td></tr>
          <tr><td>Pattern</td><td>Occasional, clustered in shedding season</td><td>Bouts several times a day or week, often at rest</td></tr>
        </table>
        <p>If you cannot tell, film it. Vets ask for a phone video for exactly this reason — the sound and the posture on playback settle in ten seconds what a description cannot. Count resting breaths while you are at it: a calm cat takes roughly 15 to 30 a minute, and a resting rate that stays well above that across a few checks is worth mentioning.</p>
        <p>Why push on this? Because asthma is not rare. International Cat Care puts typical onset in adult cats at around six to nine years old, notes that Siamese and related breeds are over-represented, and lists household irritants — perfumes, sprays, smoke, dusty cat litter — among the things that set off inflamed airways. If the episodes are dry and produce nothing, the next step is a vet and a video, not a hairball paste. Swapping out a very dusty litter is worth doing on its own account; the setup guidance is in our <a href="/cat/cat-not-using-litter-box/">litter box guide</a>.</p>

        <h2>How often is normal</h2>
        <table>
          <tr><th style="text-align:left">Pattern</th><th style="text-align:left">What it usually means</th><th style="text-align:left">What to do</th></tr>
          <tr><td>One every week or two, long-haired cat, shedding season</td><td>Normal grooming load</td><td>Brush more often; nothing else needed</td></tr>
          <tr><td>None at all, short-haired cat</td><td>Also normal — short coats usually clear fur through the gut</td><td>Nothing</td></tr>
          <tr><td>Two or more a week, or a sudden jump</td><td>More fur going in, or slower transit out</td><td>Fix the grooming routine first; vet check if it holds for a month</td></tr>
          <tr><td>Heaving with nothing produced, repeatedly</td><td>Probably a cough, or a blockage</td><td>Vet — see the table above and the section below</td></tr>
          <tr><td>Vomiting that is not hair, plus weight loss or appetite change</td><td>Not a hairball problem</td><td>Vet workup for gut disease</td></tr>
        </table>
        <p>A word on the low end. "He has always had hairballs" is the sentence that hides a lot: a count that has quietly doubled over a year, or a first-ever hairball in a twelve-year-old, deserves a check even though the raw number looks small. You are looking for a change in that cat's own baseline, not a national average.</p>

        <h2>Why the count goes up</h2>
        <p><strong>Coat type.</strong> Double coats and long coats — Maine Coon, Persian, Ragdoll, British Longhair, and most indoor crossbreeds with a thick undercoat — hold far more loose fur than a short single coat, and the undercoat, not the visible topcoat, is what ends up swallowed.</p>
        <p><strong>Season.</strong> There are two spikes a year, spring and autumn, when daylight length shifts the coat. Spring is usually the bigger one. A cat that drops two hairballs a week for three weeks in April and none in July is following the shed, not developing a disease.</p>
        <p><strong>Indoor air and water.</strong> Heated rooms in winter are dry, and dry conditions mean more static, more loose fur and a cat drinking less. Fur that moves through a well-hydrated gut moves faster.</p>
        <p><strong>Grooming behaviour.</strong> A cat who grooms more swallows more. Itch from fleas, a skin allergy, or plain stress all raise grooming time — so frequent hairballs can be the visible tip of an over-grooming problem, which is a different investigation.</p>

        <h2>What actually reduces them</h2>
        <ol>
          <li><strong>Brush the undercoat, not the topcoat.</strong> An undercoat rake or a fine-toothed grooming comb reaches the loose layer a soft bristle brush glides straight over. Two or three short sessions a week beat one long one that the cat starts avoiding; daily during the spring shed for a double-coated cat. Fur you remove is fur that never gets swallowed, which makes this the only intervention that works at the source.</li>
          <li><strong>Get water in.</strong> A fountain, a wider bowl, or shifting part of the diet to wet food. This matters more than fibre, and it is the step most hairball articles skip.</li>
          <li><strong>Fibre — modest, not magic.</strong> Hairball-control diets raise insoluble fibre, and some cats do better on them. Adding random fibre supplements on top of a complete diet mainly changes stool quality and calorie intake, so treat a diet change as a trial with a review date rather than a permanent switch made in one go.</li>
          <li><strong>Malt paste as a course, not a habit.</strong> Lubricant pastes help a cat shift a backlog during a shed. The petroleum and mineral-oil based ones can interfere with absorption of the fat-soluble vitamins A, D, E and K when used daily for months, so use them for a flare and stop at the end of it — and check with your vet first if the cat is on any other medication.</li>
          <li><strong>Play.</strong> Five to ten minutes of stalking-and-pouncing play in the evening costs nothing and cuts bored over-grooming, which is a real source of swallowed fur in indoor cats.</li>
          <li><strong>Do not shave.</strong> A coat insulates against heat as well as cold, shaving does not switch off the follicle cycle, and clipped skin is exposed skin. A lion clip is a decision about matting or a medical problem, not a hairball fix.</li>
        </ol>

        <h2>What doesn't help</h2>
        <p>Butter, cooking oil, and "a bit of Vaseline on the paw" are the three folk remedies that come up most often, and all three add a fat load the gut did not ask for. The usual result is greasy diarrhoea; in a cat with a sensitive pancreas it is a genuine risk rather than a messy inconvenience. Cat grass is harmless for most cats and does make some of them sick, which is not the same as reducing hairballs. Hairball treats are fine as treats — just read the label, because plenty of them are malt or petroleum jelly at a markup.</p>

        <h2>The other end of the pattern: coat and gut together</h2>
        <p>A senior cat who grooms less will develop mats, and that is worth a check in its own right, because stiff joints make the twist-and-stretch of grooming painful — an arthritic cat is not being lazy. The opposite pattern is just as informative: sudden over-grooming that leaves bald patches or broken hairs is usually fleas, a skin allergy, or stress, not a hairball problem, and no paste will touch it. If the coat change came with hiding, appetite shifts or accidents, read <a href="/cat/signs-of-stress-in-cats/">signs of stress in cats</a> before assuming it is fur. Hairballs are a plumbing symptom; the coat and the gut tell the story together.</p>

        <h2>When it becomes a same-day vet visit</h2>
        <div class="callout warn">A fur mass lodged in the intestine (a true trichobezoar) is uncommon, but it is the reason not to shrug off a cat who keeps trying and produces nothing. Treat these as same-day: repeated unproductive retching, refusing food for a day, no stool for two days or straining to pass one, a belly that feels hard or hurts when touched, and a cat who is flat and hiding.</div>
        <p>The breathing emergency is a different line, and it is the one people wait too long on: open-mouth breathing while resting, a chest working hard and fast, or gums going grey-blue. Cats are obligate nose-breathers, so a cat sitting still with its mouth open is in trouble now, not later.</p>
        """,
        "faq": [
            ("How often is it normal for a cat to bring up hairballs?", "Roughly once every one to two weeks is common, more in long-haired cats during shedding season, and many short-haired cats produce none at all in a year. Several a week, or a sudden increase in an older cat, warrants a vet check."),
            ("How can I tell a hairball from a cough?", "Watch what comes out and what the body does. A hairball ends with a tube of fur after wet retching, and the cat then carries on normally. A cough is dry and repetitive with the neck stretched forward, and produces nothing or a little foam — that pattern points at the airways, not the stomach, and needs a vet."),
            ("Can a hairball actually cause a blockage?", "Yes, though it is uncommon — a compacted fur mass can lodge in the intestine. Repeated retching with nothing produced, appetite loss, constipation, or a hard, painful belly are same-day vet signs."),
            ("Do hairball-control diets and pastes work?", "They can help move a backlog — added fibre and lubricant pastes are the usual tools. Grooming is still the bigger lever, because it stops fur at the source, and daily long-term use of oil-based laxatives is not something to settle into without veterinary advice."),
            ("Is it safe to give my cat butter or oil for hairballs?", "No, that is the wrong lever. Butter and cooking oil add fat that can trigger diarrhoea and, in a sensitive cat, pancreatitis, without moving fur along any better than a proper lubricant paste. Ask your vet before using any home remedy."),
        ],
        "related": ["why-does-my-cat-meow-at-night", "cat-scratching-furniture", "signs-of-stress-in-cats"],
        "sources": [
            ("International Cat Care — Hairballs in Cats",
             "https://icatcare.org/advice/hairballs-in-cats/"),
            ("International Cat Care — Asthma and Chronic Bronchitis in Cats",
             "https://icatcare.org/advice/asthma-in-cats/"),
            ("International Cat Care — Grooming Your Cat",
             "https://icatcare.org/articles/grooming-your-cat"),
            ("Cornell Feline Health Center",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center"),
        ],
        "checked": "2026-11-04",
        "disclaimer": "Cat health guidance only. Frequent vomiting, retching without a hairball, or a bloated, painful belly need a veterinarian the same day.",
    },
    {
        "slug": "why-does-my-cat-meow-at-night",
        "pillar": "cat",
        "title": "Why Does My Cat Meow at Night? Constant & Excessive Fix",
        "url": "/cat/why-does-my-cat-meow-at-night/",
        "description": "Why does my cat meow at night, excessively, or constantly? Night calls by sound and age, the evening routine that works, and the illness signs to rule out.",
        "lede": "A cat yelling at your bedroom door at 3 a.m. is not being difficult. The cause is usually energy, hunger, or a habit you accidentally trained — and the fix is a routine, not a punishment. If your cat meows constantly, the same step-by-step solution usually applies.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>Cats are crepuscular, not nocturnal</h2>
        <p>Cats are most active at dawn and dusk — the hunting hours of their wild ancestors. A cat that slept all day and got no exercise while you were at work is wide awake exactly when you are falling asleep. Some night noise is therefore normal; the goal is to move it, not to erase it.</p>
        <p>This matters for the plan below. You are not trying to switch a nocturnal animal to your schedule. You are trying to shift two peaks of activity — dawn and dusk — so that the dawn peak lands after your alarm rather than at 4 a.m.</p>

        <h2>Start with the sound: four night calls</h2>
        <p>Owners who say "my cat won't stop meowing at night" are usually describing one of four different sounds. They need different responses, and treating them all the same is why most behaviour plans fail.</p>
        <table>
          <tr><th style="text-align:left">What you hear</th><th style="text-align:left">What it usually means</th><th style="text-align:left">First thing to try</th></tr>
          <tr><td>Short, repeated meow at the bedroom door</td><td>A request — food, company, an open door</td><td>Full evening routine below; then stop responding</td></tr>
          <tr><td>Long, drawn-out yowl, often while walking around</td><td>Disorientation, pain, or hormonal calling</td><td>Vet check; if unneutered, neutering</td></tr>
          <tr><td>Loud calling that started in the last few weeks</td><td>Usually medical — thyroid, blood pressure, pain</td><td>Book a vet visit before any behaviour plan</td></tr>
          <tr><td>Chirping or trilling at a window</td><td>Prey drive — a moth, a bird, another cat outside</td><td>Close the blind. This one is harmless</td></tr>
        </table>
        <div class="callout">If the call is new and your cat is over seven, skip straight to the vet section. A cat that never called at night and suddenly does is reporting a change in its body, not asking for attention.</div>

        <h2>Age changes the answer</h2>
        <p>The same 3 a.m. meow has completely different likely causes in a one-year-old and a fourteen-year-old. Sort your cat into one of these three groups before you pick a plan.</p>
        <table>
          <tr><th style="text-align:left">Age</th><th style="text-align:left">Most likely causes, in order</th><th style="text-align:left">What works</th></tr>
          <tr><td>Under 1 year (kitten)</td><td>Leftover energy; hunger; teething discomfort</td><td>Three or four short play sessions a day, not just one at night. Kittens genuinely need more play than adults</td></tr>
          <tr><td>1–7 years (adult)</td><td>A habit that has been rewarded; boredom; a long gap between dinner and breakfast</td><td>Evening routine plus a timed feeder. This is the group that improves fastest</td></tr>
          <tr><td>7 years and over (senior)</td><td>Medical first — thyroid, blood pressure, kidney, joint pain, cognitive change — then hunger or habit</td><td>Vet visit and bloodwork before any training. Behaviour work comes after the medical picture is clear</td></tr>
        </table>

        <h2>The usual suspects</h2>
        <ul>
          <li><strong>Leftover energy with nowhere to go</strong> — especially in kittens and young adults. A cat that slept 16 hours has a full tank at midnight.</li>
          <li><strong>Hunger</strong> — a cat fed dinner at 6 p.m. is genuinely hungry by 4 a.m., and learns very quickly that calling brings a person with a bowl.</li>
          <li><strong>Trained behaviour</strong> — if meowing has ever produced food, an open door, or even a scolding, it was rewarded. Attention of any kind counts, including negative attention.</li>
          <li><strong>Boredom in a single-room flat</strong> — nothing to climb, nothing to watch, nothing to hunt. Vertical space and a window with a view do more than most toys.</li>
          <li><strong>Unneutered cats</strong> yowl to find mates, and an outdoor cat visible through the window can trigger territory calling that has nothing to do with you.</li>
        </ul>

        <h2>The evening routine that works</h2>
        <p>Cats run on a natural cycle: hunt, catch, kill, eat, groom, sleep. You can borrow it. The sequence matters more than the exact clock times, but keeping them steady is what builds the habit.</p>
        <table>
          <tr><th style="text-align:left">Time</th><th style="text-align:left">What you do</th><th style="text-align:left">Why</th></tr>
          <tr><td>Early evening</td><td>10–15 minutes with a wand toy, worked hard</td><td>Burns the energy that would otherwise arrive at 3 a.m.</td></tr>
          <tr><td>Before bed</td><td>A second, shorter play session</td><td>Two peaks in the evening beat one long one</td></tr>
          <tr><td>Right after play</td><td>The main meal of the day</td><td>Hunt then eat then groom then sleep is the natural order</td></tr>
          <tr><td>After the meal</td><td>Quiet enrichment — puzzle feeder, box, scratching post</td><td>Gives a second outlet without waking you</td></tr>
          <tr><td>Lights out</td><td>Nothing. No response to calling</td><td>Every response, including "be quiet", restarts the habit</td></tr>
        </table>
        <div class="callout">An automatic feeder that opens at 5 a.m. breaks the link between <em>you</em> and breakfast — the single most effective fix for food-driven dawn calling. It also removes you from the equation entirely, which is the point.</div>

        <h2>The three fixes compared</h2>
        <p>Most advice names one fix and implies it fixes everything. It does not. Here is what each of the three main interventions actually does, so you start with the one that matches your cat's cause.</p>
        <table>
          <tr><th style="text-align:left">Fix</th><th style="text-align:left">What it actually fixes</th><th style="text-align:left">Cost</th><th style="text-align:left">Works within</th><th style="text-align:left">Won't help</th></tr>
          <tr><td>Evening play-and-feed routine (above)</td><td>Energy-driven and habit-driven calling — the most common cause in young cats</td><td>Free</td><td>1–2 weeks, after ~3 louder nights</td><td>Medical calling; hunger on its own</td></tr>
          <tr><td>Automatic timed feeder</td><td>Food-driven dawn calling — breaks the <em>you bring breakfast</em> link</td><td>Roughly $25–$60</td><td>A few days once set</td><td>Boredom, habit or illness calling</td></tr>
          <tr><td>Pheromone diffuser</td><td>Anxiety-linked calling after a move, a new pet or a territory change</td><td>Roughly $20–$40 plus refills</td><td>1–4 weeks</td><td>Hunger or pure excess energy — the evidence here is weaker, and it is not a substitute for the routine</td></tr>
        </table>
        <p>The order matters: the routine costs nothing and covers the most cases, so start there. Add the timed feeder if breakfast is the trigger. The diffuser is for the anxiety subset — after a move or a new pet — and works alongside the routine, not instead of it.</p>

        <h2>When night meowing means illness</h2>
        <p>A sudden change — a cat that never called at night now yowling loudly — deserves a vet visit before any behaviour plan. In cats over about seven, increased night-time vocalising is a recognised sign of several treatable conditions. These are the ones a vet will typically work through:</p>
        <ul>
          <li><strong>An overactive thyroid (hyperthyroidism).</strong> One of the most common hormone problems in older cats. Look for a cat that eats well or even more than usual but still loses weight, seems restless or irritable, and calls at night. It is manageable, usually with medication or a special diet.</li>
          <li><strong>High blood pressure.</strong> Often secondary to thyroid or kidney disease. It can damage the eyes, and a sudden loss of vision may show up first as a cat that cries in the dark or seems disoriented at night.</li>
          <li><strong>Chronic kidney disease.</strong> Drinking more, urinating more, losing weight, dull coat, bad breath. Cats with kidney disease often feel worse at night and become more vocal.</li>
          <li><strong>Joint pain and arthritis.</strong> Very common in older cats and easy to miss, because cats hide it. Signs include hesitating before jumping, sleeping in different places, and yowling when getting up.</li>
          <li><strong>Cognitive dysfunction.</strong> The cat equivalent of age-related dementia: night-time wandering, calling at walls, forgetting the litter tray, and a flipped sleep-wake cycle.</li>
          <li><strong>Dental or stomach pain.</strong> A cat with a painful mouth may eat reluctantly, chew on one side, drool, or call after eating.</li>
        </ul>
        <p>At the appointment, ask specifically about these five checks — it is worth naming them rather than describing the meowing alone:</p>
        <table>
          <tr><th style="text-align:left">Check</th><th style="text-align:left">What it rules in or out</th></tr>
          <tr><td>Full physical exam with weight compared to last visit</td><td>Weight loss, dental pain, joint stiffness, an enlarged thyroid</td></tr>
          <tr><td>Blood panel including T4 and kidney values</td><td>Hyperthyroidism, kidney disease, diabetes</td></tr>
          <tr><td>Blood pressure measurement</td><td>Hypertension — easy to miss, treatable, protects the eyes</td></tr>
          <tr><td>Urine test</td><td>Kidney function, diabetes, urinary infection</td></tr>
          <tr><td>X-ray or ultrasound if indicated</td><td>Arthritis, abdominal pain, masses</td></tr>
        </table>

        <h2>If it is not only at night: meowing excessively or constantly</h2>
        <p>Some cats do not have a night problem at all — they talk all day, and night is simply the part you cannot sleep through. Owners describe this as meowing excessively or constantly, and the distinction matters: "constant" meowing has a different list of causes, and the first question is whether the volume is <em>new</em> or lifelong. The solution below works for both, but the route there depends on that answer.</p>
        <table>
          <tr><th style="text-align:left">Pattern</th><th style="text-align:left">What it usually points to</th><th style="text-align:left">First step</th></tr>
          <tr><td>Has always talked a lot, and the cat is a Siamese, Oriental, Burmese, Tonkinese or Maine Coon</td><td>A breed trait — these lines were bred to be vocal</td><td>Nothing medical. Contain it with routine, not training</td></tr>
          <tr><td>Chatty all day, follows you room to room, quiet when alone</td><td>Attention-seeking, usually reinforced by any response at all</td><td>Answer once, then stop answering; add scheduled play</td></tr>
          <tr><td>Loud and continuous, started weeks or months ago, cat over seven</td><td>Medical — thyroid, blood pressure, pain, failing sight or hearing, cognitive change</td><td>Vet visit and bloodwork before anything else</td></tr>
          <tr><td>Calls at walls, corners or an empty room, especially after dark</td><td>Vision loss, cognitive dysfunction, or partial deafness</td><td>Vet check; keep the furniture where it is and leave a low night light</td></tr>
          <tr><td>Builds before meals and settles once fed</td><td>Hunger rhythm, usually a long overnight gap</td><td>Timed feeder; split the daily ration into more, smaller meals</td></tr>
          <tr><td>Only when you are on the phone or at the laptop</td><td>Attention, with a very consistent training history behind it</td><td>Give attention before you start, not during</td></tr>
        </table>
        <div class="callout warn"><b>The three nights that break most plans.</b> If the meowing is a learned request and you stop responding, it usually gets louder for a few nights before it fades — an extinction burst. That spike is the habit dying, not the plan failing. Most owners give in on night two, which teaches the cat that persistence works.</div>
        <p>One distinction is worth making early, because it decides whether you need a trainer or a vet. A cat that has <em>always</em> been vocal is not a behaviour case: Siamese, Oriental Shorthair, Burmese, Tonkinese and Maine Coon were selected for exactly this. If the cat has been like it since kittenhood and is otherwise well, the goal is a schedule that contains the noise, not a cat that stops talking.</p>
        <p>What changes the picture is a <strong>new</strong> pattern in an adult or senior cat. Deafness and failing eyesight both make a cat louder, because it can no longer hear or see its own reassurance — the calling is often aimed at nothing in particular. A cat that has started calling at the wall at 2 a.m. is not being dramatic; it is working with less information than it used to have. That is a vet conversation, not a training one.</p>

        <h2>What to expect in the first two weeks</h2>
        <p>Changing the routine usually makes things worse before they get better. This is normal and it is the point where most owners give up.</p>
        <ul>
          <li><strong>Nights 1–3:</strong> louder, longer calling. The behaviour that used to work has stopped working, so the cat tries harder. This is often called an extinction burst.</li>
          <li><strong>Nights 4–7:</strong> the calling gets shorter and less frequent, then starts to shift towards dawn.</li>
          <li><strong>Week 2:</strong> the new pattern settles, provided everyone in the house holds the same line. One person feeding at 3 a.m. resets the whole thing.</li>
          <li><strong>No improvement after two weeks:</strong> stop and go back to the medical section. A behaviour plan cannot fix a thyroid.</li>
        </ul>

        <h2>What not to do</h2>
        <ul>
          <li><strong>Do not punish.</strong> Yelling or spraying frightens the cat and still counts as attention, so it reinforces the noise.</li>
          <li><strong>Do not give in "just once".</strong> Intermittent rewards are the strongest kind for building a habit — one exception can undo a week.</li>
          <li><strong>Do not lock the cat in a room or a carrier at night.</strong> It increases distress and often produces louder calling plus scratching at the door.</li>
          <li><strong>Do not assume all meowing is misbehaviour.</strong> A new, distressed-sounding call in an older cat is information about its health, not a nuisance to be trained away.</li>
        </ul>
        <p>Night calling is also one of the first things owners notice when a cat is under strain \u2014 new schedules, a new pet, a move, or a neighbour's cat at the window. If the vocalising arrived alongside hiding, appetite changes or accidents, read <a href="/cat/signs-of-stress-in-cats/">signs of stress in cats</a> before assuming it is purely a routine problem.</p>
        <p>The same unmet need rarely shows up as noise alone. A bored or anxious cat that calls at night is often also the cat <a href="/cat/cat-spraying-how-to-stop/">spraying indoors</a> or <a href="/cat/cat-scratching-furniture/">shredding the sofa</a> — three symptoms, one cause, and the routine in this article is the first thing to change for all three. Fix the outlet and the noise usually goes with it; fix only the noise and it comes back as a different behaviour.</p>
        """,
        "faq": [
            ("Why does my cat meow at the bedroom door every night?", "Usually a trained habit — the meowing has produced attention, food, or an open door. Check that needs are met, then stop responding, and keep a hard play session and a late meal before your bedtime."),
            ("Should I just ignore a cat meowing at night?", "If the behaviour is a learned request and the cat is safe, yes — responding rewards it. But a sudden change in a cat that never called before, especially over age seven, needs a vet check first."),
            ("Why does my cat meow excessively?", "Two different things wear that label. A cat that has always been vocal — Siamese, Oriental, Burmese, Tonkinese and Maine Coon lines especially — is showing a breed trait. A cat that became loud recently, especially over age seven, is more often reporting pain, an overactive thyroid, high blood pressure, failing sight or hearing, or cognitive change. Lifelong and stable is managed with routine; new and recent goes to the vet."),
            ("Why does my cat meow constantly, and what is the solution?", "Constant meowing is usually either a learned request that keeps getting rewarded or an unmet need — hunger, boredom, or an empty evening. The solution is the same routine used for night calling: two play sessions with the main meal after them, a timed feeder, and no response to the call itself. If the constant calling is new in a cat over seven, rule out thyroid, blood pressure and kidney disease with a vet first."),
            ("Do some cat breeds meow more than others?", "Yes. Siamese and the related Oriental breeds, plus Burmese, Tonkinese and Maine Coon, are the ones owners most often describe as talkative — the trait was selected for. In a cat that has always been like that, it is not a sign of a problem."),
            ("Why is my old cat yowling loudly at night?", "In senior cats, night yowling often signals an overactive thyroid, high blood pressure, kidney disease, joint pain, or cognitive decline. Most causes are treatable — see the vet, and do not dismiss it as old age."),
            ("Why does my cat meow at night but sleep all day?", "Because cats are crepuscular, not nocturnal — their natural peaks are dawn and dusk. A cat left alone all day sleeps through it and then has a full tank of energy at night. The fix is daytime enrichment plus an evening play-and-feed routine."),
            ("Will neutering stop my cat yowling at night?", "If the calling is hormonal, yes — neutering usually stops mating-related yowling within a few weeks. It will not fix night calling caused by hunger, boredom, or illness, so rule those out separately."),
            ("Should I let my cat sleep in my bedroom?", "That is a preference, not a rule. If the cat settles quietly, there is no harm. If it wakes you repeatedly, a closed door with a full evening routine is kinder than an inconsistent door that opens sometimes."),
            ("Will an automatic feeder really help?", "For food-driven early-morning calling, it is the single most effective change, because it removes you from the equation. Set it a few minutes earlier than the current waking time, then shift it later by ten minutes every few days."),
            ("Is it cruel to ignore a cat crying at night?", "Not if its needs are met and it is healthy. Ignoring a learned request is different from ignoring distress — which is why a sudden change in an older cat should go to the vet rather than be ignored."),
            ("How do I stop my cat meowing at night?", "Move the two peaks rather than suppress the noise. A hard 10–15 minute play session in the early evening, a second short one before bed, the main meal straight after play, then no response at all once the lights are out. Expect three louder nights first — that spike is the habit dying. An automatic feeder set for just before your cat currently wakes you removes the last reason to call."),
            ("My cat started meowing at night after we moved. Is that normal?", "Yes. A move, a new baby, a new pet or a change in working hours all push night calling up, because the cat's routine and territory changed at the same time. Keep meal and play times fixed for two weeks before adding anything else, and give the cat one room that smells of the old house. If it is still going after a month — or comes with spraying or appetite loss — treat it as stress rather than habit."),
        ],
        "related": ["cat-spraying-how-to-stop", "cat-scratching-furniture", "signs-of-stress-in-cats"],
        "sources": [
            ("Cats Protection — Cats at Night",
             "https://www.cats.org.uk/help-and-advice/home-and-environment/cats-at-night"),
            ("ASPCA — Common Cat Behavior Issues",
             "https://www.aspca.org/pet-care/cat-care/common-cat-behavior-issues"),
            ("Merck Veterinary Manual — Behavior of Cats",
             "https://www.merckvetmanual.com/cat-owners/behavior-of-cats"),
            ("Cornell Feline Health Center — Cat Health Topics",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center"),
            ("International Cat Care — Cat Advice",
             "https://icatcare.org/cat-advice"),
        ],
        "experts": [
            "The feline health team at Cornell University's College of Veterinary Medicine",
            "The veterinary advisors at International Cat Care",
        ],
        "checked": "2026-11-25",
        "disclaimer": HEALTH_DISCLAIMER,
    },
    {
        "slug": "cat-not-using-litter-box",
        "pillar": "cat",
        "title": "Cat Not Using the Litter Box? Reasons First, Fixes Second",
        "url": "/cat/cat-not-using-litter-box/",
        "description": "A cat peeing outside the box is a symptom before it is a behaviour problem. The medical causes to rule out first, the box setup most homes get wrong, and the fix.",
        "lede": "A cat that stops using the litter box is not being spiteful. Something about the box, the spot, or their body has stopped working for them — and the order you check those things decides how fast this gets fixed.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>Rule out the vet before you change anything</h2>
        <p>The most common reason a previously reliable cat starts missing the box is physical, not behavioural. Feline lower urinary tract disease (FLUTD — the umbrella term for bladder and urethra problems in cats) makes urination painful, and cats connect that pain to the place where it happened — the box. A cat with a burning bladder does not think "the litter hurt me"; they think <em>that spot</em> hurts, so they go somewhere else and often still squat in a box-like context: laundry, a bath mat, a bed.</p>
        <ul>
          <li><strong>Go same-day if:</strong> there is blood in the urine, frequent trips that produce only drops, crying in the tray, or — critical in male cats — straining with <em>nothing</em> coming out. A blocked urethra kills within a day or two; this is an emergency, not a behaviour issue.</li>
          <li><strong>Book a normal visit if:</strong> the change came with extra thirst, weight loss, accidents that are soft stool rather than urine, or the cat is over about ten years old — constipation, kidney disease, an overactive thyroid and arthritis all change toileting habits.</li>
          <li><strong>Arthritis is the quiet one.</strong> A senior cat with stiff hips will not leap into a high-sided tray they used easily at five. A tray with a cut-down entry often fixes an "attitude problem" that was actually a jump problem.</li>
        </ul>

        <h2>Soiling or marking? They are different problems</h2>
        <p>Before any setup work, work out which of the two you are dealing with, because the fixes barely overlap. Soiling is a full squat on a horizontal surface — a puddle on the floor, rug or bed. Marking (spraying) is a cat standing up, tail quivering, delivering a small streak at nose height on a wall or furniture. If you are seeing vertical streaks, that is territorial communication, not box rejection — the approach is different, and we cover it in the <a href="/cat/cat-spraying-how-to-stop/">spraying guide</a>. This page is about soiling.</p>

        <h2>The one-per-cat-plus-one rule — and why placement beats brand</h2>
        <p>The single most documented rule in the litter literature: one tray per cat, plus one extra, spaced around the house. In a two-cat home that means three, and putting all three side by side in one room does not count — to a cat that is one resource location another cat can guard. Corridors, corners and quiet landings beat next-to-the-washing-machine: cats avoid trays that can startle them with a spin cycle or trap them in a dead end.</p>
        <p>Placement also has a hard rule most homes break: trays away from food and water, away from cat flaps and full-length glass (a cat feels watched from outside), and somewhere reachable without walking past the other cat's favourite ambush point.</p>

        <h2>The box maths most homes get wrong</h2>
        <ul>
          <li><strong>Size:</strong> the tray should be about one and a half times the cat's body length. Many retail trays are simply too small for an adult cat to turn around and dig in.</li>
          <li><strong>Entry:</strong> low sides for kittens, seniors and arthritic cats; high-sided or top-entry trays suit the athletic and the enthusiastic digger only.</li>
          <li><strong>Hoods:</strong> many cats tolerate them, but a hood traps smell at nose height and blocks escape routes — in a multi-cat home an uncovered tray is the safer default.</li>
          <li><strong>Cleaning:</strong> scoop at least once, ideally twice a day; full wash every two to four weeks with clumping litter. Use hot water and plain detergent — some disinfectants (anything with chloroxylenol, e.g. Dettol-type products) are toxic to cats, and heavy perfume puts cats off.</li>
        </ul>

        <h2>Litter preference is real, not fussiness</h2>
        <p>Preference studies keep finding the same thing: most cats prefer fine-grained, clumping litter over coarse or pelleted material, and scented products lose to unscented. That is a tendency, not a law — the individual cat is the judge. The practical part: when you change litter, do it gradually (new litter sprinkled over the old, increasing over a week) or keep one tray on the old litter while the rest switch. An abrupt switch is a classic trigger for a cat that has used one product all its life.</p>

        <h2>The reset, step by step</h2>
        <ol>
          <li>Clean every soiled spot with an enzymatic cleaner. Ammonia-based products smell like urine to a cat and can invite a repeat.</li>
          <li>Add a tray where the accidents happen, even if that spot is inconvenient. Once the cat is using it reliably, move it a few inches a day toward where you want it.</li>
          <li>Offer options for a while: two litter types in side-by-side trays and let the cat's usage answer the preference question.</li>
          <li>Never punish. Rubbing a cat's nose in it or confining them to a dirty tray does not teach box use — it teaches fear of you and adds stress, and stress is a known trigger for feline idiopathic cystitis, which brings you back to step one.</li>
        </ol>
        <p>Most soiling cases that are behavioural resolve within one to two weeks of a correctly set up reset. If nothing changes after two honest weeks of this — with the vet visit done — ask your vet for a behaviour referral, because persistent cases usually have a specific trigger (another cat outside the window, a new baby, a house move) that needs targeted work.</p>
        """,
        "faq": [
            ("Why is my cat suddenly peeing on my bed or laundry?", "Soft, absorbent items that smell like you are a common target when urination hurts or the box feels unsafe. Treat it as a symptom: vet check first, then review the box setup — and wash with enzymatic cleaner, not ammonia."),
            ("How many litter boxes should I have for two cats?", "Three, in different locations. One per cat plus one spare is the rule, and the spare exists because in multi-cat homes one cat can block another's access to a single location."),
            ("Will a covered litter box fix the problem?", "Usually not, and it can make things worse. Hoods trap odour at the cat's nose height and limit escape routes. Uncovered is the safer default, especially in multi-cat households."),
            ("How long until the litter box problem is fixed?", "Medical cases improve when the illness is treated. Behavioural soiling usually responds within one to two weeks of a full reset; if it does not, get a behaviour referral rather than trying harder versions of the same thing."),
        ],
        "related": ["cat-litter-training", "cat-spraying-how-to-stop", "why-does-my-cat-meow-at-night"],
        "sources": [
            ("International Cat Care — Soiling indoors",
             "https://icatcare.org/articles/soiling-indoors"),
            ("Cornell Feline Health Center — Feline Behavior Problems: House Soiling",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/feline-behavior-problems-house-soiling"),
            ("ASPCA — Litter Box Problems",
             "https://www.aspca.org/pet-care/cat-care/common-cat-behavior-issues/litter-box-problems"),
        ],
        "experts": [
            "The veterinary advisors at International Cat Care",
            "The feline behavior team at Cornell University's College of Veterinary Medicine",
        ],
        "checked": "2026-11-04",
        "disclaimer": "Cat health guidance only. Straining with no urine, blood in the urine, crying in the tray or a sudden change with weight loss needs a veterinarian the same day — a blocked urethra is an emergency.",
    },
    {
        "slug": "how-to-introduce-cats",
        "pillar": "cat",
        "title": "How to Introduce Cats — the Scent-First Plan That Works",
        "url": "/cat/how-to-introduce-cats/",
        "description": "Introducing a second cat? The scent-first plan: a base camp room, food as the progress gate, sight before touch, and the body language that says go back a stage.",
        "lede": "Almost every cat fight between housemates traces back to the same mistake: face-to-face introductions on day one. Cats build relationships through smell first, and a staged plan that respects that takes weeks — and prevents years of friction.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>Why scent comes before sight</h2>
        <p>A cat's social world runs through its nose. Cats read identity, mood and history in scent profiles — their own group scent, and the smell of strangers. Two cats meeting through a glass barrier with no scent exchange are, to each other, an alarm: unfamiliar smell, direct eye contact, no escape. That is why the universal failure mode is the same: carry the new cat into the living room and "let them sort it out". What they sort out is a hierarchy of fear, and it can last for years.</p>
        <p>The plan below runs in stages. The timing rule that matters: <strong>move up a stage only when both cats are relaxed at the current one</strong> — eating normally, playing, not posted at the barrier. Days per stage is typical; some pairs take weeks. Going back a stage is not failure, it is the method.</p>

        <h2>Stage 1 — Base camp, and a normal resident cat</h2>
        <p>Set the newcomer up in one room with everything: litter tray (one per cat plus one, remember), food and water away from the tray, hiding places, a scratching surface, warmth. The new cat needs days to decompress; the resident cat keeps their normal routine and gets their usual access to the rest of the home. Do not visit the base camp with the resident cat in your arms — you are carrying one cat's smell into the other's territory, in the worst possible format.</p>
        <p>Expect the newcomer to hide, eat little and be vocal for the first day or two — <a href="/cat/why-does-my-cat-meow-at-night/">excessive meowing</a> during introductions is stress working itself out, not a request to answer. A cat that will not eat at all for more than about 24–48 hours needs a vet, not more time.</p>

        <h2>Stage 2 — Scent swap</h2>
        <p>Before any visual contact, trade smells daily: swap bedding between rooms, and use the sock trick — stroke a clean sock along the new cat's cheek (where the scent glands are) and leave it in the resident cat's area, then repeat in reverse. Feed each cat near their side of the door so the other's smell starts arriving in a good context: dinner. If either cat hisses flatly at the sock or refuses to eat near the door, stay here and keep swapping.</p>

        <h2>Stage 3 — Food is the progress gate</h2>
        <p>The honest readiness signal is appetite. Both cats eating calmly on opposite sides of the closed door — not gobbling in panic, not guarding the gap — means the smell of the other cat has started to mean "food happens" rather than "threat happens". That usually takes several days of stage 2. This is the gate to the next stage, and it cannot be rushed by wanting it to be over.</p>

        <h2>Stage 4 — Sight through a barrier</h2>
        <p>Open visual contact briefly, through a gap, a screen door, a stair gate or a door held ajar with a wedge — a barrier both cats can see through but not push past. Short sessions, a few minutes, ending while both are still calm, several times a day. Keep feeding on opposite sides of the barrier during this stage; the goal is that seeing the other cat predicts something good. Calm sniffing and looking away are wins. Fixated staring is not — end the session and close the door.</p>

        <h2>Stage 5 — Supervised shared time</h2>
        <p>Remove the barrier for short, supervised periods with a clear exit route for each cat. Parallel activities work best: playing with each cat separately on either side of the room, feeding bowls well apart, two litter trays in different locations. Keep the base camp room available to the newcomer for weeks — a retreat they control is what lets a nervous cat choose to come out.</p>
        <div class="callout warn">Never pick up either cat during a face-off, and never force them closer "to say hello". A restrained cat is a cornered cat. If a meeting goes badly, separate calmly, give everyone an hour, and drop back one stage. Escalating a bad meeting is how one bad day becomes a permanent feud.</div>

        <h2>Reading the body language</h2>
        <ul>
          <li><strong>Normal early days:</strong> hissing, growling, avoidance, one cat posted at a distance watching. Uncomfortable but functional — this is negotiation.</li>
          <li><strong>Handle it now:</strong> silent frozen staring, blocking doorways, chasing that ends in screaming or fur flying, one cat refusing to eat or stopping using a tray because the other controls it.</li>
          <li><strong>Go back a stage</strong> for anything in the second list, and add resources first: more trays, more feeding stations, more vertical space. Resource guarding, not personality, causes most multi-cat conflict — the setup is in our <a href="/cat/cat-not-using-litter-box/">litter box guide</a>, and the marking that sometimes follows a feud is covered in the <a href="/cat/cat-spraying-how-to-stop/">spraying guide</a>.</li>
        </ul>

        <h2>When to get help</h2>
        <p>If after a month of staged introductions there are still serious fights, or one cat has stopped eating, hiding permanently or soiling, stop self-managing and ask your vet for a referral to a qualified behaviourist. Persistent redirected aggression — a cat attacking a housemate after seeing a strange cat through a window — is a real clinical problem, not a training failure, and it responds much better to early professional help than to months of trial and error.</p>
        """,
        "faq": [
            ("How long should introducing two cats take?", "Most pairs need two to four weeks to reach relaxed shared time; some need a couple of months. The clock that matters is the behaviour at each stage — eating calmly and no blocking or staring — not the calendar."),
            ("Is hissing normal when cats first meet?", "Yes, through the barrier stages it is normal negotiation. Fixated silent staring, blocking doorways, or fights with screaming and fur are not — separate, then drop back one stage."),
            ("Should I just let them fight it out?", "No. Cats do not settle hierarchy by fighting it out the way some animals do; unrehearsed conflict tends to create lasting avoidance and marking. Staged scent-first introductions prevent the fight instead of surviving it."),
        ],
        "related": ["cat-not-using-litter-box", "cat-spraying-how-to-stop", "cat-scratching-furniture"],
        "sources": [
            ("International Cat Care — Introducing cats",
             "https://icatcare.org/articles/introducing-cats"),
            ("International Cat Care — Multi-cat households",
             "https://icatcare.org/articles/multi-cat-households"),
        ],
        "experts": [
            "The veterinary advisors at International Cat Care",
        ],
        "checked": "2026-11-04",
        "disclaimer": "Cat behaviour guidance only. A cat that stops eating for more than a day or two, or fights with injuries, needs a veterinarian — and persistent multi-cat conflict deserves a qualified behaviourist referral.",
    },

    {
        "slug": "cats-fighting-in-same-house",
        "pillar": "cat",
        "title": "Why Are My Cats Fighting in the Same House?",
        "url": "/cat/cats-fighting-in-same-house/",
        "description": "Housemate fights usually trace to redirected aggression, non-recognition after a vet visit, or resource tension. Tell fights from play, then reintroduce.",
        "lede": "Two cats who lived together peacefully rarely \"hate\" each other overnight. Most household fights trace back to three specific causes — and one of them, non-recognition aggression, almost never gets mentioned in the usual advice.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>Fighting or playing? The table that settles it</h2>
        <p>Before anything else, be honest about what you are seeing. Play between cats is loud in movement and quiet in sound; fighting is the opposite. Watch for these five markers:</p>
        <table>
          <thead><tr><th></th><th>Play</th><th>Fight</th></tr></thead>
          <tbody>
            <tr><td>Sound</td><td>Mostly silent, some chirping</td><td>Yowling, hissing, growling, screaming</td></tr>
            <tr><td>Claws</td><td>Sheathed — no fur flies</td><td>Out — you find tufts of fur, scratches</td></tr>
            <tr><td>Turn-taking</td><td>Both cats chase and get chased</td><td>One always chases, one always flees</td></tr>
            <tr><td>Ears and tail</td><td>Forward or neutral, loose tail</td><td>Flattened ears, puffed tail, crouched bodies</td></tr>
            <tr><td>Afterwards</td><td>Eat, sleep, groom together</td><td>Avoid each other for hours or days; one hides</td></tr>
          </tbody>
        </table>
        <p>Fur tufts, scratch wounds, or a cat who now guards a room and refuses to eat near the other are not play injuries. If the fleeing cat is not eating, hiding all day, or eliminating outside the box since the fight started, treat it as conflict with real consequences — see <a href="/cat/cat-not-using-litter-box/">why cats stop using the litter box</a>.</p>

        <h2>The three causes almost every household fight traces to</h2>
        <p><strong>1. Redirected aggression — the most common cause vets see.</strong> A cat sees or smells an intruder (a strange cat through the window, a neighbour's dog) and, unable to reach it, attacks the nearest target: the housemate. It looks like the cats turned on each other for no reason, because the actual trigger was invisible to you. This is why a fight that started near a window or right after you saw a stray outside is never a coincidence.</p>
        <p><strong>2. Non-recognition aggression — the one articles miss.</strong> A cat comes home from the vet, boarding, or grooming smelling different — clinic scents, disinfectant, stress hormones. The housemate does not recognise the smell and treats the returning cat as a stranger, and the fight can be serious. Every cat owner should know this exists, because the response is not training: separate the returning cat for a few hours, exchange bedding between the two cats, and re-introduce scent before full contact. One vet visit can start a feud that lasts months if this is handled with a shrug.</p>
        <p><strong>3. Resource tension.</strong> Cats in multi-cat homes compete over food stations, water, litter boxes, resting spots, and above all <em>height</em>. If there is one litter box in the basement and one food bowl in a corridor with two exits, one cat is being ambushed at its most vulnerable moments. The n+1 rule — one resource per cat, plus one extra, spread across rooms — is not a luxury, it is conflict prevention. The same tension shows up as <a href="/cat/cat-spraying-how-to-stop/">spraying on vertical surfaces</a>.</p>

        <h2>What to do in the first five minutes (and what never to do)</h2>
        <ul>
          <li><strong>Never reach in with your hands.</strong> An aroused cat redirects onto whatever it touches — most fight injuries in humans happen during separation. Use a barrier: slide cardboard between them, drop a blanket over one, or clap and block rather than grab.</li>
          <li><strong>Separate fully for at least a few hours.</strong> One cat in a quiet room with food, water and a litter box. Adrenaline takes hours to clear, and re-contact too early restarts the fight.</li>
          <li><strong>Do not punish.</strong> Spraying water or yelling stops the fight in front of you and teaches both cats that the other cat predicts bad things — the conflict gets buried, not resolved.</li>
        </ul>

        <h2>The scent-first reintroduction</h2>
        <p>Once both cats are calm, do not just open the door and hope. Run the same staged plan used for a new arrival: keep them in separate zones, swap bedding so each smells the other before seeing it, feed on opposite sides of a closed door and move the bowls closer over days, then allow sight contact through a gap or gate before any free-roaming contact. Appetite is your progress gate — a cat who eats well in view of the other is coping; a cat who skips the meal needs the previous stage repeated. The full sequence is in <a href="/cat/how-to-introduce-cats/">how to introduce cats</a>.</p>

        <h2>When to get help, and when it is not a behaviour problem</h2>
        <p>Escalate to a vet rather than a trainer first: <strong>sudden aggression in an older cat is often pain</strong> — arthritis, dental disease — or hyperthyroidism, and an irritable cat is sometimes an hurting cat. Fights that break skin need wound care; abscesses are the classic aftermath of cat fights and show up days later as a hot, painful swelling.</p>
        <p>If medical causes are excluded and reintroduction stalls, a qualified feline behaviourist is the right next step. Persistent conflict with injuries is a welfare problem for both cats, not something to outlast. Tension in a multi-cat home rarely stops at fighting — if one or both cats are also <a href="/cat/why-does-my-cat-meow-at-night/">meowing constantly at night</a>, the same resource-and-routine fixes usually quiet both problems.</p>
        """,
        "faq": [
            {
                "q": "How long does it take two cats to get along again after a fight?",
                "a": "With a proper scent-first separation and reintroduction, most mild fallout settles within one to three weeks. Feuds that started before anyone intervened — especially after a non-recognition incident — can take months, and some pairs end up best kept in permanent separate territories.",
            },
            {
                "q": "Should I let my cats fight it out?",
                "a": "No. Real fights damage trust between the cats and create abscesses and litter box fallout. Separate with a barrier, give them a few hours apart, and work out the trigger — never the cats.",
            },
            {
                "q": "My cats started fighting right after one came back from the vet. Why?",
                "a": "That is non-recognition aggression: the returning cat smells of the clinic and the housemate no longer recognises it. Separate them, swap bedding to re-mix scents, and reintroduce gradually instead of letting them settle it.",
            },
        ],
        "related": ["how-to-introduce-cats", "cat-spraying-how-to-stop", "cat-not-using-litter-box"],
        "sources": [
            ("International Cat Care — Multi-cat households",
             "https://icatcare.org/articles/multi-cat-households"),
            ("Cornell Feline Health Center — Feline behavior problems: Aggression",
             "https://www.vet.cornell.edu/departments-centers-and-institutes/cornell-feline-health-center/health-information/feline-health-topics/feline-behavior-problems-aggression"),
            ("International Cat Care — Introducing cats",
             "https://icatcare.org/articles/introducing-cats"),
        ],
        "experts": [
            "The veterinary advisors at International Cat Care",
            "The Cornell Feline Health Center",
        ],
        "checked": "2026-11-04",
        "disclaimer": "Cat behaviour guidance only. Fights that break skin need veterinary attention — abscesses appear days later. Sudden aggression in a senior cat warrants a pain and thyroid check before any behaviour plan.",
    },

    {
        "slug": "signs-of-stress-in-cats",
        "pillar": "cat",
        "title": "Signs of Stress in Cats Most Owners Miss",
        "url": "/cat/signs-of-stress-in-cats/",
        "description": "Cats mask stress, so the first sign is physical: stress cystitis, overgrooming bald patches, hiding past their own baseline. Spot the quiet signals early.",
        "lede": "A stressed cat almost never looks stressed. Cats mask discomfort first and show it in the body second — which is why the earliest reliable signals are physical: a bladder that flares, bald patches, and hiding hours that quietly exceed your cat's own normal.",
        "eyebrow": "CAT CARE",
        "body": """
        <h2>Cats mask illness — that is the whole problem</h2>
        <p>Cats are both predator and prey species, and the prey half runs the instinct to look fine. In multi-cat homes this is even stronger: a visibly unwell cat is a vulnerable cat. So owners expecting a stressed cat to look anxious usually see nothing — the cat sits there, looks normal, and then a symptom appears out of nowhere.</p>
        <p>That symptom is not random. Chronic stress in cats expresses through a few predictable channels, and knowing them turns vague worry into something you can actually watch.</p>

        <h2>The three physical signs stress leaves on the body</h2>
        <p><strong>1. Stress-induced cystitis (FIC) — the classic hidden one.</strong> Feline idiopathic cystitis is inflammation of the bladder with no bacteria or stones behind it, and stress is its main driver — especially in young, overweight, indoor cats after a household change. The signs: frequent small pees, straining, blood-tinged urine, and peeing on cool smooth surfaces like the bath. Urinalysis comes back unremarkable, which is exactly the point — the bladder is flaring, not infected. A cat suddenly having accidents should always be checked first: see <a href="/cat/cat-not-using-litter-box/">why a cat stops using the litter box</a>. And one red line: <strong>a male cat straining with nothing coming out is a blocked urethra — an emergency, not a stress symptom.</strong></p>
        <p><strong>2. Overgrooming — bald patches on reachable skin.</strong> Stress grooming concentrates on the belly, inner thighs and forelegs, leaving symmetrical thinning or bald skin that often looks normal — not raw. Before blaming stress, the vet must rule out fleas and allergies, which look identical. Skin that stays bald after a parasite trial points back to behaviour.</p>
        <p><strong>3. Appetite shift — the signal with a deadline.</strong> A cat who eats less, or stops eating entirely, is communicating in the most measurable way it has. This is not a sign to wait out: cats who go without food risk hepatic lipidosis, a liver disease that can follow just a few days of not eating. Any cat skipping more than a day or two of meals needs a vet, full stop.</p>

        <h2>Behavioural signs: compare against your cat's baseline, not the internet's</h2>
        <p>Every list of \"stressed cat signs\" is useless without a baseline, because normal varies enormously between cats. Some cats hide ten hours a day their whole lives; others never hide. The signal is not the behaviour — it is the <em>change</em>:</p>
        <table>
          <thead><tr><th>Signal</th><th>What \"normal\" can look like</th><th>What actually counts as stress</th></tr></thead>
          <tbody>
            <tr><td>Hiding</td><td>A reserved cat hides daily</td><td>Your social cat starts hiding, or your reserved cat hides somewhere new and deeper</td></tr>
            <tr><td>Contact</td><td>Some cats are lap cats, some are not</td><td>Clinginess that is out of character, or avoidance of a person they previously sought out</td></tr>
            <tr><td>Litter box</td><td>Steady routine</td><td>New accidents, fewer visits, or perching on the box edge</td></tr>
            <tr><td>Vocalising</td><td>Chatty cats chat</td><td>A quiet cat starts calling — or night calling starts, as covered in <a href="/cat/why-does-my-cat-meow-at-night/">why cats meow at night</a></td></tr>
            <tr><td>Grooming</td><td>Long sessions are normal</td><td>Fur getting thinner in reachable zones, or grooming visibly neglected (greasy, matted coat)</td></tr>
          </tbody>
        </table>
        <p>If you cannot answer \"what does my cat's normal look like?\", spend a week noting it. That one week of notes is worth more than any checklist.</p>

        <h2>What actually reduces cat stress</h2>
        <ul>
          <li><strong>Predictability.</strong> Feeding and play at consistent times matters more than any product. Cats tolerate less chaos than their reputation suggests.</li>
          <li><strong>Vertical escape routes.</strong> Shelves, cat trees, window perches — height is how cats defuse tension. In multi-cat homes, a stressed cat without height is a cornered cat, and cornered cats either hide or start <a href="/cat/cats-fighting-in-same-house/">fighting with the housemate</a>.</li>
          <li><strong>n+1 resources, spread across rooms.</strong> One litter box per cat plus one, multiple water and food stations, several resting spots. Clustering them all in one room recreates the exact competition you are trying to prevent.</li>
          <li><strong>Pheromone diffusers.</strong> Evidence is modest but the risk is low; treat them as a supporting tool, never the whole plan.</li>
          <li><strong>Never punishment.</strong> Punishing stress behaviour raises stress — the definition of adding fuel. For spraying specifically, the alternatives are in <a href="/cat/cat-spraying-how-to-stop/">how to stop a cat spraying indoors</a>.</li>
        </ul>

        <h2>When stress needs a vet first, not a routine tweak</h2>
        <p>Any urinary change, appetite loss, overgrooming, or a cat who has gone quiet and hidden beyond their normal — veterinary exam first, environment second. In senior cats especially, what looks like stress is frequently pain (arthritis is wildly underdiagnosed in cats) or hyperthyroidism. Both are treatable; neither is fixed by a pheromone diffuser.</p>
        """,
        "faq": [
            {
                "q": "What are the first signs of stress in a cat?",
                "a": "Usually physical, not obvious: changes in urination (frequency, accidents, straining), overgrooming thinning the fur on the belly and thighs, and appetite shifts. Behaviourally, the reliable signal is a change from your cat's own baseline — new hiding, new clinginess, or vocalising that is out of character.",
            },
            {
                "q": "How do I know if my cat is stressed or sick?",
                "a": "You often cannot tell them apart, and you should not try. Stress cystitis looks like a urinary infection, pain looks like grumpiness. Veterinary exam first; the environment plan matters more once medical causes are ruled out.",
            },
            {
                "q": "How long does it take a cat to destress after a move?",
                "a": "Most cats settle into a new home within one to two weeks, with slower or senior cats taking a month or more. Keep the routine identical (same food, feeding times, litter brand), give one secure base room first, and judge progress by appetite and normal litter box use — not by how often the cat is visible.",
            },
        ],
        "related": ["cats-fighting-in-same-house", "cat-not-using-litter-box", "why-does-my-cat-meow-at-night"],
        "sources": [
            ("International Cat Care — Stress in cats",
             "https://icatcare.org/articles/stress-in-cats"),
            ("The Ohio State University Indoor Pet Initiative — Cats",
             "https://indoorpet.osu.edu/cats"),
            ("International Cat Care — Multi-cat households",
             "https://icatcare.org/articles/multi-cat-households"),
        ],
        "experts": [
            "The veterinary advisors at International Cat Care",
            "The Ohio State University Indoor Pet Initiative",
        ],
        "checked": "2026-11-04",
        "disclaimer": "Cat health and behaviour guidance only. Urinary changes, appetite loss beyond a day or two, or a blocked male cat are veterinary matters first — a straining cat producing no urine is an emergency.",
    },

]

# ---------------------------------------------------------------------------
# Home
# ---------------------------------------------------------------------------
HOME = {
    "title": "WagWise Pet — Dog & Cat Care Guides, Sourced & Practical",
    "url": "/",
    "description": "Plain answers on dog and cat care: training, health symptoms, nutrition, grooming and honest product picks — each claim checked against veterinary sources.",
    "eyebrow": "DOG & CAT CARE",
    "pillars": ["dog-training", "dog-health", "dog-nutrition", "dog-care", "cat", "best"],
    "featured": [
        "can-dogs-eat-grapes",
        "can-dogs-eat-peanut-butter",
        "can-dogs-eat-milk",
        "why-does-my-cat-meow-at-night",
        "foods-toxic-to-dogs",
    ],
}

# ---------------------------------------------------------------------------
# Static pages
# ---------------------------------------------------------------------------
ABOUT = {
    "url": "/about/",
    "title": "About WagWise Pet",
    "description": "Why WagWise Pet exists: clear, calm pet care information for everyday dog and cat owners, with cited sources, no fear-mongering, and no false promises.",
    "body": """
    <h1>About WagWise Pet</h1>
    <p>WagWise Pet is an independent pet care resource for everyday dog and cat owners. We write practical guides — training, symptoms, feeding, grooming, and product picks — in plain language, without the fear-mongering you find elsewhere.</p>
    <h2>Our approach</h2>
    <p>Every article is built around a real question a pet owner actually types into search. We lead with the answer, back it with reputable sources, and flag what is urgent versus what can wait. Where a topic touches health, we point you to a veterinarian rather than pretending to be one.</p>
    <h2>Who writes this</h2>
    <p>Content is researched and edited against established veterinary and training references. We are not a clinic; for diagnosis and treatment, your local vet is the authority.</p>
    <h2>How we research a guide</h2>
    <p>Every health or behaviour claim is checked against named public references — the ASPCA, the Merck Veterinary Manual, Cornell Feline Health Center, International Cat Care, the AKC, the AVMA and the American Veterinary Society of Animal Behavior — rather than against other blog posts. You can see the exact list at the bottom of each article, with links out, so you can check us rather than trust us.</p>
    <h2>Editorial standards</h2>
    <p>We have written out our full research, review, and correction process on the <a href="/about/editorial-standards/">Editorial &amp; Medical Review Standards</a> page — including our no-fabricated-credentials rule and the exact sources we cite.</p>
    <ul>
      <li><strong>We do not invent expertise.</strong> No article claims to be written or reviewed by a veterinarian unless it was. We are an editorial team that reads veterinary sources closely and cites them.</li>
      <li><strong>Every guide carries a check date.</strong> The date under the Sources block is the last time the facts were checked against those references — not the day the page was published or reformatted.</li>
      <li><strong>We separate urgent from optional.</strong> Where a symptom needs same-day veterinary care, the guide says so at the point where it matters, not in a vague warning at the end.</li>
      <li><strong>No fear-mongering, no guarantees.</strong> We do not promise outcomes, and we do not stretch a study's finding further than the source does.</li>
    </ul>
    <h2>Corrections</h2>
    <p>If something here is wrong, out of date, or contradicts the source we cited, tell us and we will fix it and say so. Email <a href="mailto:contact@wagwise.org">contact@wagwise.org</a> with the page address and the source that disagrees. Substantive corrections are reflected in the check date on that guide.</p>
    <h2>How we make money</h2>
    <p>Some product pages contain affiliate links. If you buy through them, we may earn a small commission at no extra cost to you. Our picks are based on usefulness, never on commission.</p>
    """,
}

CONTACT = {
    "url": "/contact/",
    "title": "Contact WagWise Pet",
    "description": "Reach the WagWise Pet team at contact@wagwise.org for corrections, feedback, or guide suggestions about dog and cat care. We reply within two business days.",
    "body": """
    <h1>Contact WagWise Pet</h1>
    <p>The fastest way to reach us is email: <a href="mailto:contact@wagwise.org">contact@wagwise.org</a>. We read everything and reply within two business days, usually sooner.</p>
    <h2>What to write to us about</h2>
    <ul>
      <li><strong>Corrections.</strong> If a guide contradicts the source it cites, or a rate has changed, tell us. Substantive corrections are reflected in the check date on that guide.</li>
      <li><strong>Guide requests.</strong> Tell us the question you could not find an answer to. Most of our topics started as reader questions.</li>
      <li><strong>Feedback.</strong> If a guide was unclear, too long, or missed the point, that is exactly what we want to hear.</li>
    </ul>
    <h2>What we cannot do</h2>
    <p>We are writers, not veterinarians. We cannot diagnose your pet, review X-rays, or advise on medication — for anything urgent or medical, please contact a licensed vet. Everything on this site is general information, not veterinary advice.</p>
    <h2>For product and partnership enquiries</h2>
    <p>Use the same address. We test what we recommend and say so when a link is an affiliate link; we do not publish paid placements disguised as guides.</p>
    """,
}

PRIVACY = {
    "url": "/privacy/",
    "title": "Privacy Policy — WagWise Pet",
    "description": "What WagWise Pet collects and what it does not: cookies and consent, Google advertising and opting out, analytics, affiliate links, your data rights, vet disclaimer.",
    "body": """
    <h1>Privacy Policy</h1>
    <p>Last updated: November 2026. This page covers what this website processes, why, and what control you have. It is written to be read rather than survived.</p>
    <div class="doc">

    <h2>The short version</h2>
    <p>WagWise Pet has no accounts, no newsletter and no comment box, so there is very little to collect. The calculators on this site — chocolate toxicity, feeding amounts, age conversion and the poison-dose tool — run entirely inside your browser. The weight, dose and food figures you type are never sent to us, never logged and never stored. Closing the tab erases them.</p>
    <p>What is left is advertising and analytics cookies, and those are set only if you agree to them. Nothing optional runs before you choose.</p>

    <h2>Cookies and consent</h2>
    <p>On your first visit you are asked to choose. <strong>Reject optional</strong> is one click and sits next to <strong>Accept all</strong> rather than buried in a settings menu. Refusing works exactly like accepting: every guide, calculator and image still loads. Before you choose, advertising and analytics storage default to denied, so no such cookie is set at all.</p>
    <table>
      <thead><tr><th>Cookie / storage</th><th>Category</th><th>Purpose</th><th>Lifetime</th></tr></thead>
      <tbody>
        <tr><td>wagwise_consent_v1</td><td>Essential</td><td>Remembers your consent choice so the banner is not shown on every page</td><td>12 months</td></tr>
        <tr><td>Google advertising cookies</td><td>Optional</td><td>Serve and measure advertising, including personalised ads based on prior visits to this and other sites</td><td>Set only after consent</td></tr>
        <tr><td>Analytics cookies</td><td>Optional</td><td>Aggregate, non-identifying statistics on which guides are read and roughly which country readers are in</td><td>Set only after consent</td></tr>
      </tbody>
    </table>
    <p>To change or withdraw your choice at any time, use the <strong>Cookie settings</strong> link in the footer of any page. If you accept, that consent is passed to advertising partners in the standard Google Consent Mode format.</p>

    <h2>Advertising</h2>
    <p>Advertising on this site, when it runs, is served by Google. Google and its partners use cookies to serve ads based on your prior visits to this and other websites, and to measure how those ads perform. You can opt out of personalised advertising in <a href="https://adssettings.google.com/" rel="nofollow noopener" target="_blank">Google Ads Settings</a>, opt out of third-party vendor cookies at <a href="https://www.aboutads.info/choices/" rel="nofollow noopener" target="_blank">aboutads.info</a>, or read how Google uses data from sites like this one at <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow noopener" target="_blank">policies.google.com</a>. Opting out of personalised ads does not remove ads; it makes them less relevant.</p>
    <p>Two house rules matter more to us than an impression count: no pop-ups and no interstitials that cover the guide you came to read, and no ad unit placed in the middle of a poisoning first-aid answer. If you ever see one there, it is a mistake — write to us and it gets pulled.</p>

    <h2>Analytics</h2>
    <p>If analytics are enabled after consent, they are aggregate and privacy-respecting: how many people read a guide, and roughly which country they are in. They are not used to identify individuals, not sold, and not combined with advertising data by us.</p>

    <h2>Affiliate links</h2>
    <p>Some pages link to retailers. If you buy through one of those links we may receive a commission. It never changes the price you pay, and it does not decide what we recommend — commission rates are not a ranking input, and a product that pays us nothing can still be the pick.</p>

    <h2>Medical disclaimer</h2>
    <p>All content is general information, not veterinary advice. For diagnosis, treatment, or anything urgent, contact a licensed veterinarian. In an emergency, call your nearest animal clinic.</p>
    <p>A calculator cannot examine an animal. The dose tools compare a number you type against published thresholds; they cannot tell you whether a pet is already symptomatic, and a figure below the threshold is not a reason to wait if the pet is unwell.</p>

    <h2>Your rights</h2>
    <p>Depending on where you live, you may have the right to access, correct, delete, restrict or object to the processing of personal data, to receive it in a portable format, and to withdraw consent at any time. Under the CCPA/CPRA, California residents may also ask what personal information is held, request its deletion or correction, and opt out of its sale or sharing — we do not sell personal information.</p>
    <p>Because we do not collect personal data through the guides or the calculators, most such requests concern cookies set by advertising partners, and those are controlled through the opt-out links above. Anything else can go to <a href="mailto:contact@wagwise.org">contact@wagwise.org</a>. EU and UK residents may also complain to their local data protection authority.</p>

    <h2>Children</h2>
    <p>This site is written for adults caring for a pet and is not directed at children under 13. We do not knowingly collect information from children; if you believe a child has sent us personal information, write to us and we will delete it.</p>

    <h2>Changes</h2>
    <p>If this policy changes, the revised version appears on this page with a new date. If a change affects what is collected or who receives it, it is noted at the top of the page rather than quietly edited in.</p>

    <h2>Contact</h2>
    <p>Questions about this policy, or about how your data is handled, can be sent to <a href="mailto:contact@wagwise.org">contact@wagwise.org</a>. WagWise Pet is an independent editorial resource and is not affiliated with any veterinary practice, clinic chain or product manufacturer.</p>
    </div>
    """,
}

EDITORIAL = {
    "url": "/about/editorial-standards/",
    "title": "Editorial & Medical Review Standards — WagWise Pet",
    "description": "How WagWise Pet researches, reviews, and corrects every dog and cat care guide — including our no-fabricated-credentials rule and the veterinary sources we cite.",
    "body": """
    <h1>Editorial &amp; Medical Review Standards</h1>
    <p>WagWise Pet is an independent pet care resource written for everyday dog and cat owners. Because most of what we publish touches health or behaviour, we hold it to a clear standard. This page explains exactly how a guide is built, who stands behind it, and what we will not do.</p>

    <h2>Who writes and reviews WagWise</h2>
    <p>Guides are researched and written by the WagWise editorial team — a group of writers who specialise in reading and summarising veterinary and training literature in plain language. <strong>We do not invent individual authors or reviewers.</strong> No article on this site claims to be written or reviewed by a named veterinarian unless a real, verifiable veterinarian did so. Where a topic is medical, we point you to a licensed vet rather than pretending to be one. Our authority comes from the sources we cite, not from a borrowed white coat.</p>

    <h2>Expert citations, not borrowed authority</h2>
    <p>Because our topics are medical, we cite the <em>named</em> veterinary experts and specialist teams behind the guidance we summarise — for example the Veterinary Toxicology team at Pet Poison Helpline, or the veterinarians at the ASPCA Animal Poison Control Center. These appear in two places on every relevant article:</p>
    <ul>
      <li>The <strong>Sources</strong> block lists the public references, each linked so you can read them yourself.</li>
      <li>The <strong>Expert sources</strong> block names the veterinary experts and teams whose published work underpins the article.</li>
    </ul>
    <p>This is honest attribution: we are summarising experts' published guidance, and we say so by name. It is <strong>not</strong> the same as claiming those experts reviewed or approved this specific article — we never do that unless they actually did. The distinction matters: a fabricated "reviewed by Dr. X" line would be deceptive and would be penalised by search engines, whereas transparent citation of real experts strengthens trust without lying.</p>

    <h2>How we research a guide</h2>
    <p>Every health or behaviour claim is checked against named, public reference organisations rather than against other blogs. The core sources we draw on include:</p>
    <ul>
      <li>The American Kennel Club (AKC) — expert advice library</li>
      <li>The American Veterinary Medical Association (AVMA)</li>
      <li>The ASPCA — animal poison control and behaviour guidance</li>
      <li>The Merck Veterinary Manual</li>
      <li>Cornell Feline Health Center</li>
      <li>International Cat Care</li>
      <li>The American Veterinary Society of Animal Behavior (AVSAB)</li>
    </ul>
    <p>You can see the exact sources for any guide at the bottom of that article, with links out, so you can check us rather than trust us. The <a href="/resources/">full resource list</a> also records the three places those references disagree with each other, and which reading we take.</p>

    <h2>The check-date system</h2>
    <p>Every guide carries a "checked" date under its Sources block. That date is the last time the facts were compared against those references — not the day the page was first published or reformatted. When a source updates (a fee change, a revised guideline, new research), we revisit the guide and move the check date forward. Substantive corrections are reflected in that date too.</p>

    <h2>We separate urgent from optional</h2>
    <p>Where a symptom needs same-day veterinary care, the guide says so at the point where it matters — not in a vague warning at the end. We would rather tell you to call a vet than risk you waiting on a blog post.</p>

    <h2>No fear-mongering, no guarantees</h2>
    <p>We do not promise outcomes, and we do not stretch a study's finding further than the source does. Pet health content earns trust by being calm and accurate, not by being alarming.</p>

    <h2>Corrections policy</h2>
    <p>If something here is wrong, out of date, or contradicts the source we cited, tell us at <a href="mailto:contact@wagwise.org">contact@wagwise.org</a> with the page address and the source that disagrees. We fix it, move the check date, and note the change. We would rather be correct than defensive.</p>

    <h2>How we make money</h2>
    <p>Some product pages contain affiliate links. If you buy through them, we may earn a small commission at no extra cost to you. Our picks are based on usefulness, never on commission, and we label affiliate links as such.</p>

    <h2>WagWise is not a veterinary practice</h2>
    <p>This site is general information, not veterinary advice, diagnosis, or treatment. For anything urgent, medical, or about your specific pet, contact a licensed veterinarian or your nearest animal clinic. In an emergency, do not wait for a website.</p>
    """,
}

# ---------------------------------------------------------------------------
# Resources page (2026-11-04): curated outbound links — directories that list
# WagWise plus the poison-control references we cite most. Reciprocal links
# live here ONLY (never in nav/footer), per the 10-26 directory rule.
# ---------------------------------------------------------------------------
RESOURCES = {
    "url": "/resources/",
    "title": "Dog Care Resources We Trust — WagWise Pet",
    "description": "The poison hotlines, veterinary references and directories we actually use \u2014 plus the three places those sources disagree, and which reading we take and why.",
    "body": """
    <h1>Dog care resources we trust</h1>
    <p>This page collects the places we send readers when a question goes beyond our guides, plus the directories that list WagWise. Every link here is one we have used ourselves while researching this site.</p>

    <h2>Poison control &amp; urgent reference</h2>
    <ul>
      <li><strong><a href="https://www.aspca.org/pet-care/animal-poison-control" rel="nofollow">ASPCA Animal Poison Control Center</a></strong> — 24/7 poison emergency hotline (a consultation fee applies) plus a free searchable list of toxic and non-toxic plants, foods, and household products.</li>
      <li><strong><a href="https://www.petpoisonhelpline.com/" rel="nofollow">Pet Poison Helpline</a></strong> — 24/7 animal poison control for North America, with free, clearly written articles on specific toxins like xylitol, chocolate, and grapes.</li>
    </ul>

    <h2>Veterinary references behind our guides</h2>
    <ul>
      <li><strong><a href="https://www.merckvetmanual.com/" rel="nofollow">Merck Veterinary Manual</a></strong> — the veterinary profession's standard reference, free online. Where our dose and symptom guides come from.</li>
      <li><strong><a href="https://www.avma.org/" rel="nofollow">American Veterinary Medical Association (AVMA)</a></strong> — position statements and owner guides, including the size-adjusted ageing approximation our <a href="/tools/dog-age-calculator/">dog age calculator</a> uses.</li>
      <li><strong><a href="https://www.akc.org/expert-advice/" rel="nofollow">AKC Expert Advice</a></strong> — breed-specific care and training guidance from the American Kennel Club.</li>
    </ul>

    <h2>Where these sources disagree — and what we do about it</h2>
    <p>A resource list is only useful if it admits that the sources on it do not always agree. Three disagreements come up often enough that they are worth stating plainly, because each one changes what a reader should do.</p>

    <p><strong>Grapes and raisins: nobody knows the mechanism.</strong> The ASPCA, the Merck Veterinary Manual and the Pet Poison Helpline all describe the same clinical picture — acute kidney failure — and all three say the toxic principle has not been identified. Suspects have been proposed and ruled out over the years; none has held. The practical consequence is not academic: because no one can name the toxin, no one can name a safe dose, which is why every serious source treats <em>any</em> ingestion as an emergency regardless of the dog's size. Our <a href="/dog-nutrition/can-dogs-eat-grapes/">grapes guide</a> says the same thing for the same reason.</p>

    <p><strong>Chocolate: the thresholds differ at the margins.</strong> Published tables broadly agree on the shape of the dose-response curve — mild gut signs at the low end, hyperactivity and a racing heart in the middle, seizures and worse at the top — but they do not draw the lines in exactly the same place. Some put moderate signs from 20 mg of theobromine per kilo, others from 30. We use the 20 / 40 / 60 mg/kg bands and say so, because when the published lines differ the useful choice is the lower one: it moves a worried owner to call a vet slightly earlier, and being early is the only intervention that reliably matters. The <a href="/tools/chocolate-toxicity-calculator/">chocolate calculator</a> applies those same bands to your dog's weight.</p>

    <p><strong>Dog years: the 7&times; rule is gone, and its replacement is still moving.</strong> The old "one dog year equals seven human years" line has no research behind it. The AVMA-endorsed approach adjusts for body size, which is what our <a href="/tools/dog-age-calculator/">dog age calculator</a> uses. A 2020 study went further and proposed a logarithmic formula based on DNA methylation, which fits the data better across a dog's whole life but is not yet something a vet would quote in a consult. We use the size-adjusted method and label it an estimate, because it is the one a veterinarian would recognise.</p>

    <p>The rule we apply everywhere on this site: where the sources conflict, take the more cautious reading, then say which reading you took and why. A guide that quietly picks the reassuring number is worse than no guide.</p>

    <h2>How to use this list</h2>
    <p>If your dog may have eaten something toxic, skip the reading and call a poison service first — the two hotlines above are staffed around the clock, and the fee is worth more than an hour of searching. If you are researching a question in advance, start with the Merck Veterinary Manual for the clinical detail and the ASPCA list for the quick yes/no, then come back to our guides for the arithmetic that neither of them does: how many grams of lactose, how many milligrams of theobromine per kilo, how many calories a treat actually costs.</p>

    <h2>Directories that list WagWise</h2>
    <ul>
      <li><strong><a href="https://puppysites.com">PuppySites.com</a></strong> — one of the oldest hand-maintained directories of dog websites on the web, running since 1999.</li>
    </ul>

    <h2>Suggest a resource</h2>
    <p>Know a reference we should be using? Email <a href="mailto:contact@wagwise.org">contact@wagwise.org</a>. We only list sources we have actually checked our own guides against.</p>
    """,
}

# ---------------------------------------------------------------------------
# Tool pages (interactive calculators / widgets).
# ---------------------------------------------------------------------------
TOOL = {
    "url": "/tools/dog-age-calculator/",
    "title": "Dog Age Calculator — Dog Years to Human Years",
    "description": "Convert your dog's age to human years by size. A quick, plain-language estimate using the standard veterinary approximation, not the outdated 7x rule.",
    "eyebrow": "TOOLS",
}

# ---------------------------------------------------------------------------
# Second tool (2026-11-06): chocolate toxicity calculator.
#
# Why this one: "chocolate toxicity calculator" is searched 6,600x/month in the
# US with a low ad-competition score, it peaks in December, and — unlike a 600th
# "can dogs eat X" article — a working calculator is the one asset on the site
# that other people have a reason to link to. The chocolate article already
# ranks and already carries the source material; this turns it into a tool.
# ---------------------------------------------------------------------------
TOOL_CHOCO = {
    "url": "/tools/chocolate-toxicity-calculator/",
    "title": "Chocolate Toxicity Calculator for Dogs — Dose by Weight",
    "description": "Work out how dangerous a chocolate dose is for your dog: theobromine per kilo of body weight, the four clinical thresholds, and what to do at each one.",
    "eyebrow": "TOOLS",
}

# ---------------------------------------------------------------------------
# Third tool (2026-11-07): daily food calculator.
#
# Why this one: /dog-nutrition/how-much-to-feed-my-dog/ is one of the three
# pages the site sends commercial traffic to, and it walks the reader through
# RER, the life-stage factor and the gram conversion — then hands them the
# arithmetic. Turning those four steps into a tool is the difference between a
# page that explains and an asset someone can link to or embed.
#
# What makes it different from the calculators already ranking: it prints the
# ±30% individual band Merck states rather than a single number, and it has no
# cup output, because the cup is the unit that cannot be answered across foods.
# ---------------------------------------------------------------------------
TOOL_FEED = {
    "url": "/tools/dog-food-calculator/",
    "title": "Dog Food Calculator: Grams per Day by Weight and Age",
    "description": "Work out grams per day from your dog's weight and the food label's kcal — with the ±30% individual range, a treat budget, and no misleading cup conversion.",
    "eyebrow": "TOOLS",
}

# ---------------------------------------------------------------------------
# Fourth tool (2026-11-08): toxic-food dose calculator.
#
# Why this one: the 28 pages GSC reports as "crawled, not indexed" are all in the
# can-dogs-eat family, and the measured difference between the indexed and the
# unindexed half is internal links (14.7 vs 8.1), not word count or originality
# (47 pages, 1,081 pairwise comparisons, highest overlap 0.216). Chasing all 28
# would be 28 x a ten-cent ad click. The five toxicity pages are the only ones in
# that family with real advertiser value — pet insurance, emergency clinics, poison
# lines — so they get a tool instead of a rewrite, and the tool is the asset that
# can be embedded elsewhere, which is the only link acquisition that works here.
#
# It is deliberately not a second chocolate calculator: chocolate already has one.
# These seven are quoted in five different units, which is the reason owners get
# them wrong — mg/kg for xylitol, g/kg for allium, grams of ethanol for a drink.
# ---------------------------------------------------------------------------
TOOL_TOXIN = {
    "url": "/tools/toxic-food-dose-calculator/",
    "title": "Dog Poisoning Dose Calculator: 7 Toxic Foods by Weight",
    "description": "Turn what your dog ate into a dose per kilogram, then check it against the published threshold: xylitol, grapes, onion, garlic, macadamia, caffeine, alcohol.",
    "eyebrow": "TOOLS",
}

# ---------------------------------------------------------------------------
# Reference asset: the 48-food safety chart (2026-11-02, extended 11-12).
#
# Why this page exists: 47 separate "can dogs eat X" pages answer one question
# each, but nobody lands on them with a specific food in mind — they land with
# a dog and a plate. A single tiered table is the shape people actually search
# for ("dog food safety chart"), it is the shape other sites link to, and it
# gives all 47 pages one strong internal hub. The differentiator against the
# charts that already rank (AKC, ASPCA, PetMD) is that every other chart gives
# a verdict and this one gives a dose: "safe or toxic" is not the question
# anyone actually has.
# ---------------------------------------------------------------------------
FOOD_CHART = {
    "url": "/dog-nutrition/food-safety-chart/",
    "title": "Foods Dogs Can Eat: 48-Food Safety Chart, Safe vs Toxic",
    "description": "The foods dogs can eat, and the ones that only look safe: 48 rows in four risk tiers, each with the dose that decides the case and the number behind it.",
    "tier_defs": [
        ("Tier 1", "Everyday", "Plain, cooked where relevant, and small enough to stay inside the treat budget. Nothing here needs a calculation beyond portion size."),
        ("Tier 2", "A ceiling", "Safe, but carries sugar, fat, lactose or a compound that stops being harmless at volume. These are the foods where the amount is the whole answer."),
        ("Tier 3", "One part is the problem", "The flesh is fine and something attached to it is not — a pit, a cob, a skin, a green stage, a mould. This is the tier people misread most often."),
        ("Tier 4", "No safe dose", "Either no amount has been established as safe, or the amount that causes harm is small enough to arrive by accident. These end in a phone call, not a portion."),
    ],
    "tiers": [
        {
            "label": "Tier 1 — Safe as an everyday treat",
            "count": 14,
            "intro": "These are the foods a vet will not sigh about. All of them still live inside the 10% rule below — a treat budget is a budget, not an exemption.",
            "rows": [
                ("chicken", "Plain, cooked, boneless, skinless", "The default bland-diet protein; keep toppers under 10% of daily calories"),
                ("eggs", "Fully cooked, no shell", "About 70 kcal and 6 g protein per large egg"),
                ("rice", "Plain white, cooked, no salt or butter", "About 205 kcal per cooked cup"),
                ("carrots", "Raw, cooked or frozen", "About 25 kcal per medium carrot — roughly half a biscuit"),
                ("cucumber", "Sliced, peeled or not", "About 8 kcal per half cup; 96% water"),
                ("green-beans", "Plain, cooked or raw, no salt", "About 31 kcal per cooked cup"),
                ("peas", "Plain, fresh or frozen, no salt", "About 81 kcal and 5 g protein per 100 g"),
                ("blueberries", "Fresh or frozen, unsweetened", "About 84 kcal per cup, almost no fat"),
                ("strawberries", "Fresh, hulled, no sugar", "About 32 kcal per 100 g"),
                ("watermelon", "Flesh only — no rind, no seeds", "About 45 kcal per diced cup; 92% water"),
                ("pumpkin", "Plain canned or cooked — never pie filling", "About 0.17 g of fibre per tablespoon, so the famous 'spoon of pumpkin' is a small dose"),
                ("sweet-potato", "Cooked and plain; raw is hard to digest", "Baked spikes blood sugar far more than boiled — relevant for diabetic dogs"),
                ("salmon", "Cooked, boneless, plain", "A genuine omega-3 source; never raw, and never the smoked kind"),
                ("shrimp", "Cooked, peeled, unseasoned", "About 110 mg sodium per 100 g — and two to four times that if STPP-treated"),
            ],
        },
        {
            "label": "Tier 2 — Safe, with a ceiling",
            "count": 15,
            "intro": "Every food in this tier is fine in a small amount and unhelpful in a large one. The ceilings below are the actual reason these foods show up in vet visits: not toxicity, arithmetic.",
            "rows": [
                ("apples", "Flesh only — no core, no seeds", "About 50 kcal per 100 g; 2–3 thin slices for a dog under 5 kg"),
                ("bananas", "Peeled flesh", "One 1 cm slice per 5 kg of body weight"),
                ("mango", "Flesh only, no skin, no pit", "About 50 kcal and 11 g sugar per 83 g"),
                ("pineapple", "Fresh, or canned in juice and drained", "About 42 kcal per 80 g fresh; canned carries 12–14 g sugar per 100 g"),
                ("peaches", "Flesh only, fresh, no skin if it upsets the gut", "About 12 g sugar per 100 g, most of it in the juice"),
                ("yogurt", "Plain, unsweetened, live cultures", "4.5–5 g lactose per 100 g; Greek is lower at 3–4 g"),
                ("milk", "Generally not — most adults cannot digest it", "Lactase falls after weaning, so a bowl usually means gas and loose stool"),
                ("cheese", "Plain hard cheese, small cube", "About 180 mg sodium per 30 g of cheddar"),
                ("bread", "Plain baked bread, thumbnail-sized piece", "About 70 kcal per 25 g slice, with almost no usable nutrition"),
                ("honey", "Plain honey, a dab", "About 17 g of sugar per tablespoon"),
                ("popcorn", "Air-popped, no butter, no salt", "About 8 g and 31 kcal per cup; unpopped kernels are the dental risk"),
                ("peanut-butter", "Plain — and check the label for xylitol every time", "Two teaspoons a day is plenty for a medium dog"),
                ("broccoli", "Plain, steamed or raw, chopped", "Keep to about 10% of daily calories; isothiocyanates irritate the gut above that"),
                ("spinach", "Cooked, small amount, water poured off", "750 mg oxalate per 100 g raw; blanching removes 30–50%"),
                ("oranges", "Peeled flesh, seeds out — no peel and no pith", "About 12 g of sugar per 100 g; a segment or two is a treat, the peel is a skin the gut will not take"),
            ],
        },
        {
            "label": "Tier 3 — The flesh is fine, one part is not",
            "count": 12,
            "intro": "This is the tier that causes the most unnecessary panic and the most unnecessary vet bills, in roughly equal measure. In every case the answer depends on which part the dog got, not on the food itself.",
            "rows": [
                ("almonds", "Sweet almonds, a few, never whole for a small dog", "Sweet and bitter almonds differ about fifty-fold in cyanide; 5–20 bitter almonds can kill a 10 kg dog"),
                ("avocado", "Flesh only — no pit, no skin", "About 15% fat; half a medium avocado is roughly 160 kcal"),
                ("cherries", "Flesh only, pitted", "The pit is a physical obstruction first and a cyanide source second; wilted leaves are worse than the fruit"),
                ("corn", "Kernels cut off the cob", "A cob is 15–20 cm long and 4–5 cm across — wider than the small intestine of most dogs"),
                ("garlic", "None — this is the toxic end of the tier", "About 5 g per kg of body weight; three to five times more potent than onion per gram"),
                ("onion", "None — raw, cooked or powdered", "About 15–30 g per kg of body weight; onion powder is concentrated"),
                ("potato", "Cooked, peeled, plain", "Raw, green or sprouted potatoes carry solanine; cooking does not remove it from a green potato"),
                ("tomato", "Ripe red flesh only — no stem, no leaves, no green fruit", "Green tomato runs 90–320 mg/kg solanine; ripe red is under 5 mg/kg"),
                ("walnuts", "Fresh English walnuts, one or two", "Black or mouldy walnuts carry tremorgenic mycotoxins — a same-day vet visit, not a wait-and-see"),
                ("ham", "A few plain shreds, rarely", "1,000–1,200 mg sodium per 100 g against a 10 kg dog's ~200 mg daily need"),
                ("ice-cream", "A lick of plain vanilla, if dairy sits well", "About 4 g lactose per 65 g scoop; every 'sugar-free' tub needs a xylitol check"),
                ("plums", "Flesh only, pitted", "About 1.3 g sorbitol per dried plum — enough to loosen the gut in a small dog"),
            ],
        },
        {
            "label": "Tier 4 — No established safe dose",
            "count": 7,
            "intro": "Do not wait for symptoms in this tier. The relevant instruction is a phone call, and the numbers below are what you read out to the vet.",
            "rows": [
                ("alcohol", "None", "Lethal at about 5.5–7.9 g of pure ethanol per kg, and it hides in rising dough and fallen fruit"),
                ("caffeine", "None", "Mild signs from about 20 mg/kg, serious toxicity near 40–60 mg/kg, roughly 140 mg/kg fatal"),
                ("chocolate", "None", "A 10 kg dog shows mild signs from 3–4 oz of milk chocolate but under half an ounce of baking chocolate"),
                ("grapes", "None — grapes and raisins alike", "No safe amount has ever been established; a 5 kg dog and three grapes is the same danger zone as a 30 kg dog and a bunch"),
                ("macadamia-nuts", "None", "Signs from about 1 g of nut per kg — a couple of nuts for a 10 kg dog"),
                ("xylitol", "None", "About 50 mg/kg triggers the insulin crash; around 500 mg/kg risks liver injury"),
                ("raw-dough", "None", "Live yeast produces ethanol in a warm stomach, and the dough expands while it does"),
            ],
        },
    ],
    "head": """
<div class="eyebrow">REFERENCE</div>
<h1>Foods dogs can eat — and the 48 that need a second look</h1>
<p class="lede">Most "can my dog eat this" charts give two answers — safe or toxic. That is not the question anyone actually has at nine in the evening with a dog watching them eat. The question is <em>how much</em>, and <em>which part</em>. Here are all 48 foods in four risk tiers, each row carrying the number that decides it.</p>
<p class="print-credit">wagwise.org/dog-nutrition/food-safety-chart &nbsp;·&nbsp; reviewed 2 November 2026 &nbsp;·&nbsp; general information, not veterinary advice</p>

<h2>The seven with no safe dose — the toxic end of the list</h2>
<p>Seven of the 48 foods have no established safe amount at all. They are not "more dangerous" in the abstract — they are dangerous in quantities that arrive by accident, which is a different problem from a food you simply should not over-feed.</p>
<table>
<thead><tr><th style="text-align:left">Food</th><th style="text-align:left">The dose that matters</th></tr></thead>
  <tr><td><a href="/dog-nutrition/can-dogs-eat-chocolate/">Chocolate</a></td><td>A 10 kg dog shows mild signs from 3&ndash;4 oz of milk chocolate, and from under half an ounce of baking chocolate — <a href="/tools/chocolate-toxicity-calculator/">run the dose</a> for your own dog's weight</td></tr>
  <tr><td><a href="/dog-nutrition/can-dogs-eat-grapes/">Grapes and raisins</a></td><td>No threshold has ever been established — three grapes in a 5 kg dog is treated as seriously as a bunch in a 30 kg dog</td></tr>
  <tr><td><a href="/dog-nutrition/can-dogs-eat-xylitol/">Xylitol</a></td><td>About 50 mg/kg triggers the insulin crash; around 500 mg/kg risks liver injury</td></tr>
  <tr><td><a href="/dog-nutrition/can-dogs-eat-macadamia-nuts/">Macadamia nuts</a></td><td>Signs from about 1 g of nut per kg — a couple of nuts for a 10 kg dog</td></tr>
  <tr><td><a href="/dog-nutrition/can-dogs-eat-caffeine/">Caffeine</a></td><td>Mild signs from about 20 mg/kg, serious toxicity near 40&ndash;60 mg/kg, roughly 140 mg/kg fatal</td></tr>
  <tr><td><a href="/dog-nutrition/can-dogs-eat-alcohol/">Alcohol</a></td><td>Lethal at about 5.5&ndash;7.9 g of pure ethanol per kg &mdash; and it hides in rising dough and fallen fruit</td></tr>
  <tr><td><a href="/dog-nutrition/can-dogs-eat-raw-dough/">Raw bread dough</a></td><td>Live yeast produces ethanol in a warm stomach while the dough expands inside the dog</td></tr>
</table>
<p>Every one of those ends in a phone call rather than a portion. If you are reading this because one of them just happened, the numbers above are what the vet will ask for — read them out, then follow the instructions on that food's own page. For the emergency sequence itself — the symptoms that mean poisoning, the first ten minutes, and what not to do — the <a href="/dog-nutrition/foods-toxic-to-dogs/">full toxic-foods list</a> walks through it step by step.</p>

<h2>Foods dogs can eat: the everyday list</h2>
<p>The larger group, and the one that gets far less attention than it deserves. Fourteen of the 48 foods are ordinary, useful treats when they are plain and inside the 10% treat budget: <a href="/dog-nutrition/can-dogs-eat-chicken/">plain cooked chicken</a>, <a href="/dog-nutrition/can-dogs-eat-eggs/">cooked eggs</a>, <a href="/dog-nutrition/can-dogs-eat-rice/">white rice</a>, <a href="/dog-nutrition/can-dogs-eat-carrots/">carrots</a>, <a href="/dog-nutrition/can-dogs-eat-cucumber/">cucumber</a>, <a href="/dog-nutrition/can-dogs-eat-green-beans/">green beans</a>, <a href="/dog-nutrition/can-dogs-eat-peas/">peas</a>, <a href="/dog-nutrition/can-dogs-eat-blueberries/">blueberries</a>, <a href="/dog-nutrition/can-dogs-eat-strawberries/">strawberries</a>, <a href="/dog-nutrition/can-dogs-eat-watermelon/">watermelon</a> (flesh only), <a href="/dog-nutrition/can-dogs-eat-pumpkin/">plain pumpkin</a>, <a href="/dog-nutrition/can-dogs-eat-sweet-potato/">cooked sweet potato</a>, <a href="/dog-nutrition/can-dogs-eat-salmon/">cooked salmon</a> and <a href="/dog-nutrition/can-dogs-eat-shrimp/">peeled shrimp</a>.</p>
<p>Two caveats survive even here. "Plain" is doing real work in that list — no salt, no butter, no onion or garlic powder, no xylitol — and the 10% ceiling applies to all of it. A dog can get fat on chicken and rice. The calorie figure for each of those 14 is in the tier table below, because the arithmetic is the part owners underestimate.</p>

<h2>Why this chart is built differently</h2>
<p>Three things separate this page from the wall charts and laminated posters. First, <strong>every row carries a number</strong>, not an adjective. "High in salt" tells you nothing; "1,000 mg of sodium per 100 g against a daily need of 200 mg" tells you whether tonight matters. Second, <strong>there are four tiers instead of two</strong>, because the largest group of foods — the ones that are perfectly fine except for one attached part — gets flattened into "toxic" by a two-tier chart, and people then panic over a piece of watermelon and shrug at a macadamia nut. Third, <strong>every row links to the page that shows its working</strong>: the dose arithmetic, the source, and the date it was last checked.</p>
<p>If you only read one paragraph, read the tier definitions and then jump to the food you are holding.</p>

<h2>The four tiers</h2>
<table class="chart-tbl">
<thead><tr><th style="text-align:left">Tier</th><th style="text-align:left">Name</th><th style="text-align:left">What it means</th></tr></thead>
  <tr><td><strong>Tier 1</strong></td><td>Everyday</td><td>Plain, cooked where relevant, and small enough to stay inside the treat budget. Nothing here needs a calculation beyond portion size.</td></tr>
  <tr><td><strong>Tier 2</strong></td><td>A ceiling</td><td>Safe, but carries sugar, fat, lactose or a compound that stops being harmless at volume. These are the foods where the amount is the whole answer.</td></tr>
  <tr><td><strong>Tier 3</strong></td><td>One part is the problem</td><td>The flesh is fine and something attached to it is not — a pit, a cob, a skin, a green stage, a mould. This is the tier people misread most often.</td></tr>
  <tr><td><strong>Tier 4</strong></td><td>No safe dose</td><td>Either no amount has been established as safe, or the amount that causes harm is small enough to arrive by accident. These end in a phone call, not a portion.</td></tr>
</table>

<h2>The 10% rule, in numbers</h2>
<p>Every "safe" verdict on this page sits on top of one rule: <strong>treats of any kind should stay under about 10% of your dog's daily calories.</strong> It is worth doing the arithmetic once, because the answer surprises most owners.</p>
<p>A 10 kg dog on a typical maintenance diet eats roughly 600 kcal a day. Ten per cent of that is <strong>60 kcal</strong> — and 60 kcal is:</p>
<ul>
  <li>about two and a half medium carrots, or</li>
  <li>about three-quarters of a cup of blueberries, or</li>
  <li>one large egg and a small piece of chicken, or</li>
  <li>half a medium avocado, which would use the entire budget on 15% fat and no complete nutrition.</li>
</ul>
<p>That is the whole reason a food can be "safe" and still be a bad idea. A dog does not need treats to be nutritious — it needs them to be small. When someone tells you their dog "only gets healthy treats" and the dog is overweight, this arithmetic is usually why.</p>
""",
    "tail": """
<h2>The three mistakes that cause most of the trouble</h2>
<p><strong>"A little bit can't hurt."</strong> In Tier 4, a little bit is the dose. Macadamia nuts produce tremors from about 1 g of nut per kilogram of body weight — for a 10 kg dog that is a couple of nuts, not a handful. Xylitol reaches the blood-sugar threshold at 50 mg/kg, which is less than a single piece of some sugar-free gums for a small dog. The phrase "a little bit" is calibrated for humans eating human food, and it does not transfer.</p>
<p><strong>"It's natural, so it's gentle."</strong> Xylitol is a plant-derived sweetener sold in health-food aisles. Amygdalin is marketed online as "vitamin B17". Black walnuts are simply walnuts that fell off a tree. Natural describes where a compound came from, not what it does to a dog's liver. The most dangerous items on this chart are all natural.</p>
<p><strong>"He's eaten it before and was fine."</strong> This one is true for grapes and false as a safety argument. Individual dogs vary enormously in how they handle grape ingestion — some have survived a handful with no effect, others have gone into kidney failure after a few. No safe amount has ever been established, which means a previous uneventful grape is evidence about one dog on one day, not a green light.</p>

<h2>What this chart deliberately leaves out</h2>
<p>Being clear about the edges is part of being trustworthy about the middle. This chart does not cover:</p>
<ul>
  <li><strong>Raw and undercooked meat.</strong> The risk is bacterial (Salmonella, Listeria, E. coli) rather than toxic, it depends on the supply chain, and it is a separate argument from "is this food poisonous".</li>
  <li><strong>Medication, supplements and human vitamins.</strong> These follow completely different dose logic and deserve their own page, not a row here.</li>
  <li><strong>Your dog's own history.</strong> A dog with pancreatitis should not be eating anything in the high-fat column regardless of tier. A dog with a calcium oxalate stone history should skip spinach outright. The chart gives the general answer; your vet gives yours.</li>
  <li><strong>Breed-specific sensitivity.</strong> Some breeds — Akitas and Shibas among them — are markedly more sensitive to Allium damage than the average dog, which moves garlic and onion from "avoid" to "strictly avoid" for them.</li>
</ul>

<h2>If something on this chart already happened</h2>
<p>Skip the rest of the page and call. Have three things ready, because the vet will ask for all of them: <strong>what the food was</strong> (including the brand and whether it was sugar-free), <strong>how much</strong> (the packet is better than an estimate), and <strong>your dog's weight</strong>. Those three answers decide the treatment, and "he ate some gum" cannot be converted into a dose by anyone.</p>
<p>Do not induce vomiting unless a vet tells you to. For caustic or sharp items it makes the damage worse, and for some toxins the timing has already passed.</p>

<h2>Sources and how this chart is maintained</h2>
<p>The dose figures here are drawn from veterinary toxicology references and the underlying case literature, and each linked page names its own sources. Where a number is contested — the threshold for garlic, the exact toxic principle in avocado — the linked page says so rather than picking the tidiest figure.</p>
<p>Every row is re-checked on a rolling six-month cycle, and immediately when a source changes. If a number here disagrees with a source you trust, write to <a href="mailto:contact@wagwise.org">contact@wagwise.org</a> with the row and the source, and it gets fixed and re-dated. The <a href="/about/editorial-standards/">editorial standards</a> page explains how the guides are written and reviewed.</p>
<p><strong>Using this chart.</strong> You are welcome to cite it, quote a row, or reproduce the tier structure with attribution and a link back to this page. It is kept current precisely so that other people can rely on it rather than re-deriving the numbers.</p>
<p class="muted" style="font-size:14px">Last full review: 2 November 2026. This page is general information, not veterinary advice. For anything urgent, call your vet or the nearest emergency clinic.</p>
""",
}


# --- Section-page bodies -----------------------------------------------------
# 10-28: section pages were 138-296 words (a card grid plus one sentence), which
# tells Google the directory is empty. Each pillar now carries a real body above
# the card grid: a framework, a reference table, and the "when this becomes a
# vet visit" threshold. Injected after PILLARS so the dict above stays readable.
PILLAR_BODY = {}

PILLAR_BODY["dog-care"] = """
<h2>What routine care actually looks like</h2>
<p>Dogs do not complain about the things that are done to them weekly, which is exactly why routine care slips. The list is short, and almost all of it takes less time than a walk.</p>
<table>
<thead><tr><th style="text-align:left">Task</th><th style="text-align:left">How often</th><th style="text-align:left">Why it matters</th></tr></thead>
  <tr><td>Brushing teeth</td><td>Daily, or at least every other day</td><td>Plaque hardens into tartar within 48 hours; most dogs over three have some periodontal disease</td></tr>
  <tr><td>Body check by hand</td><td>Weekly</td><td>Lumps, sore spots and hot ears are found by touch long before they are found by eye</td></tr>
  <tr><td>Ear check</td><td>Weekly for floppy-eared breeds</td><td>A smell or dark discharge is the first sign of infection, and it is treatable at that stage</td></tr>
  <tr><td>Brushing coat</td><td>Two to three times a week</td><td>Prevents matting and spreads skin oils; double coats need more in shedding season</td></tr>
  <tr><td>Nail trim</td><td>Every three to four weeks</td><td>Overlong nails change how the paw lands, which puts strain on the joints</td></tr>
  <tr><td>Bath</td><td>Every four to eight weeks</td><td>More often strips the coat's oils; less often is usually fine for a healthy dog</td></tr>
  <tr><td>Weigh-in</td><td>Monthly</td><td>Weight is the cheapest early warning for heart, thyroid and joint disease</td></tr>
</table>

<h2>The three things owners skip, and what they cost</h2>
<p><b>Teeth.</b> The single most skipped task and the one with the clearest consequence. By the time bad breath is obvious, there is usually tartar below the gumline, and treating it means an anaesthetic dental. Two minutes a day with a dog toothbrush is the whole intervention. If your dog has never had it done, start with a finger and toothpaste formulated for dogs — human toothpaste is not safe to swallow.</p>
<p><b>Nails.</b> Dogs that walk on pavement still need trims, because the dewclaw never touches the ground and the side nails wear unevenly. A dog that clicks on hard floors is overdue. The risk of cutting too deep is real, so take small slices and have styptic powder to hand — the full method is in <a href="/dog-care/how-to-trim-dog-nails/">how to trim dog nails without the drama</a>.</p>
<p><b>Ears.</b> Floppy ears trap warmth and moisture, which is why spaniels, retrievers and poodles top the infection statistics. A weekly sniff and a wipe of the visible folds with a vet-approved cleaner is enough. Do not push cotton buds into the canal, and do not use alcohol or vinegar mixes on a dog that already has sore ears.</p>

<h2>Care by life stage</h2>
<table>
<thead><tr><th style="text-align:left">Stage</th><th style="text-align:left">What moves to the front</th><th style="text-align:left">Vet rhythm</th></tr></thead>
  <tr><td>Puppy (under 12 months)</td><td>Handling practice, teeth habit, nails while they are still small enough to hold</td><td>Vaccination course, then monthly weigh-ins</td></tr>
  <tr><td>Adult (1–7 years)</td><td>Weight maintenance, dental care, coat and ear routine</td><td>Annual check, dental check every visit</td></tr>
  <tr><td>Senior (7 years and up)</td><td>Joint comfort, softer bedding, shorter and more frequent walks</td><td>Every six months, with bloodwork</td></tr>
</table>
<p>The reason senior care is listed separately is that the routine changes shape rather than intensity. A senior dog does not need fewer checks — it needs them more often, and it needs the owner to notice slower stairs and reluctance to jump before it becomes a diagnosis.</p>

<h2>When grooming turns into a vet visit</h2>
<p>Stop and call the vet rather than continuing, if you see: bleeding that does not stop within a few minutes of pressure, a nail that keeps bleeding after styptic, gums that bleed when you brush, a head that is suddenly sensitive to being touched, a bad smell from one ear with head shaking, or a patch of skin that is red, weeping or spreading.</p>
<p>Two things are not emergencies but should be booked in: a dog that has started resisting having its paws handled (pain, not stubbornness, in most cases), and a dog that has developed a new lump you can feel but not see. Both are cheap to check and expensive to leave.</p>
"""

PILLAR_BODY["dog-training"] = """
<h2>Training is timing, not commands</h2>
<p>A dog does not learn "sit" because the word is repeated. It learns because something good arrived within about three seconds of the behaviour. That window is the whole game: reward inside it and the dog connects the two; reward outside it and you reinforce whatever happened next, which is usually standing up.</p>
<p>This is why a marker word — "yes" — earns its place. It fires the instant the behaviour happens and buys you the two seconds it takes to get a treat out of a pocket. Mark, then pay. The dog learns the marker predicts food, and the marker becomes usable at a distance and without a hand in your pocket.</p>

<h2>One behaviour at a time</h2>
<p>Most training goes wrong by trying to fix three things at once. Cut every skill into its smallest version, get that reliable in a quiet room, then add one variable at a time — distance, duration, or distraction, never two together.</p>
<table>
<thead><tr><th style="text-align:left">Skill</th><th style="text-align:left">First version</th><th style="text-align:left">Then add</th></tr></thead>
  <tr><td>Recall</td><td>Two steps away, indoors, no distraction</td><td>Distance, then a garden, then a park on a long line</td></tr>
  <tr><td>Settle</td><td>Ten seconds on a mat while you stand still</td><td>Duration, then you moving, then visitors</td></tr>
  <tr><td>Loose lead</td><td>Five steps in the hallway with no tension</td><td>Front door, then pavement, then other dogs at a distance</td></tr>
  <tr><td>Leave it</td><td>Treat under a shoe, dog backs off</td><td>Food on the floor, then outdoors, then dropped items</td></tr>
</table>

<h2>How long a session should be</h2>
<p>Short and finished beats long and abandoned. A puppy has an attention span measured in minutes; five minutes twice a day teaches more than one twenty-minute session, because the last five minutes of the long session are where the mistakes and the frustration live.</p>
<p>End every session on a behaviour the dog already knows. That last success is what it remembers, and it is what makes the dog willing to come back out tomorrow. If a session has gone badly, do not push through to a win — stop, put the treats away, and reset later.</p>

<h2>The five mistakes that undo progress</h2>
<p><b>1. Repeating the cue.</b> "Sit, sit, sit" teaches the dog that the first word is background noise. Say it once, wait two seconds, then make it easier.</p>
<p><b>2. Paying for the wrong moment.</b> A dog that sits and then breaks before the treat arrives has been paid for breaking. Wait for the behaviour, mark it, then reach.</p>
<p><b>3. Training when the dog is over threshold.</b> A dog that is already barking at another dog cannot learn. Increase distance until it can eat and think, then work there.</p>
<p><b>4. Using punishment for a fear response.</b> Corrections suppress the visible behaviour and leave the emotion in place, which is how a dog that was once merely worried becomes a dog that snaps without warning. This is the one mistake with a genuine welfare cost.</p>
<p><b>5. Practising only in the easy place.</b> A dog that sits perfectly in the kitchen and nowhere else has learned the kitchen. Proof the behaviour in a new location every week, at a lower difficulty than you think you need.</p>

<h2>What "positive" actually means</h2>
<p>Reward-based training is not permissive training. The dog still has boundaries and still hears "no" — what changes is that the boundary is taught by making the wanted behaviour worth doing, and by managing the environment so the unwanted one is not rehearsed. A puppy that cannot reach the bin does not need to be told off at the bin.</p>
<p>Start with the two guides most owners need first: <a href="/dog-training/how-to-crate-train-a-puppy/">crate training a puppy</a> and <a href="/dog-training/how-to-stop-puppy-biting/">stopping puppy biting</a>. Both are built on the same three-second rule, applied to the two problems that make the first month hardest.</p>
"""

PILLAR_BODY["dog-health"] = """
<h2>Three questions that sort any symptom</h2>
<p>Owners usually want a diagnosis. What they actually need at 11pm is a triage decision, and that comes from three questions: is the dog breathing normally, is it responsive and steady on its feet, and is there blood or a distended belly. If any answer is wrong, it is a now problem regardless of what else is going on.</p>
<table>
<thead><tr><th style="text-align:left">What you are seeing</th><th style="text-align:left">How fast to act</th></tr></thead>
  <tr><td>Difficulty breathing, blue or pale gums, collapse, seizure, bloated and unproductive retching</td><td><b>Emergency now</b> — call the vet while you are on the way</td></tr>
  <tr><td>Repeated vomiting, blood in stool or vomit, straining to urinate, eye injury, suspected poisoning</td><td><b>Today</b> — same-day appointment</td></tr>
  <tr><td>Soft stool for a day, mild limping, occasional reverse sneeze, one episode of vomiting with normal energy after</td><td><b>Watch 24–48 hours</b>, with a note of what changed</td></tr>
</table>
<p>The distinction that matters most is energy. A dog that vomited once and then asked for a walk is in a different category from a dog that vomited once and went to lie in a dark room. Behaviour is the signal; the symptom count is not.</p>

<h2>Normal values worth knowing by heart</h2>
<table>
<thead><tr><th style="text-align:left">Measure</th><th style="text-align:left">Normal range for an adult dog</th></tr></thead>
  <tr><td>Body temperature</td><td>38.0–39.2 °C (101–102.5 °F)</td></tr>
  <tr><td>Resting breathing rate</td><td>10–30 breaths per minute</td></tr>
  <tr><td>Heart rate</td><td>Small breeds 120–160, medium 70–120, large 60–100 bpm</td></tr>
  <tr><td>Capillary refill (gum press)</td><td>Colour returns within 2 seconds</td></tr>
</table>
<p>These numbers are less useful as absolutes than as your dog's own baseline. A breathing rate that has gone from 16 to 34 at rest is worth a call even though both ends sit inside the published range. Take the readings when the dog is calm and write them down — a number you can compare against is the whole point.</p>

<h2>The combinations that are red flags</h2>
<p>Single symptoms are usually minor. Combinations are what veterinarians react to. Vomiting plus a distended abdomen plus unproductive retching is a gastric dilation pattern and is fatal within hours without surgery. Drinking a lot plus urinating a lot plus weight loss points at diabetes or kidney disease rather than a behaviour problem. A head tilt plus flicking at one ear plus loss of balance is more than an ear infection. Pale gums plus weakness plus a recent injury is internal bleeding until proven otherwise.</p>
<p>If two or more of these appear together, do not wait for the third.</p>

<h2>How to describe a symptom so the vet can help</h2>
<p>Photograph it. A stool, a limp, a lump, a pile of vomit — a phone photo taken in the moment is worth more than any description you will manage on the phone an hour later. Then note four things: when it started, whether it is getting better or worse, what the dog ate in the previous 24 hours, and whether energy and appetite have changed.</p>
<p>That last pair is what separates "bring it in" from "watch it". Appetite and energy are the two most sensitive indicators a dog has, and they are the two owners are best placed to judge.</p>
<p>For the symptoms that send most people to this section: <a href="/dog-health/dog-vomiting-causes/">vomiting</a>, <a href="/dog-health/why-is-my-dog-shaking/">shaking</a>, <a href="/dog-health/dog-not-eating-but-drinking-water/">not eating but drinking</a>, and <a href="/dog-health/dog-ear-infection-symptoms/">ear infection signs</a>.</p>
"""

PILLAR_BODY["cat"] = """
<h2>Cats are not small dogs</h2>
<p>Almost every cat problem in this section comes from applying dog logic to a cat. A dog that is shut out of a room is mildly annoyed; a cat that is shut out of a room may start urinating on the bed, because a cat's sense of security is built on territory and routine rather than on social approval. Cats are not stubborn and they are not vengeful — they are specific about conditions, and when the conditions are wrong they show it through behaviour and through hiding.</p>

<h2>The three complaints behind most cat questions</h2>
<table>
<thead><tr><th style="text-align:left">Problem</th><th style="text-align:left">Most common real cause</th><th style="text-align:left">First step</th></tr></thead>
  <tr><td>Peeing outside the box</td><td>Medical, in a large share of cases — cystitis, crystals, arthritis making the box painful to climb into</td><td>Vet visit before behaviour work; a urine sample is the cheapest test you will run</td></tr>
  <tr><td>Scratching furniture</td><td>No acceptable scratching surface in the right place, or one that moves</td><td>A sturdy vertical post next to the scratched object, not in another room</td></tr>
  <tr><td>Meowing at night</td><td>Unspent energy, hunger timing, or a medical cause in older cats</td><td>Play-and-feed sequence before bed; bloodwork if the cat is over ten</td></tr>
</table>
<p>The order matters. Cats hide illness well, and a behavioural explanation is the more comfortable one to reach for, which is why it is often the wrong one. Litter box avoidance in particular should be treated as a medical question until a vet has ruled it out — the behaviour work comes after, not instead.</p>

<h2>The stress signals you are probably missing</h2>
<p>Cats advertise stress quietly. Hiding more than usual, eating only at night, a coat that has stopped being groomed, over-grooming a patch bald, sitting with the head pressed against a wall, and a tail that flicks while the cat is supposedly resting are all reports worth acting on. A cat that has stopped jumping onto the bed is often a cat with joint pain, not a cat that has gone off you.</p>
<p>Change is the other trigger. A new baby, a new flatmate, a new cat, moved furniture or a building site next door will all show up as behaviour before it shows up as anything else. Cats do not need the change removed; they need somewhere to retreat to, resources in more than one place, and time.</p>

<h2>What a cat actually needs set up</h2>
<p>The rule of thumb that resolves most multi-cat friction: one litter box per cat plus one, spread across different rooms rather than lined up together. Food and water in separate places, because cats prefer not to drink where they eat. Somewhere high to sit, because vertical space is how a cat controls its own exposure. And a scratching post that is tall enough for the cat to stretch fully — most bought posts are too short, which is why the sofa wins.</p>
<p>None of this is enrichment for its own sake. Each item removes a reason for the behaviour that brought you to this page.</p>

<h2>When it is not behavioural at all</h2>
<p>See a vet rather than adjusting the house if: a cat stops eating for more than 24 hours (in cats this is a genuine emergency, not a hunger strike), drinks and urinates noticeably more, loses weight while eating normally, has a sudden change in litter box habits after years of consistency, or starts vocalising at night when it never used to. Those five are the classic presentations of the conditions that are treatable early and difficult late.</p>

<h2>Which guide answers your question</h2>
<p>Nine guides cover this section. Match the complaint to the guide rather than reading them in order — the cat in front of you has one problem, not nine.</p>
<table>
<thead><tr><th style="text-align:left">What you are seeing</th><th style="text-align:left">Go here</th></tr></thead>
  <tr><td>A new cat, no idea where to start</td><td><a href="/cat/cat-litter-training/">Litter box training from day one</a></td></tr>
  <tr><td>Peeing or pooing outside a box that used to work</td><td><a href="/cat/cat-not-using-litter-box/">Why cats stop using the litter box</a> — vet first, behaviour second</td></tr>
  <tr><td>Vertical spray marks on walls, doors or furniture</td><td><a href="/cat/cat-spraying-how-to-stop/">How to stop a cat spraying indoors</a></td></tr>
  <tr><td>Sofa and chair corners shredded</td><td><a href="/cat/cat-scratching-furniture/">Redirecting scratching to a post that works</a></td></tr>
  <tr><td>Wretching, coughing up tubes of hair</td><td><a href="/cat/cat-hairballs/">Hairballs: when they are normal and when they are not</a></td></tr>
  <tr><td>Yowling at 3am, every night</td><td><a href="/cat/why-does-my-cat-meow-at-night/">Why cats meow at night</a> — including the age and thyroid angle</td></tr>
  <tr><td>Second cat arriving, or a slow introduction</td><td><a href="/cat/how-to-introduce-cats/">Introducing cats without a fight</a></td></tr>
  <tr><td>Resident cats suddenly fighting</td><td><a href="/cat/cats-fighting-in-same-house/">Cats fighting in the same house</a> — includes the post-vet non-recognition trap</td></tr>
  <tr><td>Hiding, over-grooming, off food, "not himself"</td><td><a href="/cat/signs-of-stress-in-cats/">Signs of stress in cats</a> — starts with the physical signals</td></tr>
</table>
"""

PILLAR_BODY["best"] = """
<h2>How these guides are put together</h2>
<p>This section exists to answer one question: what should I buy, and what should I avoid? The honest answer starts with a limitation — there is no laboratory here, and no sponsored placement. Nothing in these guides is paid for, and no brand has been given a ranking in exchange for anything.</p>
<p>What there is instead is a specification approach. Rather than declaring one crate or harness "the best", each guide sets out the measurements and construction details that decide whether a product works, and then explains how to check those against the dog in front of you. A crate that is perfect for a 12 kg dog that settles quickly is the wrong crate for a 12 kg dog with separation anxiety.</p>

<h2>What we check before recommending anything</h2>
<table>
<thead><tr><th style="text-align:left">Category</th><th style="text-align:left">What decides it</th></tr></thead>
  <tr><td>Fit</td><td>Measured dimensions against the dog, with growth allowance; harnesses checked at chest rather than neck</td></tr>
  <tr><td>Construction</td><td>Bar spacing and gauge, weld quality, latch type, whether the frame can be bent by a determined dog</td></tr>
  <tr><td>Safety failure modes</td><td>What happens when it breaks — a crate latch that pops open, a harness strap that loosens under load, a collar that can be backed out of</td></tr>
  <tr><td>Cleaning</td><td>Whether it can actually be washed, because a product that is hard to clean stops being used</td></tr>
  <tr><td>Honest limits</td><td>What the product is not for — travel vs home, crate-rest vs everyday, pulling vs lunging</td></tr>
</table>
<p>The failure-mode row is the one that gets skipped in most buying guides and the one that matters most. Almost every product functions correctly on the first day. The question that separates a good purchase is what it does on the day the dog panics.</p>

<h2>Why there is no single "best" product</h2>
<p>Ranking products requires either testing them all under the same conditions, which needs a facility, or repeating the rankings of people who have one. Most "best of" lists are the second thing wearing the clothes of the first. A specification approach is less satisfying to read and considerably more useful: it survives the product being discontinued, and it works for a dog whose size or temperament was not in anyone's test group.</p>
<p>Where a guide does make a recommendation, it is written as a fit-for-purpose statement rather than a ranking — the criterion, the range that satisfies it, and the reasons to go up or down within that range.</p>

<h2>How to use these guides</h2>
<p>Measure first, then read. Write down the dog's standing height, chest girth behind the front legs, and the length from chest to rump, and weigh it. Two of the three questions in every buying decision are answered by those numbers. Then read the section on failure modes and decide whether the risk profile matches your dog — a dog that has bent a crate before needs a different gauge, not a different colour.</p>
<p>If a guide here does not answer your question, that is worth knowing too: it means the question is specific enough that a vet, a trainer, or the manufacturer's own measurements should be the next stop rather than another list.</p>

<h2>Before you buy anything</h2>
<p>Three questions answer most of the purchase before a product is even shortlisted. How large will the dog be in six months, because a crate bought for a puppy is usually replaced inside a year. Where will this live, because a crate that has to be folded away every evening stops being used by the second week. And who else handles the dog, because a harness one person can fasten and another cannot is a harness that gets skipped on the days it matters most.</p>
<p>If those three cannot be answered yet, the specification in the guide will not help. Buy the tape measure first and come back with numbers.</p>
"""

for _k, _v in PILLAR_BODY.items():
    if _k in PILLARS:
        PILLARS[_k]["body"] = _v.strip()
