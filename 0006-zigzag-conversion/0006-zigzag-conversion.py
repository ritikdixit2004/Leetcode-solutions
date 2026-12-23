class Solution:
    def convert(self, s: str, numRows: int) -> str:
        # Edge case: no zigzag needed if there's only 1 row or string fits in 1 column
        if numRows == 1 or numRows >= len(s):
            return s

        rows = [""] * numRows
        cur_row = 0
        step = 1  # 1 = going down, -1 = going up

        for ch in s:
            rows[cur_row] += ch

            # Reverse direction at the top or bottom row
            if cur_row == 0:
                step = 1
            elif cur_row == numRows - 1:
                step = -1

            cur_row += step

        return "".join(rows)