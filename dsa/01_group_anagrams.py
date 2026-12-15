from collections import defaultdict
from typing import List


def group_anagrams(strs: List[str]) -> List[List[str]]:
    groups = defaultdict(list)

    for word in strs:
        count = [0] * 26
        for ch in word:
            count[ord(ch) - ord("a")] += 1
        groups[tuple(count)].append(word)

    return list(groups.values())


if __name__ == "__main__":
    assert sorted(
        [sorted(g) for g in group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])]
    ) == [["ate", "eat", "tea"], ["bat"], ["nat", "tan"]]
    assert group_anagrams([""]) == [[""]]
    assert group_anagrams(["a"]) == [["a"]]
    print("All Group Anagrams tests passed.")

#Automation Test