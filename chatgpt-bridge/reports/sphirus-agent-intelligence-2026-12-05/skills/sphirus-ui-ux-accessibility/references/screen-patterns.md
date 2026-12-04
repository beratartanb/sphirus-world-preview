# Screen patterns for SPHIRUS (design guidance; nothing here is implemented)

Each pattern: the player question, the preferred presentation, focus/input model, game-time behaviour, risks.

| Screen | Player question | Presentation | Focus / input | Game time | Risks |
|---|---|---|---|---|---|
| Main menu | "Where am I, continue?" | live in-world scene (house at dusk, refuge reveal) with few text items; Continue first | vertical list, default focus Continue | menu world | splash of options; loud logo animation |
| Pause | "What now / settings / quit" | dimmed world + compact list; world stays visible | list; Back resumes | paused | input or camera not restored on resume |
| Inventory | "What do I carry, what can I do with it?" | diegetic satchel/table layout or minimal grid of real item renders; detail panel on focus | grid with predictable directional nav; inspect = rotate model | paused or slowed (decide per design) | web card grid; tiny icons; deep sub-menus |
| Mask selection | "Which mask, what does it do?" | quick swap (tap) + hold-ring of owned masks as real rendered models; name + one verb; full comparison at `BP_GR_MaskBench` | right stick / mouse direction with digital alternative (D-pad, 1-6, wheel); release selects, centre or Back cancels | real time or slight slow-mo, decided with gameplay | ring blocks camera look; selection by colour only; mask equip gesture locking movement |
| Skill tree / abilities | "What can I grow next and why?" | an object in the world (carved board, notebook) rather than an abstract node graph; few nodes, clear prerequisites | node-to-node directional nav, focus shows cost/prereq | paused | dense node webs; unreadable lines |
| Interaction prompts | "Can I interact, with which button?" | small in-world prompt near the object, appears only in range and facing; fades with distance | device glyph; hold progress for hold actions | real time | prompts fighting camera framing; prompt spam |
| Quest / progress | "What was I doing?" | journal/notebook page on demand; brief diegetic reminder on resume | tabbed pages, Back | paused | permanent objective HUD; waypoint clutter |
| HUD | "Am I okay?" | none by default; contextual and temporary (damage vignette, breath, held-item count) | — | real time | always-on bars, minimap/compass by habit |
| Diegetic / world UI | read the world itself | signs, notes, light, sound, character body language and animation carry state | — | real time | readability: test at gameplay distance and lighting |

Architecture notes for implementation time:
- One UI layer stack (CommonUI activatable widgets if adopted by ADR, otherwise a single owner managing layers); the PlayerController/UI subsystem owns mapping-context changes.
- Screens read state from owners via events (mask owner, inventory owner, quest/SF owner) and send requests; no gameplay decisions in widgets.
- Data-driven content (data assets / tables for masks, items, skills, quest text) so design iteration does not touch widget logic.
