---
title: "Mekanism: First Circuit"
description: Connect a Heat Generator to a Metallurgic Infuser and use redstone in the correct slot to make a Basic Control Circuit.
---

# Mekanism: make a Basic Control Circuit

For one circuit, you need a **powered Metallurgic Infuser**, **one osmium ingot** and **two redstone dust**. The redstone goes into the infusion slot on the **left**. The far-right slot can consume the same dust for energy instead.

These are the default recipes for **Mekanism 10.7.19.85**. The [September 20, 2026 client candidate](current-modlist.md) also lists **Mekanism: Generators** at that version. [Check your profile's recipes](recipe-lookup.md) before spending materials.

## Get power to the machine

Already have a compatible power connection? Use it and skip the generator. Otherwise:

1. Craft a **Heat Generator** from Mekanism: Generators and a **Metallurgic Infuser** from core Mekanism. Save the circuit ingredients separately. Both machines also cost osmium in the standard recipes.
2. Place the Infuser directly against the generator's **front output**. This first setup doesn't need a cable. Keep the Infuser's controls accessible.
3. Add furnace fuel such as coal to the Heat Generator. Open the Infuser and check that the energy bar on its right starts filling. If only the generator fills, check its facing and the Infuser's energy input settings.

## Load the Infuser

| Location | For this circuit |
|---|---|
| Far left, beside the infusion gauge | Insert two redstone dust. Each adds 10 units of Redstone. |
| Left of the progress arrow | Insert one osmium ingot. |
| Right of the arrow | Collect one Basic Control Circuit. |
| Far right, beside the energy bar | Leave empty when the generator powers the machine. |

Check the left gauge **before** adding the ingot. You want **20 units of Redstone**. Once the ingot goes in, the machine can start immediately. The result is a component you can use in other recipes. Hover over it in EMI and press **U** to see which machines in your profile need it.

## A full energy bar but no circuit?

- **The infusion gauge is empty:** Dust in the energy slot can charge the machine without adding any Redstone to the recipe. Use the far-left slot.
- **The gauge says Carbon:** The Infuser holds one infusion type at a time. Finish a compatible recipe first or use a separate Infuser. **Dump discards the stored material.**
- **The gauge reads Redstone but progress never starts:** Check the amount, confirm the item is an ingot rather than raw osmium, and clear an incompatible output. Compare the recipe with the one on the server before trying another batch.

If you need sheets instead of circuits, [Create's Mechanical Press](create-workshop.md) uses rotation and doesn't need this power line.

??? info "Mekanism 10.7.19.85 references"
    [Starting power and machines](https://wiki.aidancbrady.com/wiki/Getting_Started) · [Generator output](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/generators/java/mekanism/generators/common/tile/TileEntityGenerator.java#L30-L73) · [Infuser slot layout](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/main/java/mekanism/common/tile/machine/TileEntityMetallurgicInfuser.java#L133-L149) · [Redstone per dust](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/datagen/generated/mekanism/data/mekanism/recipe/chemical_conversion/redstone/from_dust.json) · [Circuit recipe](https://github.com/mekanism/Mekanism/blob/a00109e4856fd38b9c5b3dd7f22ce4a59cd65a80/src/datagen/generated/mekanism/data/mekanism/recipe/control_circuit/basic.json)
