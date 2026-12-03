class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        left = 0
        s1_cnt = Counter(s1)
        s2_cnt = defaultdict(int)
        for right in range(len(s2)):
            s2_cnt[s2[right]] += 1
            if (right - left + 1) > len(s1):
                s2_cnt[s2[left]] -= 1
                if s2_cnt[s2[left]] == 0:
                    del s2_cnt[s2[left]]
                left += 1
            if s1_cnt == s2_cnt:
                return True
        return False