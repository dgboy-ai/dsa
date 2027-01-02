# Revision Log — `01_arrays_hashing`

---

## Problem 1: Valid Anagram (`p01_valid_anagram.py`)

### 1. Question
Given two strings `s` and `t`, return `True` if `t` is an anagram of `s` (same characters with the exact same frequencies, just rearranged), and `False` otherwise.

### 2. My Approach
- Built two frequency dictionaries (`sen1` for `s`, `sen2` for `t`) by looping through each string and counting character occurrences.
- Checked if `len(sen1) == len(sen2)`.
- Looped through each character key in `sen1` and verified it exists in `sen2` with the same count (`sen1[i] == sen2[i]`).

### 3. Mistakes & Techniques Learned
- **Mistake 1:** Used `for i in range(len(sen1)):` which loops over integer indices (`0, 1, 2...`) instead of dictionary keys, causing `KeyError`.
- **Mistake 2:** Accidentally wrote `i = 1` inside the dictionary loop, overwriting the character key.
- **Mistake 3:** Checked `sen1[i] == sen2[i]` before `i in sen2` (short-circuiting matters: always check `key in dict` first to avoid `KeyError`).
- **Mistake 4:** Forgot to handle different lengths (`s = "a"`, `t = "ab"`), which was fixed by checking `len(sen1) == len(sen2)` (or `len(s) == len(t)` upfront).
- **Technique Learned:** Frequency Map (Hashing) + iterating directly over `dict` keys.

### 4. Time & Space Complexity
- **Time Complexity:** $O(N)$ — single pass over `s`, single pass over `t`, single pass over keys.
- **Space Complexity:** $O(N)$ (or $O(1)$ if alphabet is fixed at 26 lowercase letters).

### 5. Conclusion
Whenever a problem asks to compare character/element frequencies or check rearrangements/permutations, use a **Frequency Map (Hash Map)** for $O(N)$ time instead of sorting ($O(N \log N)$). Always check lengths first and check `key in dict` before accessing `dict[key]`.

---

## Lecture 1 Notes: Problem-Solving Patterns & Python Tricks (*Cloud X Berry*)

### 1. Clue → Pattern Mapping ("What is the problem hinting at?")
| Clue in Problem | What It Hints At |
| :--- | :--- |
| `"sorted"` | Two pointers, Binary search |
| `"in a row"` | Sliding window |
| `"at most k"` | Sliding window with a counter |
| `"one pass"` | One loop, $O(N)$ |
| `"don't use division"` | Prefix and suffix products |

### 2. Core Workflow
- Do a tiny example **by hand on paper first**, then translate what your hand did directly into code (e.g., checking `"seen it!"` → `seen = set()`).

### 3. Known Tricks *(Learn once, recognize in interviews)*
- Fast and slow pointers
- Kadane's best sum
- Boyer-Moore Majority vote

### 4. Python Trick: `dict.get(key, default)`
Replaces 4 lines of `if/else` with 1 line:
```python
d[key] = d.get(key, 0) + 1
```
If `key` exists, returns its value + 1; if not, returns `0` (no `KeyError`) + 1.

### 5. 4-Step Problem-Solving Workflow
1. Make up one small example.
2. Solve it by hand on paper (no code yet).
3. Brute force, say the work (*"about n × n checks"*).
4. Spend 20 to 30 minutes to find a faster solution.

### 6. Edge Cases & Retention
- Always test edge cases yourself: empty input (`[]`), one item (`[7]`), repeated values (`[2, 2, 2]`), and negative numbers (`[-3, 5, -3]`).
- Re-solve the problem on a **blank page** 3–4 days later without looking.

### 7. Overall Plan
- **17 patterns** (one per module) + **6 steps** for every problem + **try it yourself** before watching.
- In an interview on an unseen problem: identify which of the 17 patterns fits → run through the 6 questions → code & test edge cases.

---

## Lecture 2 Notes: Big O & Hidden Loops

### Watch for Hidden Loops in Python Built-ins
| Operation | Time Complexity | Note |
| :--- | :--- | :--- |
| `if x in my_list:` | $O(N)$ | Use a `set` for $O(1)$ lookup |
| `max(nums)` | $O(N)$ | Scans the whole list |
| `my_list.sort()` | $O(N \log N)$ | Timsort |
| `my_list.append(x)` | $O(1)$ | Amortized |

- **Trap:** Putting an $O(N)$ hidden loop inside a `for` loop silently turns your code into $O(N^2)$ and causes **TLE** on hidden test cases.
- **Amortized $O(1)$:** `list.append()` occasionally resizes, but averaged over many calls it is $O(1)$ per append.

### List Moves That Catch People
| Operation | Time Complexity | Why |
| :--- | :--- | :--- |
| `pop(0)` / `insert(i, x)` | $O(N)$ | Shifts all elements after index |
| `pop()` | $O(1)$ | Removes from end |
| `nums[a:b]` | $O(k)$ | Copies a slice of size $k$ |

---

## Module 1 Recap: The 6 Questions to Ask
- **Q1: Over and over** — What work is being repeated?
- **Q2: Remember** — What do I need to store/remember?
- **Q3: Hinting** — What pattern do the problem clues hint at?
- **Q4: By hand** — Can I solve a tiny example on paper first?
- **Q5: Already know** — Does a known trick/algorithm fit?
- **Q6: Stay true** — What invariant/condition must stay true?

---

## Module 2 Checklist: Arrays & Hashing (8 Problems)
- [x] 1. Contains Duplicate
- [x] 2. Valid Anagram (`p01_valid_anagram.py`)
- [x] 3. Two Sum
- [x] 4. Group Anagrams
- [ ] 5. Top K Frequent Elements
- [ ] 6. Product of Array Except Self
- [ ] 7. Encode & Decode Strings
- [ ] 8. Longest Consecutive Sequence

---

## Module 2 Lecture Notes: Dictionaries (Hash Maps) & Sets

### `dict` (Hash Map)
- **Set / Update:** `d[key] = value`
- **Check key:** `key in d` ($O(1)$)
- **Safe lookup:** `d.get(key, default)` (returns default if missing, no `KeyError`)

### `set` (Keys only, no values)
- Answers one question in $O(1)$: *"Is this here or not?"*
- **Syntax:** `s = set()`, `s.add(x)`, `x in s`, `s.remove(x)`

### How Hash Maps Work ("Same key, same box")
- A hash function converts a key (e.g., `hash("Sam")`) into an array index (box), so it opens 1 box directly instead of scanning all items.
- **$O(1)$ on average** (whether 10 keys or 1,000,000 keys, ~1 step):
  - **Add:** `contacts["Sam"] = val` → $O(1)$ on average
  - **Find:** `contacts["Sam"]` → $O(1)$ on average
  - **Remove:** `del contacts["Sam"]` → $O(1)$ on average

### Why We Say "$O(1)$ on average" (Hash Collisions)
- Sometimes two different keys (e.g., `"Ava"` and `"Priya"`) hash to the exact same box. Python handles this, so it's $O(1)$ *on average* (worst case $O(N)$ if everything collided, though rare).

### Rule About Keys: "A key can't change" (Must be Immutable)
- **Allowed keys:** Numbers (`42`), Strings (`"Sam"`), Tuples (`(1, 2)`).
- **Why a `list` CANNOT be a key:**
  - Lists are mutable (can change in-place). If `x = [1, 2]` is stored in box 5 and later mutated with `x.append(3)`, `hash([1, 2, 3])` points to box 1 (wrong box!), stranding the old entry.
  - *Note:* `(1, 2)` and `(1, 2, 3)` are two different keys (different boxes is expected). Tuples cannot be mutated in-place, so they are safe as keys.

```python
spots = {}
spots[(1, 2)] = "home"   # WORKS (tuple is immutable)
spots[[1, 2]] = "home"   # CRASHES -> TypeError: unhashable type: 'list'
```

---

## 4 Ways to Use a Hash Map / Set in Problems

### 1. "Have I seen this?" (Duplicate / Membership check)
```python
seen = set()
for x in items:
    if x in seen:
        return True
    seen.add(x)
```
*Example:* `items = [4, 9, 7, 9]` → sees `9` again → `True`.

### 2. "How many times?" (Frequency Map)
```python
# Manual
count = {}
for x in items:
    count[x] = count.get(x, 0) + 1

# Shortcut using collections.Counter
from collections import Counter
count = Counter(items)
```
*Example:* `items = [4, 9, 7, 9]` → `{4: 1, 9: 2, 7: 1}`.  
*Note:* `collections` is part of Python's standard library — **100% allowed** in TCS iON, Infosys, HackerRank, and LeetCode. Just import it at the top.

### 3. "Where did I see it?" (Store Index)
```python
where = {}
for i, x in enumerate(items):
    where[x] = i
```
*Example:* `items = [5, 8, 2, 7, 8]` → `{5: 0, 8: 4, 2: 2, 7: 3}` (stores the latest index of each element; used in **Two Sum**).

---

## Python `collections` Module Breakdown (With Interview Examples)

### 1. `Counter` (Frequency Counter)
- **What it does:** Counts occurrences of every element in a list/string in 1 line.
- **Key methods:** `Counter(items)`, `c.most_common(k)` (top $k$ frequent).
- **Question Example:** *Top K Frequent Elements / Valid Anagram*
```python
from collections import Counter
c = Counter("anagram")          # {'a': 3, 'n': 1, 'g': 1, 'r': 1, 'm': 1}
top2 = c.most_common(2)         # [('a', 3), ('n', 1)]
```

### 2. `defaultdict` (Auto-Initializing Dictionary)
- **What it does:** Automatically creates a default value (like `[]` or `0`) if a key is missing, so you never get a `KeyError`.
- **Question Example:** *Group Anagrams*
```python
from collections import defaultdict
groups = defaultdict(list)
for word in ["eat", "tea", "tan"]:
    key = "".join(sorted(word))
    groups[key].append(word)    # no `if key not in groups:` needed!
```

### 3. `deque` (Double-Ended Queue)
- **What it does:** $O(1)$ append and pop from **both** ends (`append`, `pop`, `appendleft`, `popleft`). Unlike `list.pop(0)` which is $O(N)$.
- **Question Example:** *BFS in Trees/Graphs / Sliding Window Maximum*
```python
from collections import deque
q = deque([1, 2, 3])
q.append(4)                     # [1, 2, 3, 4]
first = q.popleft()             # 1 (in O(1) time!)
```

### 4. `OrderedDict` (Insertion Order + Move-to-End)
- **What it does:** Remembers insertion order and lets you move keys to either end in $O(1)$ using `move_to_end(key)` and `popitem(last=False)`.
- **Question Example:** *LRU Cache*
```python
from collections import OrderedDict
cache = OrderedDict()
cache["a"] = 1
cache["b"] = 2
cache.move_to_end("a")          # "a" is now most recently used
cache.popitem(last=False)       # removes "b" (oldest) in O(1)
```

### Time Complexities of `collections`
| Tool | Operation | Time Complexity |
| :--- | :--- | :--- |
| `Counter(items)` | Build | $O(N)$ (`most_common(k)` is $O(N \log k)$) |
| `defaultdict` | Lookup / Insert | $O(1)$ on average |
| `deque` | `popleft()` / `appendleft()` | $O(1)$ (faster than `list.pop(0)` $O(N)$) |
| `OrderedDict` | `move_to_end()` / `popitem()` | $O(1)$ on average |

---

## Lecture 3 Notes: Grouping, Caching & How to Spot Hash Map Problems

### 4th Way to Use a Hash Map: "Group it" (`dict` of `list`s)
- **Question:** *"Show me all of Priya's orders together."* → `defaultdict(list)`
```python
from collections import defaultdict

orders = defaultdict(list)
orders["Priya"].append(25.00)
orders["Priya"].append(18.00)
# orders["Priya"] -> [25.00, 18.00]
```

### Caching (Memoization)
Store expensive lookup results in a `dict` so the next call is instant ($O(1)$):
```python
cache = {}

def get_product(id):
    if id in cache:
        return cache[id]            # instant (from cache)
    details = slow_lookup(id)       # slow 1st call
    cache[id] = details
    return details
```

### How to Spot Which Hash Map Pattern to Use
| Words in the Problem | Pattern to Use |
| :--- | :--- |
| `"duplicate, appears twice"` | **Seen it?** (`set`) |
| `"unique"` | **Seen it?** (`set`) |
| `"most frequent"` | **Count it** (`dict` / `Counter`) |
| `"same letters"` | **Count it** (`dict` / `Counter`) |
| `"two numbers that add up to"` | **Where was it?** (`dict` storing index) |
| `"grouped together, same category"` | **Group it** (`defaultdict(list)`) |

### The Bigger Signal: "The inner loop is just searching"
Whenever your brute-force has a nested loop where the inner loop is **just searching** for a partner/match ($O(N^2)$), stop and ask:
> **"Could I remember this in a hash map / set instead?"**

```python
# SLOW: O(N^2) — inner loop searches every element
for x in nums:
    for y in nums:
        if x + y == target:
            ...

# FAST: O(N) — hash set/map replaces the inner loop with O(1) lookup
seen = set()
for x in nums:
    if target - x in seen:
        ...
    seen.add(x)
```

---

## Problem 2: Contains Duplicate (3 Approaches & Time-Space Tradeoff)

### Clarifying Questions to Ask in an Interview
1. **Input size ($N$):** How big can the list get? (Determines if $O(N^2)$ will TLE).
2. **Edge cases:** Can the list be empty (`[]`)?
3. **Mutability:** Am I allowed to modify/mutate the input list in-place (e.g., `nums.sort()`)?

### Approach 1: Brute Force (Every Pair)
Compare every element `nums[i]` with every subsequent element `nums[j]`.
```python
def contains_duplicate(nums):
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] == nums[j]:
                return True
    return False
```
- **Time:** $O(N^2)$ — for $N = 10^6$, checks $\approx 5 \times 10^{11}$ pairs (**TLE**).
- **Space:** $O(1)$ auxiliary space.

### Approach 2: Sort First (Check Adjacent Neighbor)
Sorting groups identical elements together, so duplicates must be adjacent (`nums[i] == nums[i - 1]`).
```python
def contains_duplicate(nums):
    nums.sort()
    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1]:
            return True
    return False
```
- **Time:** $O(N \log N)$ (dominated by `nums.sort()`, followed by an $O(N)$ linear scan).
- **Space:** $O(1)$ in-place (or $O(N)$ depending on Timsort's temporary buffer), **mutates input**.

### Approach 3: Hash Set (Optimal Time-Space Tradeoff)
Maintain a `set` of seen elements. Checking `x in seen` is $O(1)$ on average.
```python
def contains_duplicate(nums):
    seen = set()
    for x in nums:
        if x in seen:
            return True
        seen.add(x)
    return False
```
- **Time:** $O(N)$ — single pass, early exit on first duplicate.
- **Space:** $O(N)$ — trades extra memory for linear time (**Time-Space Tradeoff**).

### Interview Pro-Tip: One-Liner vs. Early Exit Loop
- **One-liner:** `return len(set(nums)) < len(nums)`
  - Clean, $O(N)$ worst-case, **but** always hashes all $N$ elements even if the duplicate is at index 1.
- **Explicit Loop:** `for x in nums: if x in seen: return True`
  - Also $O(N)$ worst-case, **but** performs **short-circuiting (early exit)** on the first duplicate, saving both time and memory in practice.

### How to Answer in an Interview ("Which one is the answer?")
> *"The fastest is the **set**: $O(N)$ time and $O(N)$ space. If memory is tight, I can **sort** instead: $O(N \log N)$ time, and it usually needs less memory—but it mutates the input unless I copy it."*

### Real-World Connection: "Is that name taken?"
- Checking if a username is already taken on sign-up uses a **database index** (hash/B-tree) — the exact same $O(1)$ membership idea as `if name in seen:`.

---

## Lecture 5 Notes: Valid Anagram Optimizations

### 1. Single Dictionary (Increment + Decrement)
Instead of allocating two separate dictionaries (`sen1` and `sen2`), use **one** `count` dictionary:
- Increment `+ 1` for every character in `s`.
- Decrement `- 1` for every character in `t`.
- If all values in `count.values()` are `0`, they are anagrams ($O(N)$ time, half the space).

```python
def is_anagram(s, t):
    if len(s) != len(t):
        return False
    count = {}
    for ch in s:
        count[ch] = count.get(ch, 0) + 1
    for ch in t:
        count[ch] = count.get(ch, 0) - 1
    for n in count.values():
        if n != 0:
            return False
    return True
```

### 2. Pythonic One-Liner (`collections.Counter`)
```python
from collections import Counter

def is_anagram(s, t):
    return Counter(s) == Counter(t)
```

### Follow-Up: "Any character at all?" (Space Complexity Nuance)
- **Lowercase `a`–`z` only:** Space is **$O(1)$** (at most 26 keys).
- **Any character (Unicode, symbols, capitals, other languages):** Space is **$O(k)$**, where $k$ is the number of distinct characters. A hash map (`dict` / `Counter`) handles Unicode effortlessly, whereas a fixed 26-slot array would break.

### String Cleaning (Clarify First!)
- Always ask: *"Only lowercase letters? Ignore spaces or capitals?"*
```python
s = "Dirty Room"
s = s.lower().replace(" ", "")   # "dirtyroom"
```

---

## Lecture 6 Notes: Two Sum (`enumerate` + Complement Lookup)

- **Pattern:** "Where did I see it?" (Hash Map storing `value -> index`).
- **Key Idea:** At index `i` with value `num`, compute the **complement** (`partner = target - num`). If `partner` is already in `seen`, return `[seen[partner], i]` immediately.
- **Time:** $O(N)$ — single pass.
- **Space:** $O(N)$ — `seen` dictionary.

```python
def two_sum(nums, target):
    seen = {}
    for i, num in enumerate(nums):
        partner = target - num
        if partner in seen:
            return [seen[partner], i]
        seen[num] = i
```

- **Return Positions, Not Values:** Two Sum asks for indices `[2, 3]`, not values `[8, 3]`.
- **Clarifying Questions:** *"Is there always exactly one answer?"* and *"What should I return if there isn't one?"* (e.g., `[]` or `None`).
- **Real-World Connection (Reconciliation):** Matching a single payment (`$150`) to two bills (`$65` + `$85`) → `two_sum(bills, 150) -> [1, 2]`.

---

## Lecture 7 Notes: Group Anagrams (`"".join(sorted(word))`)

- **Why `"".join(sorted(word))`?**
  - `sorted("eat")` returns a **list** `['a', 'e', 't']` (cannot be a `dict` key because lists are mutable).
  - `"".join(...)` glues it back into an immutable **string** `"aet"`, which works as a `dict` key.

---

## Problem 4: Group Anagrams (`p03_group_anagrams.py`)

### 1. Question
Given an array of strings `strs`, group the anagrams together (e.g., `["eat", "tea", "tan", "ate", "nat", "bat"]` → `[["eat", "tea", "ate"], ["tan", "nat"], ["bat"]]`).

### 2. My Approach
- Used a dictionary `seen = {}`.
- For each word `i` in `strs`, created the canonical key `sortedkey = "".join(sorted(i))`.
- If `sortedkey` was already in `seen`, appended the word to `seen[sortedkey]`; otherwise initialized `seen[sortedkey] = [i]`.
- Returned `list(seen.values())`.

### 3. Mistakes & Techniques Learned
- **Mistake 1 (`.extend(j)` vs `.append(j)`):**
  - `.extend("tea")` treats `"tea"` as an iterable of characters and adds `'t'`, `'e'`, `'a'` separately.
  - `.append("tea")` adds `"tea"` as a single string element.
- **Mistake 2 (`seen[k] = seen[k].append(j)` returning `None`):**
  - `.append()` and `.extend()` mutate the list **in-place** and return `None`. Assigning the return value overwrote `seen[k]` with `None`, causing `AttributeError: 'NoneType' object has no attribute 'append'` on the next iteration.
- **Mistake 3 (`print()` instead of `return`):**
  - Used `print(list(seen.values()))` instead of `return list(seen.values())`, which caused the function to return `None` to the test harness.
- **Why `seen[k].append(j)` works WITHOUT `=` (In-Place Mutation):**
  - Think of `seen[k]` as a **folder** sitting in memory.
  - `seen[k].append(j)` opens that folder and puts `j` inside it — the folder itself is still in the same place, just updated.
  - `seen[k] = seen[k].append(j)` throws away the folder and replaces it with `None` (the return value of `.append()`).
- **Time & Space Complexity:**
  - **Time:** $O(N \cdot K \log K)$ where $N$ is the number of words and $K$ is the max word length.
  - **Space:** $O(N \cdot K)$ to store all words in `seen`.

- **Real-World Connection (Duplicate Photos):** Phone photo apps compute a **fingerprint (hash)** for each image (e.g., `a3f9 1c07`) and group identical photos under `groups[fingerprint]` — the exact same **Group it** pattern as `groups["opst"] -> ["stop", "pots", "tops"]`.

---

## Python Traps & Number Theory Notes (From Blueprint Practice)

### 1. Trap: `|` vs `or` (Operator Precedence)
- **`|` is Bitwise OR**, NOT logical `or`.
- `|` has **higher precedence** than `<` and `==`, so `digit < 0 | digit == 0` is parsed as `digit < (0 | digit) == 0` (which breaks!).
- **Rule:** Always use `or` / `and` for conditions (e.g., `if digit < 2:`).

### 2. Prime / Composite Optimization (Important for TCS Digital & Infosys)
- **Brute Force ($O(x^2)$):** Checking `for j in range(2, i):` tests all numbers up to `i` (slow — TLE when $x = 10^5$).
- **$\sqrt{i}$ Trick ($O(x\sqrt{x})$):** Factors always come in pairs ($a \times b = i$), so at least one factor **must** be $\le \sqrt{i}$.
  ```python
  for j in range(2, int(i ** 0.5) + 1):
      if i % j == 0:
          ...
  ```
- **Sieve of Eratosthenes ($O(x \log \log x)$ — Fastest for ranges):**
  Instead of checking each number one by one, make a `True` array from `0` to `x` and cross out multiples of every prime (`2, 3, 5...`) starting from `i * i`. Whatever stays `True` is prime; whatever gets marked `False` ($\ge 4$) is composite!
  ```python
  is_prime = [True] * (x + 1)
  for i in range(2, int(x ** 0.5) + 1):
      if is_prime[i]:
          for multiple in range(i * i, x + 1, i):
              is_prime[multiple] = False
  ```

### 3. Character Math & `range()` Tricks (`ord`, `chr`, `string`, Slicing)
- **`range()` only takes integers (`int`)**, never strings like `range("A", "Z")`.
- **`ord(ch)` & `chr(code)`:**
  - `ord('A')` = `65`, `ord('Z')` = `90`; `ord('a')` = `97`, `ord('z')` = `122`.
  - `chr(65)` = `'A'` (don't forget `chr(i)` when appending, or you'll get numbers `65..90`!).
  - **DSA Use:** `ord(ch) - ord('a')` maps `'a'..'z'` to array indices `0..25` (used in frequency arrays & Group Anagrams).
- **`import string`:**
  - `string.ascii_uppercase` (`"A...Z"`) and `string.ascii_lowercase` (`"a...z"`) save typing and prevent typos.
- **`range(start, stop, step)` stops BEFORE `stop`:**
  - Inclusive forward: `range(start, end + 1)`
  - Inclusive reverse: `range(end, start - 1, -1)`
- **Slicing & Direct Tuple Return:**
  - `ans[::-1]` creates a reversed copy in $O(N)$ without mutating the original list/string.
  - Return tuples directly: `return (ans1, ans2)` instead of building a list and calling `tuple(...)`.

### 4. Second Largest Distinct Element (`all_repo_blueprint.py` #22) & 3 Defensive Rules

- **Question:** Return the second largest distinct element in `nums`, or `-1` if it doesn't exist (e.g., `[5, 5, 2] -> 2`, `[5, 5] -> -1`).
- **My Mistakes:**
  1. Initialized `large1 = nums[0]` and `large2 = nums[1]`, which fails on duplicates at the start (`[5, 5, 2]`) and crashes on 1-element arrays (`[5]`).
  2. Tried to patch `large1 == large2` before the loop using `if nums[i]:`, which caused two bugs:
     - `IndexError` on 2-element arrays like `[5, 5]` (index `2` out of bounds).
     - `if nums[i]:` checks truthiness of the *value* (`0` becomes `False`!), NOT whether index `i` exists.
     - Only skips 1 duplicate (breaks on `[5, 5, 5, 2]`).
- **Optimal Solution (Sentinel Pattern):**
  ```python
  def second_largest_distinct(nums: list[int]) -> int:
      large1 = float('-inf')
      large2 = float('-inf')

      for x in nums:
          if x > large1:
              large2 = large1
              large1 = x
          elif x > large2 and x < large1:
              large2 = x

      return -1 if large2 == float('-inf') else int(large2)
  ```
- **Time & Space Complexity:** $O(N)$ time, $O(1)$ space.
- **3 Defensive Rules to Protect Myself Next Time:**
  1. **Use Sentinels:** Never initialize max/min with `0` or `nums[0], nums[1]`. Use `float('-inf')` for max and `float('inf')` for min.
  2. **Patch Smell:** If you're writing `if/else` patches *before* a loop to fix edge cases, stop—fix your starting state so the main loop handles it naturally.
  3. **Explicit Bounds Check:** Never write `if nums[i]:` to check existence; always write `if i < len(nums):`.

### 5. K-th Missing Positive Number (`all_repo_blueprint.py` #27) & Upper-Bound Math

- **Question:** Given a sorted array of positive integers `arr` and `k`, return the `k`-th missing positive integer (including beyond the last element).
- **My Mistake:**
  - Hardcoded `range(1, 10)` because "infinity" isn't in `range()`. That passes small examples (`<= 9`) but fails whenever the answer is `>= 10` (e.g., `arr = [1..9], k = 2` returns `None` instead of `11`).
- **Why `len(arr) + k + 1` Works (Mathematical Upper Bound):**
  - Every positive integer `1, 2, 3, ...` is either **present in `arr`** or **missing**.
  - There are `len(arr)` present numbers in `arr`, and we only need `k` missing numbers.
  - Even in the worst case (all `len(arr)` numbers appear first, e.g., `[1, 2, 3, 4]`, `k = 2`), the `k`-th missing number is `len(arr) + k` (`4 + 2 = 6`). It can **never** be larger than `len(arr) + k`!
  - Since Python's `range(1, stop)` excludes `stop`, `range(1, len(arr) + k + 1)` is guaranteed to work for **any** input (or use `while True:`).
- **Optimization Progression (Make It Work First -> Optimize Later):**
  1. **First Working Solution ($O(N + k)$ time, $O(N)$ space):** `set(arr)` + `range(1, len(arr) + k + 1)`.
  2. **Space-Optimized ($O(N)$ time, $O(1)$ space):** Scan `arr`; whenever `x <= k`, do `k += 1`, else `break`.
  3. **Optimal ($O(\log N)$ time, $O(1)$ space):** Binary search using `missing = arr[mid] - (mid + 1)`.

### 6. Two Sum in Sorted Array (`all_repo_blueprint.py` #26) — `i < j` vs `i <= j`
- **Mistake:** Used `while i <= j:` in Two Pointers. If `i == j`, the loop could try pairing an element with itself (`nums[i] + nums[i] == target`).
- **Rule:** When searching for **two distinct indices**, always use `while i < j:` (strictly less than).

### 7. Intersection of Two Arrays (`all_repo_blueprint.py` #34) & Post-Solve Checklist

- **Question:** Return a list of unique elements present in both arrays `a` and `b`.
- **My 1st Approach (Worked, $O(N + M)$ time):**
  - Built a frequency `dict` for `a`, appended matches from `b` to `ans`, and returned `set(ans)` (fixed to `list(set(ans))`).
- **Upgraded Approach (Cleaner Memory & Direct `list` Return):**
  ```python
  seen = set(b)
  ans = []
  for i in a:
      if i in seen:
          ans.append(i)
          seen.remove(i)   # prevents duplicates without needing set(ans)
  return ans
  ```
- **Time & Space Complexity:** $O(N + M)$ time, $O(M)$ auxiliary space (or $O(\min(N, M))$ if you put the smaller list in `set`).
- **What to Always Look For After Solving (2-Min Check):**
  1. **Time Complexity First:** Did I avoid $O(N^2)$? (Here $O(N + M)$ already passes all hidden test cases!)
  2. **`dict` vs `set`:** Do I actually need *counts* or *indices* (`dict`), or just *"Is it present?"* (`set`)? Use `set` whenever you don't need values.
  3. **Return Type Match:** Check the function signature—don't return a `set` when `list[int]` is expected.
  4. **Prevent Duplicates Early:** `seen.remove(x)` guarantees each match is added once, avoiding extra `list(set(ans))` allocation at the end.

### 8. Suffix Sum & Kadane's Algorithm (`commit45/day01_blueprint.py`)

- **Suffix Sum Mistakes:**
  1. `range(-1, -1, -1)` runs **0 times** (stop is exclusive). Use `range(len(nums) - 1, -1, -1)` or pre-allocate `suffix = [0] * n` and fill from right to left.
  2. `print(suffix.reverse())` prints `None` because `.reverse()` mutates in-place and returns `None` (same as `.append()`).
- **Kadane's Algorithm (`maxSubArray`) Mistakes:**
  1. Initialized `maxi = 0` instead of `float('-inf')`, which fails on all-negative arrays like `[-5, -2, -8]`.
  2. Must update `maxi = max(maxi, prefix)` **before** resetting `if prefix < 0: prefix = 0` so negative maximums are recorded first.
  3. Forgot `return maxi` at the end of the function.
- **Time & Space Complexity:** $O(N)$ time, $O(1)$ space.
