def get_package_name():
    return __package__


def action_fcurves(action, slot):
    """All animation curves of one slot. Blender 5 removed Action.fcurves."""
    curves = []
    if action is None or slot is None:
        return curves
    for layer in action.layers:
        for strip in layer.strips:
            bag = strip.channelbag(slot)
            if bag is not None:
                curves += list(bag.fcurves)
    return curves
