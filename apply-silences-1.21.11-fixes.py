#!/usr/bin/env python3
"""Apply the Mojang-mappings API updates required by Minecraft 1.21.11."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else "Silences-1.0.0")
source = root / "src"
if not source.is_dir():
    raise SystemExit(f"Source directory not found: {source}")

changed = []
for path in source.rglob("*.java"):
    text = path.read_text(encoding="utf-8")
    original = text
    replacements = (
        ("import net.minecraft.resources.ResourceLocation;", "import net.minecraft.resources.Identifier;"),
        ("ResourceLocation.fromNamespaceAndPath", "Identifier.fromNamespaceAndPath"),
        ("ResourceLocation id = Identifier.fromNamespaceAndPath", "Identifier id = Identifier.fromNamespaceAndPath"),
        (".dimension().location()", ".dimension().identifier()"),
        ("key.location()", "key.identifier()"),
        ("player.serverLevel()", "((ServerLevel) player.level())"),
        ("inventory.owner.serverLevel()", "((ServerLevel) inventory.owner.level())"),
        ("player.getGameProfile().getName()", "player.getScoreboardName()"),
        ("inventory.owner.getGameProfile().getName()", "inventory.owner.getScoreboardName()"),
        ("owner.getServer() != null", "((ServerLevel) owner.level()).getServer() != null"),
        (".getMaxBuildHeight()", ".getMaxY()"),
        (".getMinBuildHeight()", ".getMinY()"),
        ("entity.setSecondsOnFire(5);", "entity.igniteForSeconds(5.0F);"),
        ("entity.setSecondsOnFire(8);", "entity.igniteForSeconds(8.0F);"),
        ("bolt.moveTo(impact.getX() + 0.5, impact.getY(), impact.getZ() + 0.5);",
         "bolt.setPos(impact.getX() + 0.5, impact.getY(), impact.getZ() + 0.5);"),
        ("warden.moveTo(spot.x, spot.y, spot.z, player.getYRot(), 0.0F);",
         "warden.snapTo(spot.x, spot.y, spot.z, player.getYRot(), 0.0F);"),
        ("SoundEvents.GENERIC_EXPLODE,", "SoundEvents.GENERIC_EXPLODE.value(),"),
        ("source -> source.hasPermission(2)", "Commands.hasPermission(Commands.LEVEL_GAMEMASTERS)"),
    )
    for old, new in replacements:
        text = text.replace(old, new)

    if path.name == "AbilityService.java":
        text = text.replace(
            "import net.minecraft.core.particles.ParticleTypes;",
            "import net.minecraft.core.particles.ParticleTypes;" + chr(10) + "import net.minecraft.core.particles.PowerParticleOption;",
        )
        text = text.replace(
            "import net.minecraft.world.entity.monster.Warden;",
            "import net.minecraft.world.entity.monster.warden.Warden;",
        )
        text = text.replace(
            "ParticleTypes.DRAGON_BREATH,",
            "PowerParticleOption.create(ParticleTypes.DRAGON_BREATH, 1.0F),",
        )

    if path.name in {"SilenceDataStore.java", "VaultStorage.java"}:
        text = text.replace(
            "import net.minecraft.server.level.ServerPlayer;",
            "import net.minecraft.server.level.ServerLevel;" + chr(10) + "import net.minecraft.server.level.ServerPlayer;",
        )

    if text != original:
        path.write_text(text, encoding="utf-8")
        changed.append(path.relative_to(root).as_posix())

checks = {
    "src/main/java/com/silences/item/SilenceItems.java": ["ResourceLocation id ="],
    "src/main/java/com/silences/ability/AbilityService.java": [
        "import net.minecraft.world.entity.monster.Warden;",
        "player.serverLevel()", ".dimension().location()", "setSecondsOnFire(",
    ],
    "src/main/java/com/silences/command/SilenceCommands.java": ["source.hasPermission("],
}
for rel, needles in checks.items():
    path = root / rel
    content = path.read_text(encoding="utf-8")
    for needle in needles:
        if needle in content:
            raise SystemExit(f"Compatibility fix incomplete: {rel} still contains {needle!r}")

print("Applied Minecraft 1.21.11 compatibility fixes to:")
for rel in changed:
    print(f" - {rel}")
