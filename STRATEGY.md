# Curling Clash — Strategy & Design

## The game

Curling Clash is a complete, original, top-down curling game in one static
HTML file (`game/index.html`, inline CSS/JS, zero network requests). Red and
Blue alternate throwing four stones each per end, over four ends, with an
extra end if the match is tied. The default mode is human (Red) vs AI
(Blue); a two-player hot-seat mode is one click away. The interface is
bilingual (Chinese / English).

## Why it plays like curling

- **Aim with a predicted arc.** Moving the mouse sets the line; a dashed
  preview shows the curling path and the landing marker, so shot-making is
  about reading weight and curl, not guessing.
- **Curl is a real input.** A/D (or the slider) sets left/right rotation.
  The stone bends more as it slows, exactly when a real stone starts to
  curl, so guards and draws around stones are possible.
- **Weight matters.** Holding mouse/Space charges power on a ping-pong bar;
  about 52% weight stops on the button, full weight is a takeout. Too soft
  a throw is cancelled instead of wasting the stone.
- **Sweeping changes the shot.** Holding Space (or rapid-clicking) after
  release cuts friction (88 → 46 px/s²), straightens the line, and lets the
  mouse nudge the path — with a stamina bar so it cannot be held forever.
  Sweep marks and a brush animation show the trail on the ice.
- **Real stone physics.** Equal-mass elastic collisions (restitution 0.92)
  allow takeouts, raises and freezes; hog-line and out-of-bounds stones are
  removed.
- **Real scoring.** Only the team with the stone closest to the button
  scores, one point per stone closer than the opponent's best. The hammer
  passes to the team that did not score and is kept on a blank end. End,
  hammer and score are always on screen, with a per-end scoreboard.

## The AI opponent

Blue reads the house before each throw: it draws to the button when the
house is open, guards its counting stones, and throws takeout weight at a
Red stone that is sitting shot. It sweeps its own stones when they are
light. This makes the hammer end a genuine tactical problem rather than a
shooting gallery.

## Controls

| Input | Action |
|---|---|
| Mouse move | Aim (predicted arc + landing marker) |
| A / D or curl slider | Left / right curl |
| Hold mouse or Space, release | Charge power and throw |
| Hold Space / rapid click after release | Sweep (less friction, straighter line) |

## Screenshots

`shots.json` lists three deterministic scenes the game itself renders via
`?shot=play|start|end&seed=1`: a mid-game house with both teams' stones and
a sweeping stone, the opening aim, and an end-scored banner with the
scoreboard. Serve `game/` with `node serve.ts` and open the query URLs in a
desktop browser to reproduce them.

## Structure

- `game/index.html` — the whole game (config / state / match flow / input /
  physics / scoring / AI / rendering, sectioned and commented).
- `main.ts` — hands the entry in: copies `game/` and `screenshots/` to
  `/output` (`MAKEFUN_OUTPUT_DIR` locally) and writes `dossier.json` with
  `buildDossier` from `vendor/makefun-game.ts`.
- `vendor/makefun-game.ts` — the kit library, unchanged.
- `serve.ts` — local static server for play-testing.
- `screenshots/` — three real renders of the game (first by name is cover).
