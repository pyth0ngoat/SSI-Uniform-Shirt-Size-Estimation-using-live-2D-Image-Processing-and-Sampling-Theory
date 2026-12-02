import json

def merge_classes(band_names, band_counts, min_class_n=10):
    bands = [[b] for b in band_names]
    counts = list(band_counts)
    
    while True:
        if all(c >= min_class_n for c in counts):
            break
        if len(counts) <= 1:
            break
            
        min_count = min(counts)
        if min_count >= min_class_n:
            break
            
        idx = counts.index(min_count)
        
        left_idx = idx - 1
        right_idx = idx + 1
        
        if left_idx >= 0 and right_idx < len(counts):
            if counts[left_idx] <= counts[right_idx]:
                merge_with = left_idx
            else:
                merge_with = right_idx
        elif left_idx >= 0:
            merge_with = left_idx
        else:
            merge_with = right_idx
            
        i, j = min(idx, merge_with), max(idx, merge_with)
        counts[i] += counts[j]
        del counts[j]
        bands[i].extend(bands[j])
        del bands[j]
        
    status = "NO_VALID_TARGET" if len(counts) == 1 else "SUCCESS"
    
    mapping = {}
    if status == "SUCCESS":
        for b_group in bands:
            group_name = "_".join(b_group)
            for b in b_group:
                mapping[b] = group_name
    else:
        for b_group in bands:
            for b in b_group:
                mapping[b] = "NO_VALID_TARGET"
                
    return {
        "status": status,
        "mapping": mapping,
        "counts_before": list(band_counts),
        "counts_after": counts
    }

print(merge_classes(["32-34", "36-38", "40-42", "44-46"], [7, 20, 13, 3]))
