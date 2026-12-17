---
title: First Hour
description: A player guide to creating your first character, equipping a skill, and claiming your first chunk in TSR.
---

<div class="onboarding-hero">
<img src="../assets/images/onboarding-realm-arrival.webp" alt="An adventurer arriving above a luminous fantasy settlement" loading="eager" decoding="async">
<div class="onboarding-hero-shade"></div>
<div class="onboarding-hero-copy">
<p class="reference-eyebrow">New player field guide</p>
<h1>Enter the realm</h1>
<p>Create your character, equip a skill, and protect a place to build. Use this route once you are in the world.</p>
<div class="onboarding-hero-actions">
<a class="md-button md-button--primary" href="./#your-first-hour">Start the first-hour route</a>
<a class="md-button" href="../join/">Install &amp; Join</a>
</div>
</div>
</div>

## Your first hour

<div class="first-hour-route">
  <article data-step="1">
    <span>00–10</span>
    <h3>Create your character</h3>
    <p>Read the races offered by the opening menu. Pick a starting race, then inspect its abilities before committing to fights.</p>
    <a href="../tensura-reference/core-mechanics/getting-started/">Base Tensura starting race menu →</a>
  </article>
  <article data-step="2">
    <span>10–25</span>
    <h3>Establish a safe foothold</h3>
    <p>Collect basic food and materials, set a return point, and avoid testing every unfamiliar creature at once. TSR's world contains encounters meant for later progression.</p>
    <a href="../adventure-travel-and-loot/">Travel and loot →</a>
  </article>
  <article data-step="3">
    <span>25–45</span>
    <h3>Learn your power loop</h3>
    <p>Find the character menu action in Controls. Inspect your skills and equip one in an available slot. Read its resource costs before using it.</p>
    <a href="../skills-ep-and-magicules/">Understand resources →</a>
  </article>
  <article data-step="4">
    <span>45–60</span>
    <h3>Claim and choose</h3>
    <p>Agree who will own a shared base, then confirm your first claim in the FTB Chunks map. Pick a progression route after your base is protected.</p>
    <a href="../teams-and-claims/">Protect your home →</a>
  </article>
</div>

### Opening race choice and your first skill

- **Use the opening race menu.** The [Race & Evolution guide](race-and-evolution.md) explains TSR's starting restrictions. The choices you see depend on the profile. The [Reincarnation spell](tensura-reference/core-mechanics/reincarnation.md) is a later reset mechanic with costs. Do not use it to try a starting race.
- **Start with one skill.** Find the character menu action in **Options → Controls**, open it, and inspect the skills your character actually has. Select a usable skill and assign it to an empty slot if the menu offers one. Check the controls and costs on that profile before trying it in a safe area, away from other players and builds.
- **Check the actual recipe.** The [recipe lookup guide](recipe-lookup.md) explains how to inspect inputs and uses in EMI or JEI when that viewer is available.
- **Use the quest book as your checklist.** If your profile exposes FTB Quests, open the quest book and read the tasks already visible to you. The [campaign design](campaign.md) does not promise the same chapter or rewards on every profile.

!!! tip "Three habits that prevent most early frustration"
    Read tooltips before spending rare resources, verify keybinds in the current Controls screen, and treat quest or guide status labels literally. Installed content may still be undergoing balance or integration validation.

## Field checklist

<section class="onboarding-checklist" data-onboarding-checklist>
  <div class="onboarding-checklist-heading">
    <div>
      <p class="reference-eyebrow">Saved only in this browser</p>
      <h3>Your opening tasks</h3>
    </div>
    <button type="button" data-checklist-reset>Reset</button>
  </div>
  <progress value="0" max="5" aria-label="Opening task progress"></progress>
  <p data-checklist-count aria-live="polite">0 of 5 field tasks complete</p>
  <div class="onboarding-checklist-items">
    <label><input type="checkbox" data-check-id="reincarnation"><span><strong>Understand your reincarnation</strong>Read your race page and inspect your starting abilities.</span></label>
    <label><input type="checkbox" data-check-id="controls"><span><strong>Review your controls</strong>Resolve conflicts and identify the menus or ability inputs you actually use.</span></label>
    <label><input type="checkbox" data-check-id="shelter"><span><strong>Secure food and shelter</strong>Create a stable return point before taking on distant encounters.</span></label>
    <label><input type="checkbox" data-check-id="claim"><span><strong>Join a team and claim home</strong>Use FTB Teams and Chunks before valuable building begins.</span></label>
    <label><input type="checkbox" data-check-id="path"><span><strong>Choose a first route</strong>Pick character power, adventure, engineering, or nation building below.</span></label>
  </div>
</section>

## Choose a path, not a class

Your starting choice is a direction, not a lock-in. The [current modlist](current-modlist.md) records a **299-artifact client candidate**, captured September 20, 2026. That inventory is not a completed gameplay test; each route below retains its own implementation and validation limits.

<section class="onboarding-paths" data-onboarding-paths>
  <div class="onboarding-path-tabs" role="tablist" aria-label="First progression paths">
    <button id="path-power-tab" type="button" role="tab" aria-selected="true" aria-controls="path-power">Evolve</button>
    <button id="path-hunt-tab" type="button" role="tab" aria-selected="false" aria-controls="path-hunt" tabindex="-1">Explore</button>
    <button id="path-forge-tab" type="button" role="tab" aria-selected="false" aria-controls="path-forge" tabindex="-1">Engineer</button>
    <button id="path-nation-tab" type="button" role="tab" aria-selected="false" aria-controls="path-nation" tabindex="-1">Found a nation</button>
  </div>
  <div class="onboarding-path-panel path-theme-power" id="path-power" role="tabpanel" aria-labelledby="path-power-tab">
    <img src="../assets/images/onboarding-character-paths.webp" alt="A traveler choosing between four character progression paths" loading="lazy" decoding="async">
    <div>
      <p class="reference-eyebrow">Character progression</p>
      <h3>Grow through races, skills, and mastery</h3>
      <p>Learn how EP, Magicules, Aura, skills, and evolution requirements connect before chasing a specific final form.</p>
      <a href="../race-and-evolution/">Race and evolution</a>
      <a href="../skills-ep-and-magicules/">Skills and resources</a>
      <a href="../tensura-reference/skills/unique/">Browse Unique Skills</a>
    </div>
  </div>
  <div class="onboarding-path-panel path-theme-hunt" id="path-hunt" role="tabpanel" aria-labelledby="path-hunt-tab" hidden>
    <img src="../assets/images/structures/charybdis-cave.webp" alt="Original Charybdis Cave illustration with ruined arches and a core chamber" loading="lazy" decoding="async">
    <div>
      <p class="reference-eyebrow">Adventure progression</p>
      <h3>Travel, hunt, and conquer carefully</h3>
      <p>Follow missions or your own map, unlock travel options, share generated loot fairly, and check encounter validation before challenging bosses or dimensions.</p>
      <a href="../adventure-travel-and-loot/">Adventure, travel, and loot</a>
      <a href="../bosses-and-dimensions/">Bosses and dimensions</a>
      <a href="../tensura-reference/mobs/">Browse the bestiary</a>
      <a href="../tensura-reference/structures/structures-charybdis-cave/">Charybdis Cave reference</a>
    </div>
  </div>
  <div class="onboarding-path-panel path-theme-forge" id="path-forge" role="tabpanel" aria-labelledby="path-forge-tab" hidden>
    <img src="../assets/images/blocks/smithing-bench.webp" alt="Original Smithing Bench illustration with a hammer and schematic" loading="lazy" decoding="async">
    <div>
      <p class="reference-eyebrow">Equipment and technology</p>
      <h3>Forge gear and build useful systems</h3>
      <p>Start with Gear Evolution and storage, then follow the available metalworking, Create, or Mekanism recipes in your profile.</p>
      <a href="../gear-evolution/">Gear Evolution</a>
      <a href="../forging-and-metalworks/">Forging and Metalworks</a>
      <a href="../storage-and-logistics/">Storage and logistics</a>
      <a href="../tensura-reference/blocks/blocks-smithing-bench/">Schematic crafting guide</a>
    </div>
  </div>
  <div class="onboarding-path-panel path-theme-nation" id="path-nation" role="tabpanel" aria-labelledby="path-nation-tab" hidden>
    <img src="../assets/images/onboarding-found-a-nation.webp" alt="A defended settlement growing from farms and workshops into a sovereign city" loading="lazy" decoding="async">
    <div>
      <p class="reference-eyebrow">Civilization progression</p>
      <h3>Turn a shelter into a sovereignty</h3>
      <p>Protect land first, then grow a MineColonies settlement. Core citizen and reputation integration is active; more volatile diplomacy and warfare features remain disabled in the beta baseline.</p>
      <a href="../minecolonies-and-nations/">MineColonies and nations</a>
      <a href="../teams-and-claims/">Teams and claims</a>
      <a href="../subordinates-and-naming/">Subordinates and naming</a>
    </div>
  </div>
</section>

## Before spending resources

Learning a skill, mastering it, casting it, and retaining it through a reset are different decisions. Open the relevant guide before using a rare learning item or committing to a reset; a registry entry alone does not establish a working player obtainment route.

<div class="chilled-crafting-grid mechanics-guide-grid onboarding-learning-routes">
<article class="smithing-recipe mechanics-guide-card"><a href="../magic-learning/"><img src="../assets/images/items/magic-tome.webp" alt="" loading="lazy" decoding="async"><p class="reference-eyebrow">Spell learning</p><h3>Read the tome before using it</h3><p>Separate a stored spell from the configured random pool. Read consumption, duplicate, and failed-learning limits before attempting to learn.</p><span class="reference-card-action">Open the Magic Tome guide <span aria-hidden="true">→</span></span></a></article>
<article class="smithing-recipe mechanics-guide-card"><a href="../battlewill-training/"><img src="../assets/illustrations/skills/battlewill.webp" alt="" loading="lazy" decoding="async"><p class="reference-eyebrow">Aura techniques</p><h3>Learn, then follow mastery</h3><p>Compare the configured manual results and checked mastery successors. A successor connection does not explain how to obtain the first technique.</p><span class="reference-card-action">Open Battlewill training <span aria-hidden="true">→</span></span></a></article>
<article class="smithing-recipe mechanics-guide-card"><a href="../mysticism-reference/other/soul-energy/"><img src="../assets/images/guides/soul-energy.webp" alt="" loading="lazy" decoding="async"><p class="reference-eyebrow">Acquisition costs</p><h3>Know your Soul Energy balance</h3><p>Distinguish spendable energy from maximum capacity and casting resources. Check the selected Unique Skill handler’s cost and the guide’s live-server limits.</p><span class="reference-card-action">Open Soul Energy <span aria-hidden="true">→</span></span></a></article>
<article class="smithing-recipe mechanics-guide-card"><a href="../prestige-and-soul-grade/"><img src="../assets/images/guides/prestige-progression.webp" alt="" loading="lazy" decoding="async"><p class="reference-eyebrow">Reset planning</p><h3>Read the lock and prestige rules</h3><p>Soul Grade belongs to SlimeThrone Extras, not Mysticism’s historical Soul Quality system. Check eligibility and retention limits before making a reset decision.</p><span class="reference-card-action">Open prestige and skill locks <span aria-hidden="true">→</span></span></a></article>
</div>

These learning-route, cave, and workstation illustrations are original TSR thematic artwork, not screenshots or exact in-game models. The linked guides cite their artifact, configuration, and upstream evidence; their reviewed behavior is not a guarantee of successful live-server progression.

## From first foothold to awakening

Once food, shelter, controls, and claims are handled, use this three-part route instead of grinding without a target:

<div class="progression-preview-grid">
<a href="../tensura-reference/races/evolution-trees/"><img src="../assets/ascension/races/monkey.jpg" alt="A celestial monkey warrior"><span><b>1 · Map your race</b>Open the full evolution family, compare every stage, and note EP, status, naming, or essence gates.</span></a>
<a href="../tensura-reference/skills/"><img src="../assets/ascension/skills/magicule_attunement.png" alt="Magicule Attunement icon"><span><b>2 · Map your skills</b>Read obtainment conditions alongside mastery connections. A documented prerequisite is not proof of an automatic unlock.</span></a>
<a href="../ascension-and-awakening/"><img src="../assets/ascension/mechanics/ultimate_catalyst_recipe.png" alt="Ultimate Catalyst recipe"><span><b>3 · Plan an Ascension ritual</b>Check the mapped Ascension Unique, altar, catalyst, and ritual gates. This is not a universal acquisition method for every Ultimate.</span></a>
</div>

## When you are stuck

Use [Player Guides](mod-guide-directory/index.md) to find a first workshop, colony, or exploration goal on your current profile.

<div class="stuck-grid">
  <article><span>?</span><div><h3>I do not understand a race or skill</h3><p>Use the searchable <a href="../tensura-reference/">Tensura Reference</a>. Race pages expose evolution relationships; skill pages retain attributed source descriptions and documented obtainment conditions.</p></div></article>
  <article><span>⌨</span><div><h3>A menu or ability will not open</h3><p>Open Minecraft's Controls screen, search the relevant mod or action, and resolve conflicts. Pack updates and personal bindings can make remembered defaults inaccurate.</p></div></article>
  <article><span>⌂</span><div><h3>My base is vulnerable</h3><p>Review <a href="../teams-and-claims/">Teams & Claims</a>. Claim protection is the first line of defense; report destructive interactions that bypass it.</p></div></article>
  <article><span>!</span><div><h3>I found behavior the guide says is unverified</h3><p>Check the <a href="../compatibility-matrix/">Compatibility Matrix</a> and <a href="../roadmap/">Roadmap</a>. “Installed,” “starts,” and “fully validated” are intentionally different claims.</p></div></article>
</div>

## Reliable reference points

- The [Current Modlist](current-modlist.md) is the newest captured client snapshot and names its own verification limits.
- The [Progression Overview](progression-overview.md) separates the major parallel systems.
- The [Mod Guide Directory](mod-guide-directory/index.md) routes players to system-specific guides.
- The imported Tensura and Mysticism references preserve community wiki.gg article revisions, File-page attribution, and recorded license evidence. See [Upstream Attribution](project/upstream-attribution.md) and [Mysticism Attribution](project/mysticism-upstream-attribution.md).
- The [Sources and Attribution ledger](project/sources-and-attribution.md) records per-file media reviews and withdrawals. A general wiki-content license is not automatic permission to reuse every image; the legacy media audit remains in progress.
- Live activity uses the public [Minecraft Server Status API](https://api.mcsrvstat.us/). It does not receive your Minecraft credentials and the page never displays the server's resolved backend address.

!!! warning "Beta truth matters"
    The last recorded client smoke remains the **239-mod profile**; the complete current candidate still needs fresh client, server, and gameplay validation. Extended progression, multiplayer balance, structure density, permissions, and the handcrafted campaign remain under validation. This guide does not promote planned systems into completed features.
