from collections import defaultdict
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    """Group words that contain the same letters with the same frequencies."""
    # defaultdict creates a new list automatically when a key is first seen.
    groups = defaultdict(list)

    for word in strs:
        # Build a 26-item frequency count for the lowercase English letters.
        count = [0] * 26
        for ch in word:
            count[ord(ch) - ord("a")] += 1
        # Words with matching counts are anagrams, so store them under one key.
        groups[tuple(count)].append(word)

    # Return each group of anagrams while discarding the frequency-key tuples.
    return list(groups.values())


if __name__ == "__main__":
    assert sorted(
        [sorted(g) for g in group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])]
    ) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert group_anagrams([""]) == [[""]]
    assert group_anagrams(["a"]) == [["a"]]
    print("All Group Anagrams tests passed.")

#Automation Test