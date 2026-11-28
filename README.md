# Silences — Minecraft 1.21.11 Fabric Mod

This repository is the home of the **Silences** mod source.

## Target
- Minecraft Java Edition **1.21.11**
- Fabric Loader **0.20.1+**
- Java **21**
- Fabric API **0.141.6+1.21.11**

## Source package
Upload the generated `Silences-1.0.0-source.zip` archive to the repository root. The GitHub Actions workflow will extract the project folder and build it.

Expected archive layout:
`Silences-1.0.0/build.gradle`
`Silences-1.0.0/src/main/java/`
`Silences-1.0.0/src/main/resources/`

## Build
Every push and manual workflow dispatch runs the Gradle build. A successful build uploads the remapped mod JAR as a workflow artifact named `silences-minecraft-1.21.11`.

Go to **Actions → Build Silences Mod → latest successful run → Artifacts** to download it.

## Important
The project has not yet been confirmed by a successful GitHub Actions compile or an in-game multiplayer test. Treat the first build as a compile verification step; fix any reported errors before using it on a live SMP.
