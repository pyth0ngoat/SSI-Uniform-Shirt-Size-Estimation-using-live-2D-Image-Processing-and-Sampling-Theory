import json
def merge_classes(band_names, band_counts, min_class_n=10):
    bands = list(band_names)
    counts = list(band_counts)
    
    mapping = {b: b for b in bands}
    
    while True:
        if all(c >= min_class_n for c in counts):
            break
        if len(counts) <= 1:
            break
            
        # find the band with the smallest count below min_class_n
        # ties: the lower size (which means the earlier index, since bands are sorted)
        min_count = min(counts)
        if min_count >= min_class_n:
            break
            
        idx = counts.index(min_count)
        
        # merge it with its adjacent band that has the smaller count
        # ties: toward the lower size
        left_idx = idx - 1
        right_idx = idx + 1
        
        merge_with = -1
        if left_idx >= 0 and right_idx < len(counts):
            if counts[left_idx] <= counts[right_idx]:
                merge_with = left_idx
            else:
                merge_with = right_idx
        elif left_idx >= 0:
            merge_with = left_idx
        else:
            merge_with = right_idx
            
        # merge idx and merge_with
        # The new band name should probably just be something like 'merged_class'. 
        # But wait, what does the prompt say?
        # Expected: Boys bands [7,20,13,3] -> classes [27, 16], Girls bands [18,4,4,0] -> NO_VALID_TARGET
        # Wait, if counts are merged, they form a new combined class.
        # Let's say band names are "32-34", "36-38", etc. 
        # If we just track which original band goes to which merged group.
        # Actually, if we merge two adjacent groups, say groups at i and j (where i < j).
        # We can just join their names or keep a list of original bands in each merged group.
        print(f"Merging {idx} (count {counts[idx]}) with {merge_with} (count {counts[merge_with]})")
        
        i, j = min(idx, merge_with), max(idx, merge_with)
        counts[i] += counts[j]
        del counts[j]
        bands[i] = bands[i] + "+" + bands[j]
        del bands[j]
        
    if len(counts) == 1:
        return {"result": "NO_VALID_TARGET"}
        
    return {"bands": bands, "counts": counts}

print(merge_classes(["B1", "B2", "B3", "B4"], [7, 20, 13, 3]))
print(merge_classes(["B1", "B2", "B3", "B4"], [18, 4, 4, 0]))
print(merge_classes(["B1", "B2", "B3", "B4"], [16, 4, 4, 0]))
print(merge_classes(["B1", "B2", "B3", "B4"], [30, 30, 30, 30]))

