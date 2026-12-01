# Sources, licenses and setup behavior

| Source | Pinned revision | Treatment |
|---|---|---|
| [Epic official Unreal skills](https://github.com/epicgames/unreal-engine-skills-for-claude-code-plugin) | 0e27bde2b55c5d3f6948532f4296aaa3654d8f4b | MIT; existing3.1.2 plugin inspected. One compact Codex `unreal-mcp` adapter; upstream refs/license retained in existing Epic reference home. No second MCP. |
| [Oleg community adaptation](https://github.com/Oleg-Soroko/unreal-engine-skills-for-codex-plugin) | f0fa5197aae4d35d8683f07ddc44638165f71bfb | Unofficial; context-hook PowerShell/Python reviewed. Not installed/executed. Codex uses AGENTS/context/skills instead. |
| [quodsoler skills](https://github.com/quodsoler/unreal-engine-skills) | f3742d7b688690810df369802b90430324e380b9 | MIT,31 actual skill directories; UE5.8 guidance. Twelve relevant guides retained with licenses: four new adapters, eight guides merged into existing owners. No blanket install. |
| [Reference to Game](https://github.com/gokayfem/reference-to-game) | 6a00e491f578bbfcbdba45f0c7bddf4693016e61 | MIT; existing0.1.0 plugin reused, Unreal-specific shared adapter promoted. No browser-game/generative path. |
| EL4CTEO Blender agent skills | existing package1.3.3 / skill metadata1.2.0 | MIT retained;28 existing canonical skills, no duplicate library. New discovery and isolated environment/fixture checks, not a rerun of historical79/79. |
| mcp-for-blender | bundled2.3.1 wheel | Local server/add-on/safe-mode source inspected before setup. Pinned client in project-local venv;31 resolved dependencies frozen. Telemetry disabled; safe mode on; existing loopback9876 only. |

No Claude permission hooks, plugin install commands or user credentials were copied to Codex. User-level Codex config, Claude plugin registrations and existing `.mcp.json` were preserved. Project `.codex/config.toml` keeps existing Epic entry and adds Nwiro Integration Kit + Blender client. It does not configure a second Unreal server. Blender is an stdio client forwarding to the existing add-on endpoint, not a new listener.

The first uvx Blender attempt failed because no interpreter was selected in Codex's environment; an explicit interpreter plus offline cache then lacked the package. A reviewed bundled wheel and isolated runtime resolved client startup. This does not resolve the non-Blender endpoint on9876. No port owner was killed, no firewall/authentication setting weakened, and no add-on installed into a user scene.

Public GitHub delivery contains authored Markdown/JSON summaries and source links only. It excludes engine/vendor source, purchased uasset/umap/FBX/mesh/texture data, reference images, credentials, local raw tool catalogs and videos. License notices accompany local imported MIT guides. NoAI raw content was not provided to any generative image/video/3D service.

Project writes use an explicit allowlisted documentation/skill/config manifest with verified file backups and SHA-256. Production content and game settings are excluded. No game asset was directly binary-edited. `Saved/` evidence, isolated synthetic FBX and diagnostic tools are the only new test artifacts. The full local rollback manifest retains prior content and lists newly created files.
