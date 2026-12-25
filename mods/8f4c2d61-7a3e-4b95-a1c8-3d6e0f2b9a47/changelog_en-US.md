## Auto Work (C#) 0.17.1-r.1 (2026-12-25)

This release syncs upstream 0.17.1 and includes the 0.17.0 and 0.17.1 changes.

- Added a selectable torch list: choose which torch item IDs should be used first in Mod Configuration; leaving it empty preserves the previous behavior.
- The platform-tower house builder and arena platform builder can now run alongside auto fishing and auto tree chopping. The house builder still has priority over the arena builder.
- The active-feature counter now includes potions, arena platforms, attraction and torches; the Close All row turns off the panel features together.
- Fixed panels continuing to follow after touch or mouse release outside the panel, and fixed instant position or target offsets after a zoom or window-size change.
- Categorized storage now keeps filling other stacks or chests when a stack is only partially stored, and skips a problematic item instead of stopping the whole trip.
- Failed torch placements are retried after four seconds instead of being avoided for the rest of the session, and fallback placement no longer replaces existing blocks.
- Upstream 0.17.1 itself is an internal cleanup with no behavior changes.

For Terraria 1.4.6 (301763). Original mod by 小绿. Mobile localization and maintenance by 柠版泰拉启动器.
