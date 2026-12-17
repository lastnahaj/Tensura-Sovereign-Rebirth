# FAQ

## What is TSR?

**Tensura: Sovereign Rebirth** is a Minecraft RPG/civilization modpack that connects Tensura character progression, evolving equipment, subordinates, settlement building, bosses, dimensions, prestige, and awakening into one curated progression model.

## What is Tensura: Reincarnated?

It is the base mod that provides TSR's reincarnation, races, EP, Magicules, Aura, abilities, mobs, world content, and core progression. Browse the local [Tensura Reference](tensura-reference/index.md) for the maintained article library.

## Which Minecraft, loader, and Java versions are required?

TSR targets **Minecraft 1.21.1**, **NeoForge 21.1.248**, and **Java 21**. Historical upstream articles may describe older releases but do not change TSR's target.

## Why NeoForge? Can I use Fabric?

The frozen mod set and its compatibility stack target NeoForge. TSR is not a Fabric pack, and no compatible Fabric distribution is maintained.

## What does Version 1 Beta mean?

The public **Beta V2** file is available from CurseForge. The [September candidate](mod-coverage.md) and recorded startup tests are separate snapshots. To connect, use [Install & Join](join.md) and get the current realm requirements from staff.

## Is Apotheosis included?

No. [Gear Evolution](gear-evolution.md) is the authoritative equipment progression system.

## Does TSR use AE2 or Refined Storage?

No. Sophisticated Storage owns physical storage, Sophisticated Backpacks owns personal storage, and Tom's is retained only for terminal and wireless access.

## Are Nightmare Utils and TR: Nightmare the same mod? {#why-is-a-nightmare-utility-library-present-if-nightmare-content-is-excluded}

No. Nightmare Utils serves as a dependency in the recorded MineColonies integration. The September snapshot separately lists the **TR: Nightmare** content mod. A previous library-only setup does not establish which Nightmare content is playable now.

## How does EP work?

Use the base [Existence Points](tensura-reference/core-mechanics/existence-points.md) article for the maintained mechanics and version context. TSR does not publish guessed thresholds or unsupported external-boss values.

## What are Magicules and Aura?

They are separate base Tensura resources. See [EP, Magicule, Aura](tensura-reference/core-mechanics/ep-magicule-aura.md) and [Skills, EP & Magicules](skills-ep-and-magicules.md).

## How do races evolve?

Start with the [Race Directory](tensura-reference/races/index.md) and [Evolution Relationships](tensura-reference/races/evolution-trees.md). TSR restricts high-tier Origins races from ordinary starter pools; further gating is documented only when verified.

## How do skills work?

Browse [Intrinsic](tensura-reference/skills/intrinsic/index.md), [Common](tensura-reference/skills/common/index.md), [Extra](tensura-reference/skills/extra/index.md), [Unique](tensura-reference/skills/unique/index.md), and [Resistance](tensura-reference/resistances/index.md) directories. TSR uses Skill Books as a controlled reward layer.

## How does storage work, and why is Tom's restricted?

Sophisticated Backpacks owns personal storage; Sophisticated Storage owns physical base storage; Tom's is limited to access terminals and required linking infrastructure. The beta baseline removes 18 non-terminal recipes and bounds scan and wireless ranges. See [Storage & Logistics](storage-and-logistics.md).

## How do quests work? Is the campaign finished?

FTB Quests owns the planned handcrafted campaign, while SlimeThrone owns a separate repeatable/prestige system. [Quests, Shops & Banking](quests-and-shop.md#which-quest-count) separates the quest records shipped in public Beta V2, the older eight-quest smoke-test profile, and the full campaign target. None establishes the live realm's quest count.

## Is MineColonies required?

It is a major civilization branch and part of TSR's identity, but the design supports parallel character, quest, equipment, magic, boss, and exploration tracks. Final campaign requirements are not claimed before quest authoring.

## Are all bosses or test candidates guaranteed to ship?

No. Base bosses, external boss branches, and optional candidates remain distinct. Candidates must pass their compatibility, balance, performance, and world-generation gates before promotion.

## How does multiplayer progression work?

See [Teams & Claims](teams-and-claims.md) for your first shared build or [First Colony](first-colony.md) for NPC settlements. The permissions design uses LuckPerms, but player access, group rewards, and quest ownership depend on the realm's actual settings.

## Why not add every structure mod?

TSR prioritizes terrain compatibility, generation reliability, density, exploration pacing, and server cost over raw structure count. See [World Generation](world-generation.md).

## What is SlimeThrone Prestige?

It is the pack's authoritative repeatable/prestige and Soul Grade layer. It remains separate from the handcrafted FTB campaign. See [Prestige & Soul Grade](prestige-and-soul-grade.md).

## Where are bugs reported?

Use the repository's [issue forms](https://github.com/lastnahaj/Tensura-Sovereign-Rebirth/issues/new/choose) and include the TSR version, environment, reproduction steps, and sanitized logs.

## Where did the base reference come from?

It is adapted from the official Tensura: Reincarnated Wiki through a revision-tracked MediaWiki API pipeline. See [Upstream Attribution](project/upstream-attribution.md) and [Ingestion Coverage](project/ingestion-coverage.md). Media is imported under the upstream File-page CC BY-SA declaration after checking for per-file exceptions.
