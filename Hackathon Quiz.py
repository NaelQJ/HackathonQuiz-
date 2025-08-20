from typing import List, Dict, Optional

def find_missing_ranges(frames: List[int]) -> Dict[str, object]:
   
    if not frames:
        return {"gaps": [], "longest_gap": None, "missing_count": 0}

  
    max_frame = frames[0]
    for x in frames:
        if x > max_frame:
            max_frame = x

    present = set(frames)  
    gaps: List[List[int]] = []
    longest_gap: Optional[List[int]] = None
    missing_count = 0

    i = 1
    while i <= max_frame:
        if i not in present:
           
            start = i
            while i <= max_frame and i not in present:
                i += 1
            end = i - 1
            gaps.append([start, end])

           
            length = end - start + 1
            missing_count += length
            if longest_gap is None or length > (longest_gap[1] - longest_gap[0] + 1):
                longest_gap = [start, end]
        else:
            i += 1

    return {"gaps": gaps, "longest_gap": longest_gap, "missing_count": missing_count}


frames = [1, 2, 3, 5, 6, 10, 11, 16]
print(find_missing_ranges(frames))
