from collections import defaultdict
def group_names(names):
    groups=defaultdict(list)
    for name in names:
        clean=name.strip()
        if clean: groups[clean[0].casefold()].append(clean)
    return dict(groups)
