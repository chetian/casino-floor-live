"""The games, one entry each, for tools/game-pages.py.

Every number here was checked against the game's code (CasinoBros, branch
v2.0, 2026-12-15): CasinoCore/Sources/CasinoCore/Session/GameConfig.swift for
limits and seats, CasinoCore/Games/* for rules and paytables, and
HyperPixel/TowerCatalogueData.swift for where each game stands in the tower.
Change the game, change this, re-run the script.

Fields: slug (the URL), name, tile (short name), emblem (sprites/emblems),
group (hub section), title (<title>, <= 65), description (<= 160),
h1, lede [p], badges [(strong, rest)], summary (the hub's card),
rules_intro [p], rules [li], friends [p], faq [(q, a)], related [slug],
shot (optional {full, small, alt, caption}), og (optional image path).
"""

LASTMOD = '2026-12-15'

GROUPS = [
    ('table', 'The table games', 'Dealt at a real table\'s pace. Sit down beside your friends and play the same shoe, wheel or shooter.'),
    ('poker', 'The Poker Room', 'Up the escalators from the Grand Floor: cash games, tournaments anyone can start, and the card pit.'),
    ('machine', 'The machines', 'Walk up to any cabinet on the floor and play. On Apple Vision Pro you can stand at one full size.'),
    ('more', 'And the rest of the floor', 'Pinball, pool, coin pushers and the man with the cups.'),
]

COMMON_FAQ = [
    ('Is this real gambling?',
     'No. Casino Floor Live! is a game. Every chip is virtual: chips can\'t be bought, cashed out or exchanged for anything, and there is no way to wager or win real money. <a href="/age-rating">Read the age guide →</a>'),
    ('Can friends on iPhone and Android play together?',
     'Yes. A room holds up to 10 players on any mix of iPhone, iPad, Android and Apple Vision Pro, all on the same floor at the same time. Open a private room and send the code. There\'s no account to make. <a href="/play-with-friends">How multiplayer works →</a>'),
    ('Is it free?',
     'Yes, free on the App Store and Google Play, and every game has a table or a machine on the floors open to everyone. VIP is an optional one-time purchase that opens the members\' floors upstairs; it never improves the odds.'),
]

GAMES = []


def game(**g):
    GAMES.append(g)


# ---------------------------------------------------------------- poker room

game(
    slug='texas-holdem', name="Texas Hold'em", tile="Texas Hold'em", emblem='spadeSuit', group='poker',
    title="Play Texas Hold'em With Friends Free | Casino Floor Live!",
    description="No-limit Texas Hold'em cash games against your friends on iPhone, iPad, Android and Vision Pro. Nine-handed down to heads-up. Free, virtual chips.",
    h1="Texas Hold'em with friends",
    lede=["No-limit Hold'em against the people you know, not a lobby of strangers. Pick a table in the Poker Room, from nine-handed down to heads-up, buy in and play your friends for their whole stack — on iPhone, iPad, Android and Apple Vision Pro at the same table."],
    badges=[('No-limit', 'cash games'), ('9 to 2', 'seats'), ('100 BB', 'buy-ins')],
    summary="Player-against-player <strong>no-limit</strong> cash games in the Poker Room, from <strong>nine-handed</strong> down to <strong>heads-up</strong>, plus THE BIG GAME at $10/$20.",
    rules_intro=["Player-against-player <strong>no-limit</strong> Hold'em at table stakes: you can move all in at any point, and nobody can bet more than they have in front of them. Sit down and your buy-in leaves your bankroll; stand up and your stack goes back into it."],
    rules=[
        "<strong>NINE-HANDED</strong>: $1 / $2 blinds, $200 buy-in.",
        "<strong>SIX-MAX</strong>: $2 / $4 blinds, $400 buy-in.",
        "<strong>FOUR-HANDED</strong>: $3 / $6 blinds, $600 buy-in.",
        "<strong>HEADS-UP</strong>: $1 / $2 blinds, $200 buy-in. Every cash table buys in for <strong>100 big blinds</strong>.",
        "<strong>THE BIG GAME</strong>: $10 / $20 blinds, $600 buy-in, six seats.",
        "VIP members have a six-seat table on THE HIGH ROLLER at <strong>$25 / $50 with a $2,000 buy-in</strong>.",
        "You have <strong>20 seconds</strong> to act.",
    ],
    friends=[
        "The Poker Room is a storey of the tower of its own, up the escalators from the Grand Floor. Ask at THE DESK to find a table: it lists every game with its blinds and the seats still open, and picking one sits you down.",
        "The house's regulars keep the tables going, and they always leave a chair open. Nothing is dealt until a real player sits, so bring your friends and fill the table yourselves. Chat runs live while the hand plays out.",
        "Want a bigger night? <a href=\"/games/poker-tournaments\">Start a poker tournament</a> and everyone in the room gets the chance to join.",
    ],
    faq=[
        ("Can I play Texas Hold'em against my friends?",
         "Yes. Every cash table is player against player. Open a room, send the code, and sit at the same table in the Poker Room. Up to nine can play at the nine-handed table."),
        ("What are the blinds?",
         "$1/$2 at the nine-handed and heads-up tables, $2/$4 six-max, $3/$6 four-handed and $10/$20 at THE BIG GAME. Every cash table buys in for 100 big blinds except THE BIG GAME, which buys in for $600."),
    ],
    related=['poker-tournaments', 'ultimate-texas-holdem', 'three-card-poker', 'pai-gow-poker'],
    cta='Take a seat',
)

game(
    slug='poker-tournaments', name='Poker Tournaments', tile='Tournaments', emblem='rosette', group='poker',
    title='Start a Poker Tournament With Friends | Casino Floor Live!',
    description='Start a no-limit Hold\'em tournament and everyone in your room can join: Sit & Go, Shootout or a 90-player Main Event. Free, virtual chips only.',
    h1='Poker tournaments anyone can start',
    lede=["There's no schedule to wait for. Any player can start a tournament from the Poker Room: pick the size and the stakes, pay the buy-in, and a 90-second countdown begins. Everyone else in your room gets the chance to join, and the house's regulars fill the empty seats."],
    badges=[('9, 27 or 90', 'players'), ('90 s', 'to register'), ('No-limit', "Hold'em")],
    summary="<strong>Sit &amp; Go</strong>, <strong>Shootout</strong> or a 90-player <strong>Main Event</strong>, no-limit Hold'em, started by any player with a 90-second countdown.",
    rules_intro=["Every tournament is <strong>no-limit Hold'em</strong> played as a shootout: you play your table down to its winners, and they move on to the next round on fresh stacks. Tables never break or rebalance mid-round."],
    rules=[
        "<strong>SIT &amp; GO</strong>: <strong>9 players</strong> at one table. Pays three places: 50%, 30% and 20% of the pool.",
        "<strong>SHOOTOUT</strong>: <strong>27 players</strong> at three tables of nine. The top three at each table go to a nine-seat final. Pays five places: 40%, 25%, 16%, 11% and 8%.",
        "<strong>MAIN EVENT</strong>: <strong>90 players</strong> at fifteen six-max tables. Each table's winner goes to one of three tables of five, and the top three from each make the nine-seat final. Pays nine places, from 30% for first down to 4% for ninth.",
        "Stakes start at <strong>$1/$2, $2/$4 or $3/$6</strong>, with a buy-in of 100 big blinds ($200, $400 or $600). Your starting stack is your buy-in, and the prize pool is every buy-in in the field.",
        "Blinds go up on a clock: levels last 2½ minutes in a Sit &amp; Go and at every final table, and 2 minutes in the early rounds of the bigger events (1½ in the Main Event's second round). You have <strong>15 seconds</strong> to act; step away and you're still dealt in and blinded.",
        "Unregister any time until 10 seconds before the start and your buy-in comes back. Leave a running tournament and you take the place you're in, and its prize.",
        "One tournament at a time, and you need the buy-in in your bankroll.",
    ],
    friends=[
        "Start one and every player in your room gets a <strong>JOIN</strong> notice. During the countdown the house's regulars take any seat your friends don't, so a Sit &amp; Go starts on time with three of you or with nine.",
        "Seats in the first round are drawn at random, so you and your friends meet across the felt by luck or by going deep. Real players are paid their prizes; the regulars aren't.",
        "Start one at THE DESK in the Poker Room, or from the GAMES menu anywhere in the tower.",
    ],
    friends_h='Playing them with friends',
    faq=[
        ("How do I start a poker tournament?",
         "At THE DESK in the Poker Room, or from the GAMES menu: pick Sit &amp; Go, Shootout or Main Event and the stakes, then pay the buy-in. Registration runs for 90 seconds, then cards go in the air."),
        ("What does a Sit &amp; Go pay?",
         "Three places, 50%, 30% and 20% of the pool. At $1/$2 that's nine $200 buy-ins: $900 for first, $540 for second and $360 for third."),
    ],
    related=['texas-holdem', 'ultimate-texas-holdem', 'three-card-poker', 'let-it-ride'],
    cta='Shuffle up and deal',
)

game(
    slug='ultimate-texas-holdem', name="Ultimate Texas Hold'em", tile="Ultimate Hold'em", emblem='diamondSuit', group='table',
    title="Ultimate Texas Hold'em, Free With Friends | Casino Floor Live!",
    description="Ultimate Texas Hold'em with the real blind and trips paytables, for up to six friends at one table. iPhone, iPad, Android and Vision Pro. Free, 18+.",
    h1="Ultimate Texas Hold'em",
    lede=["The casino's Hold'em, played against the dealer instead of each other, so the whole table can root for the same river. Up to six of you share one table, each playing your own hand against the house."],
    badges=[('4×', 'pre-flop raise'), ('500 to 1', 'royal on the blind'), ('6', 'seats')],
    summary="The house version, played against the dealer: Ante and Blind, then one Play bet, <strong>4×</strong> before the flop down to <strong>1×</strong> at the river.",
    rules_intro=["Post an Ante and a matching Blind, then choose exactly once when to make your Play bet — the earlier you commit, the bigger it can be."],
    rules=[
        "<strong>Play 4× or 3× your ante</strong> before the flop, <strong>2×</strong> after the flop, or <strong>1×</strong> at the river.",
        "Folding is a river-only option and gives up the ante, the blind and any side bets.",
        "The <strong>dealer needs a pair to open</strong>. Without one your ante pushes, and the Play bet still pays.",
        "The Play bet pays even money when you beat the dealer; ties push.",
        "<strong>Blind paytable</strong>, paid only on a winning hand: royal flush 500 to 1, straight flush 50 to 1, four of a kind 10 to 1, full house 3 to 1, flush 3 to 2, straight 1 to 1. Anything less pushes.",
        "<strong>Trips side bet</strong> pays on your own hand whether or not you beat the dealer: royal 50 to 1, straight flush 40 to 1, four of a kind 30 to 1, full house 8 to 1, flush 6 to 1, straight 5 to 1, trips 3 to 1.",
        "A <strong>$1 Lucky button</strong> pays fixed amounts on your hole cards and the flop: royal $500, straight flush $250, four of a kind $100, full house $40, flush $30, straight $20, trips $9.",
        "Ante limits: <strong>$10 to $200</strong> on the Grand Floor, <strong>$100 to $2,000</strong> in THE SALON, and <strong>$10 to $10,000</strong> for VIP members on THE HIGH ROLLER.",
    ],
    friends=[
        "One table, six seats, one dealer: you and your friends each play your own hand against the same board. The Grand Floor's table can be reached from THE CARD ROOM, THE PIT and the Poker Room's house games.",
    ],
    faq=[
        ("When should I make the 4× bet?",
         "The usual advice is to raise 4× before the flop with any ace, any pair but deuces, and any suited king. If you check, you get a second chance at 2× after the flop and a last one at 1× on the river."),
    ],
    related=['texas-holdem', 'three-card-poker', 'blackjack', 'baccarat'],
)

game(
    slug='pai-gow-poker', name='Pai Gow Poker', tile='Pai Gow', emblem='luckyCat', group='poker',
    title='Play Pai Gow Poker Free Online | Casino Floor Live!',
    description='Pai gow poker with a joker, the house way and a 5% commission, dealt in the Poker Room\'s card pit. iPhone, iPad, Android and Vision Pro. Free, 18+.',
    h1='Pai Gow Poker',
    lede=["Seven cards, two hands, and a game that pushes more often than it doesn't: the slow, sociable table of the card pit. Set your own hands or let the house way set them for you."],
    badges=[('7', 'cards'), ('1 joker', 'in the deck'), ('$10–$500', 'a hand')],
    summary="Seven cards, a five-card high hand and a two-card low hand against the dealer's, from a 53-card deck with a joker.",
    rules_intro=["Played against the dealer, who banks, with 52 cards and a <strong>joker</strong>. You're dealt seven and set them into a <strong>five-card high hand</strong> and a <strong>two-card low hand</strong>. The high hand must outrank the low one; the game won't let you foul."],
    rules=[
        "<strong>Win both hands</strong> and you're paid even money, less a <strong>5% commission</strong> (rounded to the dollar, at least $1).",
        "<strong>Win one, lose one</strong> and it's a push.",
        "<strong>Lose both</strong> and you lose the bet. A tied hand (a copy) goes to the dealer.",
        "The <strong>joker</strong> plays as an ace, or completes a straight, a flush or a straight flush. In the low hand it's an ace.",
        "Five aces beats a royal flush, and A-2-3-4-5 is the second-best straight.",
        "The dealer always sets by the <strong>house way</strong>, and you can ask the house way to set yours.",
        "Limits: <strong>$10 to $500</strong> a hand. No side bet.",
    ],
    friends=[
        "Pai gow is dealt in THE CARD PIT of the Poker Room, beside three card poker and let it ride. Each of you plays your own hand against the dealer at your own table, so friends play side by side rather than at one shared table.",
    ],
    friends_h='Where to find it',
    faq=[
        ("What is the house way in pai gow poker?",
         "It's the fixed set of rules the dealer uses to split seven cards into a high and a low hand. In Casino Floor Live! you can tap to have the house way set your hand too, which is how most new players start."),
    ],
    related=['three-card-poker', 'let-it-ride', 'baccarat', 'texas-holdem'],
)

game(
    slug='three-card-poker', name='Three Card Poker', tile='Three Card', emblem='chipCoin', group='poker',
    title='Play Three Card Poker Free Online | Casino Floor Live!',
    description='Three card poker with Ante, Play and Pair Plus, the real ante bonus and paytables. iPhone, iPad, Android and Vision Pro. Free, virtual chips only.',
    h1='Three Card Poker',
    lede=["The quickest poker in the building: three cards each, one decision, and a Pair Plus bet that pays even when you fold. Dealt in the Poker Room's card pit."],
    badges=[('Q-6-4', 'to play'), ('40 to 1', 'Pair Plus'), ('$10–$250', 'a spot')],
    summary="Ante, then Play or Fold against the dealer's three cards, with an <strong>Ante Bonus</strong> and a <strong>Pair Plus</strong> side bet that pays even if you fold.",
    rules_intro=["Post an <strong>Ante</strong> and, if you like, a <strong>Pair Plus</strong> bet. Look at your three cards, then <strong>Play</strong> (a bet equal to your ante) or <strong>Fold</strong>. Hands rank straight flush, three of a kind, straight, flush, pair, high card."],
    rules=[
        "The dealer <strong>qualifies with queen-high</strong> or better.",
        "If the dealer doesn't qualify, your ante pays even money and your Play bet pushes.",
        "If the dealer qualifies, the better hand wins the Ante and the Play at even money. Ties push.",
        "<strong>Ante Bonus</strong>, paid on any hand you play, win or lose: straight 1 to 1, three of a kind 4 to 1, straight flush 5 to 1.",
        "<strong>Pair Plus</strong> pays on your own hand, even when you fold: pair 1 to 1, flush 3 to 1, straight 6 to 1, three of a kind 30 to 1, straight flush 40 to 1.",
        "The table tells you the classic strategy: play <strong>Q-6-4 or better</strong>, fold the rest.",
        "Limits: <strong>$10 to $250</strong> on each spot.",
    ],
    friends=[
        "Three card poker is dealt in THE CARD PIT of the Poker Room, beside pai gow and let it ride. Each of you plays your own hand against the dealer at your own table, so friends play side by side rather than at one shared table.",
    ],
    friends_h='Where to find it',
    faq=[
        ("What hand should I play in three card poker?",
         "Play queen-six-four or better and fold anything worse. It's the strategy the table itself suggests, and it's the one that loses least over time."),
    ],
    related=['let-it-ride', 'pai-gow-poker', 'ultimate-texas-holdem', 'video-poker'],
)

game(
    slug='let-it-ride', name='Let It Ride', tile='Let It Ride', emblem='betSlip', group='poker',
    title='Play Let It Ride Poker Free Online | Casino Floor Live!',
    description='Let It Ride with the real paytable: three bets, pull two back, a royal pays 1,000 to 1. iPhone, iPad, Android and Vision Pro. Free, virtual chips only.',
    h1='Let It Ride',
    lede=["The poker game with no dealer hand to beat: just your three cards, two shared ones, and the chance to take two of your three bets back. Dealt in the Poker Room's card pit."],
    badges=[('3', 'bets'), ('1,000 to 1', 'royal flush'), ('$5–$100', 'a bet')],
    summary="Three equal bets, three cards and two shared cards; pull back two of the bets as the hand goes, and get paid on the hand you make. A royal pays <strong>1,000 to 1</strong>.",
    rules_intro=["Make three equal bets — <strong>1</strong>, <strong>2</strong> and <strong>$</strong> — and you're dealt three cards, with two shared cards face down. There's no dealer's hand to beat: you're paid on the five-card hand you make."],
    rules=[
        "After seeing your three cards, <strong>pull back bet 1</strong> or let it ride.",
        "After the first shared card turns, <strong>pull back bet 2</strong> or let it ride. The <strong>$</strong> bet always rides.",
        "Every bet still riding is paid on the final hand: tens or better 1 to 1, two pair 2 to 1, three of a kind 3 to 1, straight 5 to 1, flush 8 to 1, full house 11 to 1, four of a kind 50 to 1, straight flush 200 to 1, <strong>royal flush 1,000 to 1</strong>.",
        "Anything less than a pair of tens loses every bet still riding.",
        "Limits: <strong>$5 to $100</strong> a bet, so <strong>$15 to $300</strong> a hand. No side bet.",
    ],
    friends=[
        "Let it ride is dealt in THE CARD PIT of the Poker Room, beside pai gow and three card poker. Each of you plays your own hand at your own table, so friends play side by side rather than at one shared table.",
    ],
    friends_h='Where to find it',
    faq=[
        ("When should I let it ride?",
         "The simple version: let bet 1 ride on three cards that already pay (a pair of tens or better), three of a kind, or three cards to a royal flush, and pull it back otherwise. On bet 2, let it ride on a paying hand or four to a flush."),
    ],
    related=['three-card-poker', 'pai-gow-poker', 'video-poker', 'texas-holdem'],
)


# ---------------------------------------------------------------- table games

game(
    slug='blackjack', name='Blackjack', tile='Blackjack', emblem='aceCard', group='table',
    title='Play Blackjack With Friends Free | Casino Floor Live!',
    description='Multiplayer blackjack with your friends at one table: six-deck shoe, 3 to 2 naturals, dealer stands on soft 17. iPhone, iPad, Android, Vision Pro. Free.',
    h1='Blackjack with friends',
    lede=["Pull up six chairs and play the same shoe together. Casino Floor Live! deals blackjack by the real rules at a real table's pace, with your friends in the seats beside you — on iPhone, iPad, Android and Apple Vision Pro at the same table."],
    badges=[('3 to 2', 'blackjack'), ('6', 'seats'), ('$25–$500', 'a hand')],
    shot={'full': 'screens/games/blackjack.webp?v=20261213', 'small': 'screens/games/blackjack-s.webp?v=20261213', 'alt': 'Blackjack in Casino Floor Live!: the dealer busts and the hand wins.'},
    summary="Six-deck shoe, six seats, <strong>3 to 2</strong> naturals, and a dealer who <strong>stands on all 17s</strong>. Double after splits; re-split up to four hands.",
    rules_intro=["A <strong>six-deck shoe</strong>, dealt for up to six players at a seat apiece. A natural pays <strong>3 to 2</strong>. The dealer <strong>stands on all 17s, soft 17 included</strong>, and the shoe reshuffles when a quarter of it is left rather than after every hand."],
    rules=[
        "<strong>Double down</strong> on any opening two cards, including after a split.",
        "<strong>Split</strong> any two cards of equal value, so a king and a ten can be split, and <strong>re-split up to four hands</strong>. Split aces get one card each and can't be split again, and a 21 after a split isn't a blackjack.",
        "The dealer doesn't peek: against a dealer blackjack, doubles and splits are lost in full.",
        "<strong>No insurance and no surrender</strong> — neither is offered at these tables.",
        "Push on a tie. Bust loses immediately, whatever the dealer does afterwards.",
        "You have 20 seconds to act, then the hand stands.",
        "Limits: <strong>$25 to $500</strong> a hand on the Grand Floor, <strong>$250 to $5,000</strong> at HIGH LIMIT 21 in THE SALON, and <strong>$25 to $25,000</strong> for VIP members on THE HIGH ROLLER.",
    ],
    friends=[
        "Every blackjack table seats six, and everyone at it plays the same shoe against the same dealer, each with their own bankroll. Open a room, send the code, and sit down together. Chat runs live while the hand plays out.",
        "On the Grand Floor you'll find blackjack in THE PIT, THE 21 CLUB and THE CARD ROOM. THE SALON's HIGH LIMIT 21 wants $5,000 in your bankroll to sit, and VIP members have their own tables up on THE HIGH ROLLER.",
    ],
    faq=[
        ("Can I play blackjack with friends online for free?",
         "Yes. Open a room, send your friends the code, and sit at the same table: up to six of you on one shoe, on any mix of iPhone, iPad, Android and Apple Vision Pro."),
        ("Does the dealer hit soft 17?",
         "No. The dealer stands on every 17, soft 17 included, which is the rule that's better for the player."),
    ],
    related=['baccarat', 'ultimate-texas-holdem', 'roulette', 'craps'],
)

game(
    slug='baccarat', name='Baccarat', tile='Baccarat', emblem='heartSuit', group='table',
    title='Play Baccarat With Friends Free | Casino Floor Live!',
    description='Punto banco baccarat from an eight-deck shoe: Banker pays 19 to 20, Tie 8 to 1, pair bets 11 to 1. Six seats for friends. Free, virtual chips only.',
    h1='Baccarat',
    lede=["Punto banco, the way the big rooms deal it: one coup settles the whole layout, and the whole table watches the squeeze. Six seats, so your friends can bet the same shoe — or bet against you."],
    badges=[('19 to 20', 'Banker'), ('8 to 1', 'Tie'), ('6', 'seats')],
    summary="<strong>Punto banco</strong> from an <strong>eight-deck shoe</strong>: bet PLAYER, BANKER or TIE, with pair bets at <strong>11 to 1</strong>.",
    rules_intro=["<strong>Punto banco</strong> from an <strong>eight-deck shoe</strong>, six seats at a shared table. Bet <strong>PLAYER</strong>, <strong>BANKER</strong> or <strong>TIE</strong>, and one coup settles every bet on the layout. Once the cards are out nobody decides anything: the dealer draws by the book."],
    rules=[
        "Aces count one, tens and pictures nothing, and every other card its face. A hand is the last digit of its total, so it always reads 0 to 9.",
        "An <strong>8 or 9</strong> on the first two cards is a <strong>natural</strong>, and nobody draws. Otherwise the player's hand draws on 0 to 5 and stands on 6 or 7, and the banker's draws by the standard tableau.",
        "<strong>PLAYER</strong> pays even money. <strong>BANKER</strong> pays <strong>19 to 20</strong>: even money less the house's <strong>5% commission</strong>. Both push on a tie.",
        "<strong>TIE</strong> pays <strong>8 to 1</strong>. <strong>PLAYER PAIR</strong> and <strong>BANKER PAIR</strong> pay <strong>11 to 1</strong> when that hand's first two cards are the same rank.",
        "A results road beside the table keeps the shoe's history.",
        "Limits: <strong>$10 to $500</strong> a coup across the whole layout on the Grand Floor, and <strong>$10 to $25,000</strong> for VIP members on THE HIGH ROLLER.",
    ],
    friends=[
        "Baccarat is dealt in THE PIT on the Grand Floor. Six seats, one shoe, and every coup settles the whole table at once, so it's the easiest game in the building to play as a group. VIP members have another table up on THE HIGH ROLLER.",
    ],
    faq=[
        ("Why does Banker pay 19 to 20?",
         "The banker's hand wins slightly more often than the player's, so the house takes a 5% commission from Banker wins. That's the standard punto banco rule."),
    ],
    related=['blackjack', 'roulette', 'pai-gow-poker', 'craps'],
)

game(
    slug='roulette', name='Roulette', tile='Roulette', emblem='rouletteWheel', group='table',
    title='Play Roulette With Friends Free Online | Casino Floor Live!',
    description='American double-zero roulette with every bet and the real payouts, at a table you share with friends. iPhone, iPad, Android and Vision Pro. Free.',
    h1='Roulette',
    lede=["One wheel, one ball, and everyone at the rail shouting at it. Casino Floor Live! spins an American double-zero wheel with the full layout, for you and your friends at one table."],
    badges=[('35 to 1', 'straight up'), ('38', 'pockets'), ('$5–$1,000', 'a spin')],
    shot={'full': 'screens/games/roulette.webp?v=20261213', 'small': 'screens/games/roulette-s.webp?v=20261213', 'alt': 'Roulette in Casino Floor Live!: the wheel landing on 16 red.'},
    summary="An <strong>American double-zero wheel</strong> with every inside and outside bet, straight up at <strong>35 to 1</strong>.",
    rules_intro=["An <strong>American double-zero wheel</strong> — 38 pockets, numbered 1 through 36 plus 0 and 00, in the real American pocket order. Green pockets lose every outside bet; there's no en prison or la partage."],
    rules=[
        "<strong>Straight up</strong> 35 to 1 · <strong>Split</strong> 17 to 1 · <strong>Street</strong> 11 to 1 · <strong>Corner</strong> 8 to 1",
        "<strong>Top line</strong> (0-00-1-2-3) 6 to 1 · <strong>Six line</strong> 5 to 1",
        "<strong>Dozen</strong> and <strong>column</strong> 2 to 1",
        "<strong>Red, black, even, odd, 1–18, 19–36</strong> all pay even money",
        "Winning chips stay on the layout for the next spin, and a board keeps the last 20 numbers.",
        "Limits across the whole board: <strong>$5 to $1,000</strong> on the Grand Floor, <strong>$50 to $10,000</strong> in THE SALON, and <strong>$5 to $50,000</strong> for VIP members on THE HIGH ROLLER.",
    ],
    friends=[
        "Everyone at the table bets the same spin. When the whole rail is ready, the wheel goes early. Find roulette in THE PIT and THE WHEELHOUSE on the Grand Floor, in THE SALON, and on THE HIGH ROLLER for VIP members.",
    ],
    faq=[
        ("Is it American or European roulette?",
         "American: a double-zero wheel with 38 pockets. Both green pockets lose outside bets, and the top line (0, 00, 1, 2, 3) pays 6 to 1."),
    ],
    related=['craps', 'blackjack', 'dice', 'baccarat'],
)

game(
    slug='craps', name='Craps', tile='Craps', emblem='dicePair', group='table',
    title='Play Craps With Friends Free Online | Casino Floor Live!',
    description='Full-layout craps with a live shooter, 3× odds, place, buy, lay, hardways and props. Your friends at the rail. iPhone, iPad, Android, Vision Pro. Free.',
    h1='Craps with friends',
    lede=["The loudest table in any casino, with your friends at the rail. A full layout, a live shooter, and the dice passing round the table on a seven-out, exactly as they would in Las Vegas."],
    badges=[('3×', 'free odds'), ('Live', 'shooter'), ('$10–$500', 'a spot')],
    shot={'full': 'screens/games/craps.webp?v=20261213', 'small': 'screens/games/craps-s.webp?v=20261213', 'alt': 'Craps in Casino Floor Live!: the table with the point on five.'},
    summary="A full layout with a <strong>live shooter</strong>: pass and come, <strong>3× odds</strong>, place, buy and lay, hardways and one-roll props.",
    rules_intro=["A full layout with a live shooter — the dice pass to the next player on a seven-out, exactly as they would at a real table. Everybody at the rail is betting on the same roll."],
    rules=[
        "<strong>Pass and Don't Pass</strong> pay even money. On Don't Pass, <strong>12 is barred</strong> — the bet pushes rather than losing.",
        "<strong>Come and Don't Come</strong> travel to their own number the same way.",
        "<strong>Free odds at true odds</strong>, up to <strong>3× your flat bet</strong>: 2 to 1 on the 4 and 10, 3 to 2 on the 5 and 9, 6 to 5 on the 6 and 8.",
        "<strong>Place bets</strong>: 9 to 5 on the 4 and 10, 7 to 5 on the 5 and 9, 7 to 6 on the 6 and 8. Off on the come-out, and they stay up after a win.",
        "<strong>Buy and Lay</strong> at true odds, less the standard <strong>5% vig</strong>.",
        "<strong>Hardways</strong>: 9 to 1 on the hard 6 and 8, 7 to 1 on the hard 4 and 10. They stay up after a win.",
        "<strong>Field</strong> pays even money, with the <strong>2 and the 12 both paying double</strong>.",
        "<strong>One-roll props</strong>: Any Seven 4 to 1, Any Craps 7 to 1, Aces and Boxcars 30 to 1, Ace-Deuce and Yo 15 to 1, plus C&amp;E and the Horn.",
        "Limits: <strong>$10 to $500</strong> per spot on the Grand Floor, and <strong>$10 to $25,000</strong> for VIP members on THE HIGH ROLLER.",
    ],
    friends=[
        "Craps is the game that's better in a crowd. Six of you at the rail, one shooter, and when the dice come round to you, everyone's riding on your roll. The table is in THE PIT on the Grand Floor; VIP members have another on THE HIGH ROLLER.",
    ],
    faq=[
        ("Do I have to be the shooter?",
         "The dice pass round the table on a seven-out, so everyone gets a turn. You can bet every roll whoever's throwing."),
    ],
    related=['dice', 'roulette', 'blackjack', 'horse-racing'],
)

game(
    slug='dice', name='Dice', tile='Dice', emblem='jackpotBurst', group='table',
    title='Over/Under 7 Dice Game With Friends | Casino Floor Live!',
    description='Over/Under 7: two dice, three spots, one shared throw for the whole table. Lucky 7 pays 4 to 1. iPhone, iPad, Android and Vision Pro. Free, 18+.',
    h1='Dice: Over/Under 7',
    lede=["The simplest bet in the building. Two dice, three spots, and one throw that settles the whole table at once. Under, over, or the lucky seven."],
    badges=[('4 to 1', 'Lucky 7'), ('3', 'spots'), ('$10–$500', 'a spot')],
    summary="<strong>Over/Under 7</strong>: two dice, three spots, one shared throw. Under or over pays even money; <strong>Lucky 7</strong> pays 4 to 1.",
    rules_intro=["<strong>Over/Under 7.</strong> Two dice, three spots on the layout, one shared throw settling the whole table at once."],
    rules=[
        "<strong>Under 7</strong> (a total of 2 to 6) pays even money.",
        "<strong>Lucky 7</strong> (exactly seven) pays <strong>4 to 1</strong>.",
        "<strong>Over 7</strong> (a total of 8 to 12) pays even money.",
        "Limits on each spot: <strong>$10 to $500</strong> on the Grand Floor, <strong>$100 to $5,000</strong> at HIGH DICE in THE SALON, and <strong>$10 to $25,000</strong> for VIP members on THE HIGH ROLLER.",
    ],
    friends=[
        "One throw settles everyone, so the whole table wins and loses together. Find it in THE CONCOURSE on the Grand Floor, at HIGH DICE in THE SALON, and on THE HIGH ROLLER for VIP members.",
    ],
    faq=[
        ("What are the odds of rolling a seven?",
         "Six of the 36 ways two dice can land make seven, so one throw in six. Lucky 7 pays 4 to 1; a fair price would be 5 to 1."),
    ],
    related=['craps', 'roulette', 'horse-racing', 'plinko'],
)

game(
    slug='horse-racing', name='Horse Racing', tile='Horse Racing', emblem='racehorse', group='table',
    title='Bet Horse Racing With Friends Free | Casino Floor Live!',
    description='A six-horse field, morning-line odds from 2 to 1 to 12 to 1, and win, place and show tickets. Bet the same race as your friends. Free, virtual chips.',
    h1='Horse racing',
    lede=["Six horses, one race, and everyone at the book screaming at the same screen. Pick a horse, take a ticket, and watch it run with your friends."],
    badges=[('6', 'horses'), ('12 to 1', 'long shot'), ('Win · Place · Show', '')],
    summary="A <strong>six-horse field</strong> with morning-line odds from <strong>2 to 1 to 12 to 1</strong>, and win, place and show tickets.",
    rules_intro=["A <strong>six-horse field</strong> — Thunderbolt, Lucky Star, Midnight, Comet, Sir Gallop and Dark Horse. Every card deals out the same six prices, shuffled: there's always one 2 to 1 and always one 12 to 1, and the only question is which name is wearing them today."],
    rules=[
        "<strong>Win</strong> pays the horse's posted odds, from 2 to 1 up to 12 to 1.",
        "<strong>Place</strong> (first or second) and <strong>Show</strong> (first, second or third) are priced from the morning line: at 2 to 1, place 5 to 8 and show 1 to 5; at 3 to 1, 1 to 1 and 3 to 8; at 4 to 1, 13 to 9 and 3 to 5; at 6 to 1, 23 to 10 and 1 to 1; at 8 to 1, 19 to 6 and 3 to 2; at 12 to 1, 49 to 10 and 5 to 2.",
        "A horse's real chance of winning is set from its price, so the long shot genuinely is one.",
        "One ticket per player per race.",
        "Limits: <strong>$10 to $500</strong> on the Grand Floor, and <strong>$10 to $25,000</strong> for VIP members on THE HIGH ROLLER.",
    ],
    friends=[
        "Everyone at the book bets the same race and watches it run together. THE DERBY on the Grand Floor has two books. Up on THE HIGH ROLLER, VIP members bet THE SEAHORSE DERBY, where the field is seahorses.",
    ],
    faq=[
        ("Is the favourite more likely to win?",
         "Yes. Each horse's chance is set from its price: the 2 to 1 favourite wins about a third of the time, and the 12 to 1 long shot about one race in thirteen."),
    ],
    related=['dice', 'craps', 'roulette', 'coin-pusher'],
)

# ---------------------------------------------------------------- machines

game(
    slug='slots', name='Slots', tile='Slots', emblem='slotMachine', group='machine',
    title='Free Slot Machines With Bonus Games | Casino Floor Live!',
    description='Eight slot machines, five reels, 25 paylines, and a bonus game of its own on every one. iPhone, iPad, Android and Vision Pro. Free, virtual chips only.',
    h1='Slot machines',
    lede=["Eight slot machines, each with a bonus round of its own: crack dragon eggs, dive for pearls, race for pink slips or ride a tractor beam to the mothership. Real weighted reels, and the paytables printed right here."],
    badges=[('8', 'machines'), ('25', 'paylines'), ('1,000×', 'top line win')],
    shot={'full': 'screens/games/slots.webp?v=20261213', 'small': 'screens/games/slots-s.webp?v=20261213', 'alt': 'The Lucky 7s slot machine in Casino Floor Live! paying a big win.', 'caption': 'Lucky 7s'},
    summary="Eight themes, <strong>five reels</strong>, <strong>five rows</strong>, <strong>25 paylines</strong>, and a bonus game of its own on every machine.",
    rules_intro=["Eight themes — <strong>Lucky 7s</strong>, <strong>Dragon's Hoard</strong>, <strong>Neptune's Gold</strong>, <strong>King's Ransom</strong>, <strong>Gold Rush</strong>, <strong>Grand Slam</strong>, <strong>Nitro Nights</strong> and <strong>Cosmic Cash</strong> — all spinning one set of real weighted reels. Five reels, <strong>five rows</strong>, <strong>25 paylines</strong>, and 32 physical stops per reel rather than a random number dressed up as a spin."],
    rules=[
        "<strong>Top line win: five wilds pays 1,000× the line bet.</strong> At the Grand Floor's top chip that's $40,000.",
        "The machine's four jackpots are the top line wins at your line bet: <strong>MINI</strong> is five stars at 100×, <strong>MINOR</strong> five sevens at 150×, <strong>MAJOR</strong> five diamonds at 300× and <strong>GRAND</strong> five wilds at 1,000×. They're fixed pays, not a progressive jackpot.",
        "<strong>Scatters pay anywhere</strong>, multiplying your total bet: 1× for three, 10× for four, 50× for five.",
        "<strong>Free spins</strong>: three, four or five scatters also award <strong>4, 7 or 11 spins</strong> at the bet that won them, and scatters during free spins add more. Free spins don't open the bonus.",
        "<strong>Bonus games</strong>, each theme its own: land the bonus symbol on reels one, three and five on a paid spin. Every bonus pays in multiples of your total bet.",
        "<strong>Lucky 7s</strong>, the Vault Bonus: pick three of nine safe doors, each hiding 1× to 10×.",
        "<strong>Dragon's Hoard</strong>: crack eggs and keep every treasure, 1× to 10×, until a dragon hatches. Two of the eleven eggs hold one.",
        "<strong>Neptune's Gold</strong>, the Pearl Dive: pick an oyster on each of five ledges, one deeper than the last. A pearl banks and takes you down; an eel ends the dive on what you've banked. Clear the fifth ledge and Neptune's chest adds 26×.",
        "<strong>King's Ransom</strong>, the Royal Wheel: spin the silver rim for 3× to 10×. A crown moves you in to the gold ring, 10× to 35×, and another to the jewelled heart, 30× to 100×.",
        "<strong>Gold Rush</strong>, the Mother Lode: a hold and spin. Every nugget that strikes, from 1× up to a 10× gold bar, sticks and relights the three lanterns; each blank respin snuffs one, and the last one out ends it.",
        "<strong>Grand Slam</strong>, the Home Run Derby: swing until the third out. Every home run pays 1× to 10×, by how far it flies.",
        "<strong>Nitro Nights</strong>, Pink Slips: pick one of four cars and race it. First pays 24×, second 12×, third 8× and fourth 4×.",
        "<strong>Cosmic Cash</strong>, the Tractor Beam: start on 12×, then cash out or ride the beam up a rung at a time, through 15×, 20×, 30×, 50× and 100× to the 200× mothership. If it gives out on the way up, the round pays nothing.",
        "Bet $1 to $40 a line on the Grand Floor, on up to 25 lines: $25 to $1,000 a spin.",
    ],
    friends=[
        "On the Grand Floor: Lucky 7s, Dragon's Hoard and Neptune's Gold in THE ARCADE, more Lucky 7s in THE SEVENS, Cosmic Cash in THE ROTUNDA, Gold Rush in THE CONCOURSE, and King's Ransom, Grand Slam and Nitro Nights in THE MIDWAY. THE SALON has high-limit Lucky 7s, and VIP members have all eight in THE GALLERY up on THE HIGH ROLLER.",
        "Each machine plays for one, but every bank has several cabinets, so you and your friends can sit side by side and play at once.",
    ],
    friends_h='Where to find them',
    faq=[
        ("Are the slots rigged to keep me playing?",
         "No. The reels are real weighted strips of 32 stops, the same for everyone, and nothing changes with how long you've played. Since chips can't be bought, there's no reason to tilt anything."),
        ("Is there a progressive jackpot?",
         "No. The four jackpots, MINI, MINOR, MAJOR and GRAND, are fixed pays of 100×, 150×, 300× and 1,000× your line bet."),
    ],
    related=['video-poker', 'plinko', 'mines', 'coin-pusher'],
    cta='Take a spin',
)

game(
    slug='video-poker', name='Video Poker', tile='Video Poker', emblem='joker', group='machine',
    title='Free Video Poker: Jacks or Better & More | Casino Floor Live!',
    description='Jacks or Better 9/6, Bonus, Double Bonus, Double Double Bonus and Deuces Wild with real paytables, up to five hands at once. Free, virtual chips.',
    h1='Video poker',
    lede=["Five games on every machine, each on a full-pay table real casinos run, and up to five hands at once. Hold your cards and the draw carries into every hand."],
    badges=[('5', 'games'), ('9/6', 'Jacks or Better'), ('5', 'hands at once')],
    summary="<strong>Jacks or Better</strong>, <strong>Bonus</strong>, <strong>Double Bonus</strong>, <strong>Double Double Bonus</strong> and <strong>Deuces Wild</strong>, up to five hands a deal.",
    rules_intro=["Five games on every machine — <strong>Jacks or Better</strong>, <strong>Bonus Poker</strong>, <strong>Double Bonus</strong>, <strong>Double Double Bonus</strong> and <strong>Deuces Wild</strong> — each on a paytable real casinos run. Play up to <strong>five hands at once</strong>: one hand is dealt, the cards you hold carry into every hand, and each hand draws from its own deck."],
    rules=[
        "Every pay is for 1, so it includes your stake. Royal flush <strong>250 for 1</strong>, rising to <strong>800 for 1 with max bet riding</strong>: the top chip, $100 a hand on the Grand Floor, however many hands you play.",
        "<strong>Jacks or Better</strong>, the 9/6 table: straight flush 50 · four of a kind 25 · full house 9 · flush 6 · straight 4 · trips 3 · two pair 2 · jacks or better 1.",
        "<strong>Bonus Poker</strong>: four aces 80 · four 2s, 3s or 4s 40 · four 5s through kings 25 · full house 8 · flush 5. The rest pays as Jacks or Better.",
        "<strong>Double Bonus</strong>: four aces 160 · four 2s, 3s or 4s 80 · four 5s through kings 50 · full house 9 · flush 7 · straight 5 · two pair 1. The rest pays as Jacks or Better.",
        "<strong>Double Double Bonus</strong>: four aces with a 2, 3 or 4 beside them 400 · four 2s, 3s or 4s with an ace, 2, 3 or 4 beside them 160 · four aces 160 · four 2s, 3s or 4s 80 · four 5s through kings 50 · two pair 1. The rest pays as Jacks or Better.",
        "<strong>Deuces Wild</strong>: every 2 is wild, and the table starts at trips. Natural royal 250, or 800 with max bet riding · four deuces 200 · wild royal 25 · five of a kind 16 · straight flush 10 · four of a kind 4 · full house 4 · flush 3 · straight 2 · trips 1.",
        "A hand that pays 1 for 1 returns your stake — jacks or better, two pair on Double Bonus and Double Double Bonus, trips on Deuces Wild. It keeps you alive; it isn't a win.",
        "Limits: <strong>$5 to $100</strong> a hand on the Grand Floor, up to <strong>$500</strong> a deal across five hands.",
    ],
    friends=[
        "Video poker machines stand in GIZMO ALLEY and THE PIANO BAR on the Grand Floor, in THE SALON, among the Poker Room's house games, and all over THE HIGH ROLLER for VIP members. Every machine plays all five games, and there are always two or three side by side.",
    ],
    friends_h='Where to find it',
    faq=[
        ("What does 9/6 Jacks or Better mean?",
         "A full house pays 9 and a flush pays 6, for 1. It's the full-pay table, the best version of Jacks or Better a casino deals, and it's the one on every machine here."),
    ],
    related=['three-card-poker', 'slots', 'let-it-ride', 'mines'],
)

game(
    slug='plinko', name='Plinko', tile='Plinko', emblem='chipBurst', group='machine',
    title='Play Plinko Free With Real Multipliers | Casino Floor Live!',
    description='Drop up to ten balls down 12 rows of pegs, with Safe, Classic and Wild boards paying up to 130×. iPhone, iPad, Android and Vision Pro. Free, 18+.',
    h1='Plinko',
    lede=["Drop a ball, watch it bounce, and hope it finds an edge. Four plinko machines on the floor, three risk levels, and up to ten balls in the air at once."],
    badges=[('130×', 'on Wild'), ('12', 'rows of pegs'), ('10', 'balls at once')],
    shot={'full': 'screens/games/plinko.webp?v=20261213', 'small': 'screens/games/plinko-s.webp?v=20261213', 'alt': 'Plinko in Casino Floor Live!: balls dropping into the edge buckets.'},
    summary="Up to <strong>ten balls at once</strong> down <strong>12 rows of pegs</strong> into 13 buckets, on Safe, Classic or Wild boards paying up to <strong>130×</strong>.",
    rules_intro=["Four machines, each with its own look and sound: <strong>Plinko</strong>, <strong>Candy Drop</strong>, <strong>Starfall</strong> and <strong>Disco Drop</strong>. All four pay the same. Drop up to <strong>ten balls at once</strong> down <strong>12 rows of pegs</strong> into 13 buckets. Every peg is a genuine coin flip, so the middle buckets are where most balls land — and they're the ones that pay least."],
    rules=[
        "<strong>Safe</strong>: ×10 at the edges, then ×4, ×2, ×1.3, ×1 and ×0.8, down to ×0.5 in the middle.",
        "<strong>Classic</strong>: ×25 at the edges, then ×10, ×4, ×1.8, ×0.9 and ×0.5, down to ×0.4 in the middle.",
        "<strong>Wild</strong>: <strong>×130 at the edges</strong>, then ×30, ×7, ×2.2, ×0.5 and ×0.2, and the centre bucket pays nothing at all.",
        "Bet $5 to $200 a ball on the Grand Floor.",
    ],
    friends=[
        "Plinko and Candy Drop stand in GIZMO ALLEY on the Grand Floor, Starfall in THE SALON, and Disco Drop up on THE HIGH ROLLER for VIP members. Each machine plays for one; grab the one next to your friend.",
    ],
    friends_h='Where to find it',
    faq=[
        ("Which plinko board should I play?",
         "Safe pays something on almost every ball. Wild pays 130× at the edges but nothing in the middle, where most balls land. Classic sits between them."),
    ],
    related=['mines', 'slots', 'coin-pusher', 'pinball'],
)

game(
    slug='mines', name='Mines', tile='Mines', emblem='vaultDoor', group='machine',
    title='Play Mines Free: Cash Out Before a Mine | Casino Floor Live!',
    description='A 5×5 grid with 10 or 15 mines: every find raises the multiplier, cash out any time, up to 2,500×. iPhone, iPad, Android and Vision Pro. Free, 18+.',
    h1='Mines',
    lede=["Twenty-five tiles, and somewhere under them the mines. Every find you turn over raises your multiplier. Cash out, or push your luck one more tile."],
    badges=[('2,500×', 'max win'), ('5×5', 'grid'), ('10 or 15', 'mines')],
    summary="A <strong>5×5 grid</strong> with <strong>10 or 15 mines</strong>: every find raises the multiplier, and you can cash out after any of them, up to <strong>2,500×</strong>.",
    rules_intro=["Four machines, each a world of its own: <strong>Diamond Mine</strong>, <strong>Dino Dig</strong>, <strong>Midnight Heist</strong> and <strong>Tomb of Gold</strong>. All four play one game, a <strong>5×5 grid</strong> with <strong>10 or 15 mines</strong> hidden in it, dressed as mines, T-rexes, alarms or cobras. Every find you turn over raises your multiplier, and you can <strong>cash out the moment you've found one</strong>."],
    rules=[
        "Every find raises the payout. On 10 mines the first pays 1.52× your bet and the fifth 16.1×; on 15, the first pays 2.27× and the fifth 192×.",
        "More mines means a steeper climb and a shorter life.",
        "Hit a mine and the whole bet is gone. There is no safety net.",
        "Payouts cap at <strong>2,500× your bet</strong>. The find that reaches it, the 11th on 10 mines or the 7th on 15, banks the board itself: <strong>MAX WIN</strong>.",
        "Bet $10 to $200 on the Grand Floor.",
    ],
    friends=[
        "Diamond Mine and Dino Dig stand in GIZMO ALLEY on the Grand Floor, Midnight Heist in THE SALON, and Tomb of Gold up on THE HIGH ROLLER for VIP members. Each machine plays for one.",
    ],
    friends_h='Where to find it',
    faq=[
        ("When should I cash out in mines?",
         "Whenever you like: the multiplier is shown before every pick, and each find on the 15-mine board is a bigger risk than the last. The board banks itself at 2,500×."),
    ],
    related=['plinko', 'slots', 'video-poker', 'shell-game'],
)

# ---------------------------------------------------------------- the rest

game(
    slug='coin-pusher', name='Coin Pushers', tile='Coin Pushers', emblem='treasureChest', group='more',
    title='Play Coin Pusher Machines Free | Casino Floor Live!',
    description='Three coin pushers, SWEET SHOP, BIG TOP and TREASURE COVE: drop coins, spin the CHANCE reels, win the 200-coin jackpot and prizes. Free, 18+.',
    h1='Coin pushers',
    lede=["The arcade's favourite, in the casino's midway. Drop coins onto the shelf, time the pusher, and win whatever goes over the edge — and the keychains and characters each machine keeps for itself."],
    badges=[('3', 'machines'), ('200 coins', 'jackpot'), ('Prizes', 'on the shelf')],
    shot={'full': 'screens/games/pusher.webp?v=20261213', 'small': 'screens/games/pusher-s.webp?v=20261213', 'alt': 'The Treasure Cove coin pusher in Casino Floor Live! paying a $5,000 jackpot.', 'caption': 'Treasure Cove'},
    summary="<strong>SWEET SHOP</strong>, <strong>BIG TOP</strong> and <strong>TREASURE COVE</strong>: drop coins, spin the CHANCE reels, and win the shelf's prizes.",
    rules_intro=["Three machines — <strong>SWEET SHOP</strong>, <strong>BIG TOP</strong> and <strong>TREASURE COVE</strong> — each with a coin of its own: a <strong>$5 candy coin</strong>, a <strong>$10 token</strong> and a <strong>$25 doubloon</strong>. Buy coins with chips, aim the chute and drop them onto the shelf. Whatever the pusher shoves over the front edge is yours; whatever falls off the sides is the house's."],
    rules=[
        "Every coin over the edge pays what it cost. The shelf also carries <strong>bundles of chips</strong> worth 10, 20, 40 or 100 coins.",
        "A coin through the <strong>CHANCE gate</strong> spins the <strong>CHANCE reels</strong>, with up to four spins banked. Plenty of spins land nothing; the rest bring a coin shower or a mega shower, side walls that run to the edge for a few sweeps, a super push, a cash drop or, rarely, the <strong>JACKPOT: 200 coins in cash and a shower of 30 more</strong>.",
        "Each machine's shelf stocks collectibles that fit its theme, among them <strong>a dozen keychains and two characters</strong>, a legendary and a rare, that it hands out and nothing else does. A prize sits on the shelf in plain view while you play for it, and a machine only stocks what you don't already own. The CHANCE reels never hand one out.",
        "No refunds: coins still in your cup when you walk away stay in the machine.",
    ],
    friends=[
        "The three stand in a row in THE MIDWAY on the Grand Floor, each under its own roof. VIP members find two more TREASURE COVEs up on THE HIGH ROLLER. Each plays for one, but the whole room hears about it when someone's CHANCE reels hit.",
    ],
    friends_h='Where to find them',
    faq=[
        ("Can I win characters from the coin pusher?",
         "Yes. Each machine has two characters and twelve keychains that only it hands out. They sit on the shelf in plain view, and a machine only stocks ones you don't own yet."),
    ],
    related=['shell-game', 'plinko', 'pinball', 'slots'],
)

game(
    slug='shell-game', name="Lefty's Shell Game", tile='Shell Game', emblem='goldenCup', group='more',
    title="Lefty's Shell Game: Follow the Cup | Casino Floor Live!",
    description="Follow the prize under Lefty's cups through 8 to 20 moves, fakes and his crew. Win cash up to 3× or prizes you can't get anywhere else. Free, 18+.",
    h1="Lefty's shell game",
    lede=["Every casino has a guy. Ours is Lefty, at his cart in the midway. Pay for a game, watch the prize go under the cup, and keep your eye on it while he works."],
    badges=[('4', 'games'), ('3×', 'cash at the top'), ('17', 'prizes of his own')],
    summary="Four games at Lefty's cart, from $200 to $10,000: follow the prize through his shuffle and pick the cup.",
    rules_intro=["Lefty's board has <strong>four games</strong>: pay for one, watch the prize go under the cup, follow it through his shuffle, then pick a cup. Find it and it's yours."],
    rules=[
        "<strong>WARM-UP</strong> $200 · <strong>THE REAL DEAL</strong> $1,000 · <strong>HIGH STAKES</strong> $4,000 · <strong>LEFTY'S SPECIAL</strong> $10,000, played with a fourth cup.",
        "The dearer the game, the harder he works: <strong>8, 12, 16 or 20 moves</strong>, quicker as he goes, with fakes that stop halfway and go back. From THE REAL DEAL up, his crew turns up to distract you, and he swaps while they do. With a character under the cup, he works harder still.",
        "Under the cup is <strong>cash</strong> most of the time: <strong>2×</strong> the price at the first two games, <strong>2.5×</strong> at HIGH STAKES and <strong>3×</strong> at LEFTY'S SPECIAL. Otherwise it's one of his <strong>twelve keychains</strong> or <strong>five characters</strong>, won at his cart and nowhere else.",
        "The chances, game by game: a keychain <strong>30, 25, 20 and 20 in 100</strong>; a character <strong>none, 15, 10 and 6 in 100</strong>, Lefty himself only in LEFTY'S SPECIAL; cash the rest. Only things you don't own yet are drawn, and a roll for a kind you've collected all of is cash.",
        "Miss and the prize stays under that cup, so another try is at the same prize. Find it and that game closes for a while: <strong>10, 20, 40 or 60 minutes</strong>.",
    ],
    friends=[
        "Lefty's cart stands in THE MIDWAY on the Grand Floor. VIP members find him again on THE HIGH ROLLER, at FIND THE PEARL in PEARL COVE. Bring a friend to keep the other eye on the cup.",
    ],
    friends_h='Where to find him',
    faq=[
        ("Is the shell game fair?",
         "The prize is always under one of the cups, and the odds of each prize are printed on this page. What makes it hard is Lefty: more moves, more fakes and his crew at the dearer games."),
    ],
    related=['coin-pusher', 'mines', 'pinball', 'horse-racing'],
    cta='Step right up',
)

game(
    slug='pinball', name='Pinball: Fourth & Goal', tile='Pinball', emblem='megaphone', group='more',
    title='Play Pinball Free: Fourth & Goal | Casino Floor Live!',
    description='FOURTH & GOAL, a football pinball table with multiball, four plays to call and a high-score leaderboard. iPhone, iPad, Android, hand-tracked on Vision Pro.',
    h1='Pinball: Fourth &amp; Goal',
    lede=["A football pinball table in the casino's rec room. Four balls, four quarters: drive down the field, call the plays, light BLITZ multiball and chase THE BIG GAME. Your best score goes up on the leaderboard."],
    badges=[('4', 'balls a game'), ('50×', 'max win'), ('High score', 'leaderboard')],
    shot={'full': 'screens/games/pinball.webp?v=20261213', 'small': 'screens/games/pinball-s.webp?v=20261213', 'alt': 'The Fourth & Goal pinball machine in Casino Floor Live!, its red zone lit.', 'caption': 'Fourth & Goal'},
    summary="<strong>FOURTH &amp; GOAL</strong>, a football table: four balls as four quarters, BLITZ multiball, plays to call, and a high-score leaderboard.",
    rules_intro=["<strong>FOURTH &amp; GOAL</strong> plays four balls as four quarters. Every drive starts on your own 20: first downs come every 10 yards, the uprights are in range from the 70, and you score touchdowns, extra points, two-point conversions and field goals."],
    rules=[
        "You pay your stake once, at START: <strong>$100 to $2,000</strong> on the Grand Floor. The game pays chips as you play, each a share of your stake, and settles when it ends: up to <strong>50× your stake</strong> in one game.",
        "What pays: a first down 1%, each point 2% (a touchdown 12%), the skill shot 2%, a BLITZ jackpot 10% and its super jackpot 1×, the red zone 20% (falling as the clock runs), THE BIG GAME's jackpot 25% and the trophy at its final whistle 5×.",
        "<strong>The plays</strong>: the scoop calls Two-Minute Drill (30 seconds of double yards), Pick Six (a roving shot), Hail Mary (a ramp) and Goal-Line Stand.",
        "<strong>BLITZ</strong>: lock two balls on the left ramp for three-ball multiball, with jackpots and a super jackpot.",
        "<strong>THE BIG GAME</strong>: call all four plays and four balls go in for 40 seconds, ball-saved the whole time.",
        "The top lanes raise the bonus multiplier up to 6×. There's a kickback, an upper playfield, a skill shot off the plunger, an 8-second ball save, and OVERTIME, an extra ball lit by your second touchdown.",
        "Walk away mid-game and you keep what you've won; the balls you haven't played are lost.",
    ],
    friends=[
        "Pinball stands in THE REC ROOM on the Grand Floor. It plays for one, but the room sees your big moments — TOUCHDOWN, BLITZ, CHAMPIONS — as they happen, and your best score goes up on the PINBALL leaderboard in Game Center, or Google Play Games on Android, for your friends to beat.",
        "On Apple Vision Pro the flippers are yours: hit two buttons with your own hands, tracked by the headset, or pinch with each hand. <a href=\"/vision-pro\">More about Apple Vision Pro →</a>",
    ],
    faq=[
        ("Is there a pinball high-score leaderboard?",
         "Yes. Your best score on FOURTH &amp; GOAL is posted to the PINBALL leaderboard in Game Center on Apple devices and Google Play Games on Android. Scores are points, not chips."),
    ],
    related=['pool', 'coin-pusher', 'plinko', 'slots'],
    cta='Kick off',
)

game(
    slug='pool', name='Pool', tile='Pool', emblem='crossedSwords', group='more',
    title='Play Pool With Friends: 8-Ball & 9-Ball | Casino Floor Live!',
    description='Challenge a friend to 8-ball or 9-ball for chips, or play the house pros. Real fouls, ball in hand, spin and power. iPhone, iPad, Android, Vision Pro. Free.',
    h1='Pool with friends',
    lede=["The rec room's table, for 8-ball and 9-ball. Tap a friend's name and challenge them to a frame for chips, or rack up against one of the house's three pros."],
    badges=[('8-Ball', '· 9-Ball'), ('1v1', 'challenges'), ('3', 'house pros')],
    shot={'full': 'screens/games/pool.webp?v=20261213', 'small': 'screens/games/pool-s.webp?v=20261213', 'alt': 'A game of pool in Casino Floor Live! won on the eight ball.'},
    summary="<strong>8-ball</strong> and <strong>9-ball</strong> on the rec room's table: challenge a friend for chips, or play the house's pros.",
    rules_intro=["Two games on one table, played by the rules you know."],
    rules=[
        "<strong>8-Ball</strong>: the table stays open after the break, and the first ball you pot claims your group. Keep shooting while you pot your own. An 8 on the break is respotted; potting the 8 early, or on a foul, loses.",
        "<strong>9-Ball</strong>: hit the lowest ball on the table first. A legal 9 on any shot wins; a 9 potted on a foul is respotted.",
        "<strong>Fouls</strong>: a scratch, no contact, the wrong ball first, or no rail after contact. A foul gives your opponent ball in hand.",
        "<strong>Shooting</strong>: drag on the cloth to turn the cue or tap a ball to aim at it, nudge for the fine line, pull the power along the bulbs, pick your spin — follow, draw, left or right — and shoot.",
        "<strong>Against the house</strong>: Peaches (casual), Tex (a regular) or Vinnie (a shark), for <strong>$50 to $5,000</strong> on the Grand Floor. A win pays even money. No shot clock.",
        "<strong>Against a friend</strong>: one frame for a stake you set, from $25. The winner takes it. Each shot has a 35-second clock, and three timeouts in a row forfeit the frame.",
    ],
    friends=[
        "Tap anyone's name on the floor and choose CHALLENGE, then 8-BALL or 9-BALL, and set the stake. They have 20 seconds to take it, and you play the frame live on the same table, iPhone against Android against Vision Pro.",
        "The table is in THE REC ROOM on the Grand Floor, beside the pinball machines.",
    ],
    friends_h='Challenging a friend',
    faq=[
        ("Can I play pool against my friends?",
         "Yes. Tap a friend's name, choose CHALLENGE and pick 8-ball or 9-ball. You play one frame live on the same table, for a stake from $25 up. They can be on iPhone, iPad, Android or Apple Vision Pro."),
    ],
    related=['pinball', 'texas-holdem', 'shell-game', 'blackjack'],
    cta='Rack ’em',
)

# The pictures shot for the game pages on 2026-12-15 (the iPad camera, the rig's
# stills.py; see the README), for the games the gallery had none of.
NEW_SHOTS = {
    'baccarat': ('baccarat', "Baccarat in Casino Floor Live!: the player's natural 8 against the banker's 6."),
    'mines': ('mines', 'The Diamond Mine machine in Casino Floor Live!: six gems found at ×32.2, $321 to cash out.'),
    'dice': ('dice', 'Over/Under 7 dice in Casino Floor Live!: a 10 rolls and OVER 7 wins.'),
    'horse-racing': ('horses', 'Horse racing in Casino Floor Live!: the field coming down the stretch.'),
    'ultimate-texas-holdem': ('ultimate', "Ultimate Texas Hold'em in Casino Floor Live!: a pair of aces on the river."),
    'texas-holdem': ('holdem', "No-limit Texas Hold'em in Casino Floor Live!: the nine-handed table, eight and six in the hole."),
    'poker-tournaments': ('tournament', 'A Sit & Go in Casino Floor Live!: nine at the final table, level one, king and eight of diamonds dealt.'),
    'video-poker': ('video-poker', 'Video poker in Casino Floor Live!: five hands of Jacks or Better, two pair paying $20.'),
    'shell-game': ('shell', "Lefty's shell game in Casino Floor Live!: the prize found under the cup, +$2,000."),
    'pai-gow-poker': ('pai-gow', 'Pai gow poker in Casino Floor Live!: a pair of tens set high and king-nine low.'),
    'three-card-poker': ('three-card', "Three card poker in Casino Floor Live!: ace high beats the dealer's king high."),
    'let-it-ride': ('let-it-ride', 'Let It Ride in Casino Floor Live!: ace, king, three and the second bet to decide.'),
}
for g in GAMES:
    if g['slug'] in NEW_SHOTS:
        assert 'shot' not in g, g['slug']
        f, alt = NEW_SHOTS[g['slug']]
        g['shot'] = {'full': 'screens/games/%s.webp?v=20261215' % f, 'small': 'screens/games/%s-s.webp?v=20261215' % f, 'alt': alt}
    if g['slug'] == 'poker-tournaments':
        g['shot']['caption'] = 'Sit & Go'

# The order of the hub's tile wall: most played first, as the 2.0 store copy does.
ORDER = ['blackjack', 'slots', 'texas-holdem', 'poker-tournaments', 'roulette', 'craps', 'baccarat',
         'ultimate-texas-holdem', 'video-poker', 'pai-gow-poker', 'three-card-poker', 'let-it-ride',
         'plinko', 'mines', 'pinball', 'pool', 'coin-pusher', 'shell-game', 'dice', 'horse-racing']
assert sorted(ORDER) == sorted(g['slug'] for g in GAMES), 'ORDER and GAMES differ'
GAMES.sort(key=lambda g: ORDER.index(g['slug']))
