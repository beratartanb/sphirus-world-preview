# 0002 One gameplay camera owner: AC_Sph_Camera
Status: ACCEPTED   Date: 2026-11-12 (director states added 2026-12-01)   Recorded by: Claude (from capability-map)

All gameplay camera behaviour (follow, look priority, director states, Mood/profile framing, traversal framing, Black Eye shakes/handheld, collision last) lives in `AC_Sph_Camera`. Features steer it through its inputs (state, Mood, profile, TravKind); no feature adds its own spring arm, camera modifier or view-target writer. Evidence: `Docs/AssetRegistry/capability-map.md` camera row, `Docs/Camera/organic-camera-director.md`. Candidate experiments (`AC_RehabCamera` in the playable candidate) are isolated alternatives until promoted.
