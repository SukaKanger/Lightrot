# ============================================================================
#  FluffVN bust / avatar composition (engine layer)
#  ----------------------------------------------------------------------------
#  The bust uses an INDEPENDENT anchor and crop from the manifest. It is not
#  cut from the full body by a proportional 0.75 scale, and it is not pinned
#  to a top-left corner. Resolution changes only rescale the numbers stored in
#  the manifest; the composition here stays fixed.
# ============================================================================

init -65 python:

    FV_BUST_BOX = 232  # avatar card inner square, px

    def fv_bust_crop(char_id, expr=None):
        """Independent bust crop in source px: (x, y, w, h). None if unknown."""
        b = fv_chr_bust(char_id, expr)
        if not b:
            return None
        crop = b.get("crop_source_px")
        return tuple(crop) if crop else None

    def fv_bust_anchor(char_id):
        """Face centre in normalized source coordinates [x, y]."""
        b = fv_chr_bust(char_id)
        if not b:
            return [0.5, 0.5]
        return b.get("anchor_norm", [0.5, 0.5])

    def fv_bust_spec(char_id, expr=None):
        """Full spec for the HUD avatar card:
            {"crop", "fit", "box", "anchor_norm"}
        """
        b = fv_chr_bust(char_id, expr) or {}
        return {
            "crop": fv_bust_crop(char_id, expr),
            "fit": b.get("fit", "cover"),
            "box": FV_BUST_BOX,
            "anchor_norm": b.get("anchor_norm", [0.5, 0.5]),
        }
