# Pattern Matching in Strings

"""🧠 Goal: Learn how to find a substring (pattern) inside a larger string (text).
📘 Example

Text → "ababcabcabababd"
Pattern → "ababd"

We need to find where pattern appears inside the text.
"""




# 1️⃣ Naive (Brute Force) Approach
"""We slide the pattern over the text one character at a time
and check if all characters match.
हर position से pattern को text पर रखकर check करते हैं
कि सारे letters match करते हैं या नहीं।"""


def naive_search(text , pattern):
    print(f"searching '{pattern}' in '{text}'")
    n , m =len(text) ,  len(pattern)

    for i in range(0 , n - m +1):
        print(f"checking from index {i}")
        match = True
        for j in range(0 , m ):
            if text[i+j] != pattern[j]:
                match=False
                print(f"Mismatch at text[{i+j}] = '{text[i+j]}'")
                break
        if match:
            print(f"found at index{i}")
    print("search complete !")

naive_search("abcaaaabcd" ,"abcd")

"""
class NaiveSearch {
    public static void search(String text, String pattern) {
        int n = text.length(), m = pattern.length();
        System.out.println("🔍 Searching '" + pattern + "' in '" + text + "'");
        for (int i = 0; i <= n - m; i++) {
            int j;
            for (j = 0; j < m; j++) {
                if (text.charAt(i + j) != pattern.charAt(j))
                    break;
            }
            if (j == m)
                System.out.println("✅ Found at index " + i);
        }
    }

    public static void main(String[] args) {
        search("ababcabcabababd", "ababd");
    }
}"""






# 2️⃣ KMP Algorithm (Efficient Way)
"""KMP avoids re-checking characters we already know matched.
It precomputes a LPS (Longest Prefix Suffix) array to skip unnecessary comparisons.
KMP में हम पहले एक helper array बनाते हैं जो बताता है कि कितना हिस्सा पहले से match हुआ है,
ताकि बार-बार उसी को फिर से ना check करना पड़े।"""


print("\n\n KMP SEARCH \n\n")

def compute_lps(pattern):
    lps = [0] * len(pattern)
    length = 0
    i = 1
    while i < len(pattern):
        if pattern[i] == pattern[length]:
            length+=1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i+=1
    return lps



def kmp_search(text , pattern):
    print(f"kmp search for '{pattern}' , in '{text}'")
    n , m = len(text) , len(pattern)
    lps = compute_lps(pattern)
    i = j = 0

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            print(f"found at index{i - j}")
            j = lps[j-1]
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j-1]
            else:
                i +=1

kmp_search("ababcabcabababd", "ababd")
