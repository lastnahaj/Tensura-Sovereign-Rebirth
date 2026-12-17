---
title: "Find a Recipe: EMI & JEI"
description: Find how to make an item, what uses it, and which machine or workstation the recipe needs.
---

# Find a recipe with EMI and JEI

**Want to make something?** Hover over the result and press **R**. **Already have it?** Press **U** to see what you can make with it. These are EMI's default keys. Use the bindings in your profile if they differ.

The [September 20, 2026 client candidate](current-modlist.md) lists **EMI 1.1.24** and **Just Enough Items 19.32.0.359**. With both installed, EMI normally shows the interface and includes recipes from JEI. Seeing one item list is expected. The snapshot doesn't establish which mods your server requires.

## Work backward from the item you want

1. Open your inventory. Click the recipe search box or press **Ctrl + F**. Try `@create press` to narrow the list to matching Create entries. Without the `@` filter, `press` searches across mods.
2. Move focus out of the search box. Hover over **Mechanical Press** in the item list and press **R**. Check the recipe category first. A crafting grid tells you how to make the machine, not how to run it.
3. Hover over a missing ingredient, such as **Andesite Casing**, and press **R** again. **Backspace** takes you back one screen. Press **A** on an item in the list to save it to Favorites; press **A** there again to remove it.
4. Clear the search and look up **Iron Sheet**. Check for a **Pressing** recipe and compare its input with what you have. If your profile changes the result, start from the iron ingot instead and use **U**.

!!! tip "Plan a larger build"
    On a recipe, choose **View Recipe Tree** if available. Select an ingredient node to choose how to make it. If several routes exist, pick the one you have equipment for before counting materials. The tree is a shopping list, not proof that every step is unlocked.

## When the result looks wrong

| What you see | What to check |
|---|---|
| The whole item list is gone | With your inventory open, try EMI's **Ctrl + O** visibility toggle once. Check EMI’s binding if nothing changes. |
| Letters appear instead of a recipe | The search box still has focus. Move focus out of it, then hover over the item again. |
| A guide shows an item but no recipe appears | Clear the filter and look for the same item from another mod. Check [TSR's storage restrictions](storage-and-logistics.md) and the quest you're on. Don't add another mod to force a match. |
| The server rejects a displayed recipe | Record the pack file, item, category and exact inputs for [troubleshooting](troubleshooting.md). |

**Try it:** [Press an iron sheet](create-workshop.md) · [Make a control circuit](mekanism-workshop.md) · [Find your first colony supplies](first-colony.md)

??? info "Controls and compatibility"
    [EMI's JEI compatibility notes](https://www.curseforge.com/minecraft/mc-mods/emi) · [EMI 1.1.24 key bindings](https://github.com/emilyploszaj/emi/blob/322171ee1d85cb1809bb7afd23d432b685756247/xplat/src/main/java/dev/emi/emi/config/EmiConfig.java#L355-L397) · [Search prefixes](https://github.com/emilyploszaj/emi/blob/322171ee1d85cb1809bb7afd23d432b685756247/xplat/src/main/java/dev/emi/emi/search/QueryType.java) · [Recipe tree controls](https://github.com/emilyploszaj/emi/blob/322171ee1d85cb1809bb7afd23d432b685756247/xplat/src/main/resources/assets/emi/lang/en_us.json#L242-L267)
