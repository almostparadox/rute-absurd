# Jakarta → Banyuwangi tanpa belok kiri

- **id:** 002-jakarta-banyuwangi-tanpa-belok-kiri
- **status:** idea
- **problem type:** turn-constrained routing
- **region / area:** Java (Jakarta → Banyuwangi)
- **start / end:** Jakarta → Banyuwangi
- **constraints / rule:** merged turns must not be left (straight + right allowed; U-turn policy to decide)

## Why it's interesting

Indonesia drives on the left, so left turns are the easy ones; banning them is the awkward constraint. The route explodes into loops and detours because three left turns equal a right turn. Pairs perfectly with a counter stuck at `BELOK KIRI: 0`.

## Hook (first 2 seconds)

- Text: "Ke Banyuwangi, tapi belok kiri dilarang."
- Visual: route looping absurdly around a Jakarta block

## Data / tooling needs

- OSM Java extract (Geofabrik / BBBike)
- Edge-based graph over directed edges; state `(prev_edge, current_node)`
- Allowed transitions from `routing/turn_rules.py` mode `no_left`
- Decide U-turn policy, toll exits, ferries
- Heavy graph build: laptop/cloud, not Termux

## Story beats (rough)

1. Map of Java, Jakarta pin → Banyuwangi pin.
2. Car moves; counter `BELOK KIRI: 0`.
3. Route loops, overshoots, U-turns; right-turn counter climbs.
4. Zoom on worst detour; compare with normal route distance.
5. Reveal: "3 kali belok kiri = belok kanan."

## Voice-over outline (Indonesian, AI-narrated)

- Hook: "Aku mau ke Banyuwangi, tapi belok kiri dilarang."
- Setup: "Harusnya gampang, tinggal lurus terus ke timur."
- Turn: "Ternyata ini yang terjadi."
- Payoff: "Rutenya jadi [X] kilometer dan [N] putaran. Semua karena tiga kali belok kiri sama dengan belok kanan."
- CTA: "Mau aku coba rute apa lagi?"

## Notes / risks

- Define "belok" by heading angle between road segments, not road names.
- U-turns and toll ramp merges change everything — decide explicitly.
- Title must match constraint: "tanpa belok kiri" vs "hanya belok kiri".
