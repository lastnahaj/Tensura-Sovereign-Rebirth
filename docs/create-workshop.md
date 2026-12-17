---
title: "Create: First Press"
description: Set up a hand-powered Mechanical Press, make one sheet and spot alignment or stress problems.
---

# Create: press your first iron sheet

Build one press before you plan a factory. A **Hand Crank**, **Mechanical Press** and **Depot** can turn an iron ingot into a sheet without a belt, water supply or electric generator.

This is the standard **Create 6.0.10** setup from the [September 20, 2026 client candidate](current-modlist.md). [Check your recipes](recipe-lookup.md) before crafting. Your pack may change ingredients or choose another mod's sheet as the output.

## Build the press

1. Place the **Depot** on the floor with two clear blocks above it.
2. Hold the **Mechanical Press**, sneak and right-click the top of the Depot. Check the side view below. The press needs **one full block of air** beneath it. If the press lands on the Depot as an item, retrieve it with an empty hand and place the press against a temporary support at the correct height.
3. Attach the **Hand Crank** to one of the two horizontal faces with a shaft end. Leave the other end free for this test.

| Side view | What belongs there |
|---|---|
| Top | Mechanical Press with the crank on its side |
| Middle | Air, so the press head can come down |
| Bottom | Depot with the ingot on top |

## Run a single item

1. Hold **one** iron ingot, not a stack. Right-click the top of the Depot to set it down.
2. With an empty hand, hold right-click on the crank until the press comes down and rises again.
3. Right-click the Depot with an empty hand. Check that you picked up an **Iron Sheet** or the output shown in your profile's Pressing recipe. Hover over the result and use **U** in EMI to find your next craft.

## If it doesn't press

- **Crank turns but the press doesn't:** Check the shaft ends. The crank must turn the press's horizontal shaft. A connection to the casing won't drive it.
- **The press turns but the ingot stays put:** Look straight down the column. The Depot must sit two block positions below the press. Make sure you selected **Pressing**, not a Basin compacting recipe.
- **The network is overstressed:** Test just the crank and press. At default settings the press uses the crank's entire capacity at the same speed. A second machine needs more capacity.

For continuous rotation, replace the crank with a **Water Wheel** driven by flowing water. Connect its axle to the press with aligned **Shafts**. Use the **Ponder** prompt on the wheel for an in-game demonstration. A [Mekanism Heat Generator](mekanism-workshop.md) supplies electricity, not shaft rotation.

??? info "Create 6.0.10 references"
    [Iron pressing recipe](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/generated/resources/data/create/recipe/pressing/iron_ingot.json) · [Press placement above a Depot](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/content/processing/AssemblyOperatorBlockItem.java#L25-L58) · [Hand Crank and Mechanical Press defaults](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/main/java/com/simibubi/create/AllBlocks.java#L644-L719) · [Create's in-game Ponder instructions](https://github.com/Creators-of-Create/Create/blob/ac0c444d9828da3453ae8cc65338e8de063286fb/src/generated/resources/assets/create/lang/en_us.json)
