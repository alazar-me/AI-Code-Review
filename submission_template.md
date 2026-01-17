# AI Code Review Assignment (Python)

## Candidate

- Name: Alazar Meshesha
- Approximate time spent: 2 hours

---

# Task 1 — Average Order Value

## 1) Code Review Findings

### Critical bugs

- the function devides the number by length of the orders which have order that are cancelled and also non cancelled which produces an incorrect avage

### Edge cases & risks

- the code does not handle if the order list is empty.
- and also if all the order have status "cancelled" it don't handle.

### Code quality / design issues

- the logic for computing the average order is incorrect

## 2) Proposed Fixes / Improvements

### Summary of changes

- explicitly counting the non-cancelled orders
  -added mechanism of handing empty and all order cancelled list

### Corrected code

See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- i would test the function on normal case like mix of cancelled and non- cancelled order and also on the edge cases like empty set, division by zero scenarios

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation

- it states that the function calculates the average correctly, which is false.

### Rewritten explanation

- This function is intended to calculate the average order value by considering only non-cancelled orders. However the original implementation incorrectly divides the total amount by the total number of orders including cancelled ones which leads to inaccurate results. The corrected version explicitly tracks valid orders, avoids division by zero, and handles edge cases more safely.

## 4) Final Judgment

- Decision: Request Changes
- Justification: the final out put is wrong.
- Confidence & unknowns: N/A

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings

### Critical bugs

- the validity of email address can not be assured just by looking for only @ character in the address.

### Edge cases & risks

- missing impotant info like doamin
- white-space and empty strings
- non string vaule like number only inputs.

### Code quality / design issues

- validation logic is overly simplified

## 2) Proposed Fixes / Improvements

### Summary of changes

- addding basic structural check
- add more sanitation functionality

### Corrected code

See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- start with normal email then email with egde cases like address with special character in it(like space, symbols)
  -check against email with missing domain and multple @

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation

- it saying and claiming that the code can safely ignores invalid entries which is false. there are many cases that the code has not address which leads to creating false positive answer by validating only based on the availability of 1 character

### Rewritten explanation

- This function counts email addresses that meet basic validity criteria. The original implementation only checked for the presence of the “@” character which allowed many invalid emails to be counted as valid. The revised version performs basic structural validation ensures inputs are valid and avoids counting malformed email addresses.

## 4) Final Judgment

- Decision: Request Changes
- Justification: The original implementation does not meet the stated requirement of validating email addresses and produces misleading results
- Confidence & unknowns: i have high confidence in the issues i identified.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings

### Critical bugs

- Uses total list length instead of counting only non-None values, leading to incorrect averaging. and also the function divides by count (length of values list) even when all values are None this will cause division by zero if the list is empty or contains only None values.

### Edge cases & risks

- division by zero error that can be caused by empty list or list containing only none values.

### Code quality / design issues

- it misses validation for non numeric values which can couse runtime error.

## 2) Proposed Fixes / Improvements

### Summary of changes

- for correct out-put it has to count only valid values for divisor
- adding empty or only none controlling mechanisim (which is returning 0 )

### Corrected code

See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation

- Incorrectly claims that None values are ignored in the averaging logic and also it states that mixed input types are handled safely which is not true.

### Rewritten explanation

- This function attempts to compute the average of non-None measurements, but the original implementation contains a critical flaw: it divides the total of valid values by the total list length rather than by the count of valid values. This leads to incorrect results and potential runtime errors when the input is empty or contains only None. A corrected implementation explicitly tracks valid values and safely handles invalid input.

## 4) Final Judgment

- Decision: Request Changes
- Justification: The function contains a fundamental mathematical error that makes its output incorrect.
- Confidence & unknowns: i have confidence in the issue i identified
