```plaintext
# Code Documentation for Frog Jump Problem

## Function Definition

```python
def frog_jump(n):
```
### Parameters
- **n**: An integer representing the total number of steps the frog needs to jump.

### Returns
- An integer representing the total number of distinct ways the frog can jump to the top of the staircase with `n` steps.

### Functionality
The function `frog_jump` implements a recursive approach to determine the number of different ways a frog can jump to the `n`-th step, given that:
- The frog can jump either 1 step or 2 steps at a time.

#### Logic
1. **Base Case**: 
   - If `n` is less than or equal to 1 (`n <= 1`), the function returns `1`, since there is only one way to stay on the ground (0 steps) or to reach the first step (1 step).
   
2. **Recursive Case**: 
   - For values of `n` greater than 1, the function recursively calls itself to calculate the total ways to jump to step `n` by summing up the ways to reach the previous two steps:
     - `frog_jump(n - 1)`: This represents the number of ways to reach step `n - 1` and then making a single jump to step `n`.
     - `frog_jump(n - 2)`: This accounts for the scenario where the frog jumps directly from step `n - 2` to `n` with a double jump.

### Example Calculation
For instance, if `n = 5`, the function computes:
- `frog_jump(5) = frog_jump(4) + frog_jump(3)`
- This computation continues recursively until reaching the base case, thereby encapsulating the Fibonacci sequence behavior.

## Usage

```python
steps = 5
ways = frog_jump(steps)
print(ways)
```
### Explanation
- The variable `steps` is initialized with the number of steps (in this case, 5).
- The `frog_jump` function is called with `steps`, and the resulting number of distinct ways the frog can jump to the top of the staircase is stored in the variable `ways`.
- Finally, the result is printed to the console.

### Output
For `steps = 5`, the program will output `8`, indicating that there are 8 distinct ways for the frog to jump to the 5th step.

## Complexity Analysis
- **Time Complexity**: The time complexity of this approach is `O(2^n)`, as each function call generates two more calls, leading to an exponential number of calculations.
- **Space Complexity**: The space complexity is `O(n)` due to the recursive call stack that maintains state until the base case is reached.

## Conclusion
The `frog_jump` function efficiently calculates the number of ways a frog can reach the top of a staircase through recursive calls while adhering to the jumping constraints.
```