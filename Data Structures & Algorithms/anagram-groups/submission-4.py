class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        grouped_anagrams = collections.defaultdict(list)

        for word in strs:

            key = [0]*26

            for char in word:
                index = ord(char) - ord('a')

                key[index] += 1
            
            grouped_anagrams[tuple(key)].append(word)
        
        return list(grouped_anagrams.values())
        