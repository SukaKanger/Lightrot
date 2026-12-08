# ============================================================================
#  FluffVN seating engine (engine layer)
#  ----------------------------------------------------------------------------
#  Adaptive 1 / 2 / 3 / 4 person layout:
#    * deduped, preserve spoken order
#    * slots centred inside the safe band; group centred as a whole
#    * over capacity (>4) fails explicitly - no silent stacking
#    * outer characters never touch the canvas edge (margin enforced)
#
#  Slot fractions come from the manifest seating block, falling back to the
#  engine defaults below.
# ============================================================================

init -65 python:

    class FVSeatingOverflow(Exception):
        """Raised when more characters are present than the seating capacity.
        Carries the present count and capacity for the QA/headless layer."""
        def __init__(self, present, capacity):
            super().__init__("seating overflow: %d present, capacity %d"
                             % (present, capacity))
            self.present = present
            self.capacity = capacity

    def _fv_slot_fractions(n):
        m = store._fv_manifest or {}
        seat = m.get("seating") or {}
        fracs = (seat.get("slot_fractions") or {}).get(str(n)) \
            or FV_SLOT_FRACTIONS.get(n)
        return fracs

    def fv_seating_capacity():
        m = store._fv_manifest or {}
        seat = m.get("seating") or {}
        return int(seat.get("capacity", FV_SEATING_CAPACITY))

    def fv_seating_plan(char_ids, screen_w, margin=None, gap=None):
        """Return an ordered list of dicts:
            [{"tag", "center_x", "w", "h", "scale"}, ...]
        Dedupes, centres the group, enforces margins.
        Raises FVSeatingOverflow when present > capacity.
        """
        seen = []
        for t in char_ids:
            if t and t not in seen:
                seen.append(t)
        n = len(seen)
        capacity = fv_seating_capacity()
        if n > capacity:
            raise FVSeatingOverflow(n, capacity)

        m = store._fv_manifest or {}
        canvas = m.get("canvas") or {}
        if margin is None:
            margin = float(canvas.get("margin_x", 96))
        if gap is None:
            gap = float(canvas.get("gap_px", 28))

        sizes = {}
        for t in seen:
            th = fv_chr_target_h(t)
            bb = fv_chr_bbox(t)
            if bb:
                _, _, bw, bh = bb
                nat_w = bw * th / float(bh) if bh > 0 else th
            else:
                nat_w = th
            sizes[t] = (nat_w, th)

        nat_w = sum(w for w, _ in sizes.values())
        avail = screen_w - 2.0 * margin
        scale = 1.0
        if nat_w > 0:
            group_avail = avail - gap * max(0, n - 1)
            if group_avail < nat_w:
                scale = group_avail / nat_w

        scaled_w = {t: sizes[t][0] * scale for t in seen}
        total_w = sum(scaled_w.values()) + gap * (n - 1)
        cursor = (screen_w - total_w) / 2.0

        fracs = _fv_slot_fractions(n)
        plan = []
        for i, t in enumerate(seen):
            w = scaled_w[t]
            plan.append({
                "tag": t,
                "center_x": cursor + w / 2.0,
                "w": w,
                "h": sizes[t][1] * scale,
                "scale": scale,
                "slot_fraction": fracs[i] if fracs and i < len(fracs) else None,
            })
            cursor += w + gap
        return plan
