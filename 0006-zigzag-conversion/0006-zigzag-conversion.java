class Solution {
    public String convert(String s, int numRows) {
        // Edge case: no zigzag pattern possible if there is 1 row or string is shorter than rows
        if (numRows == 1 || s.length() <= numRows) {
            return s;
        }

        // Initialize a StringBuilder for each row
        StringBuilder[] rows = new StringBuilder[numRows];
        for (int i = 0; i < numRows; i++) {
            rows[i] = new StringBuilder();
        }

        int currentRow = 0;
        boolean goingDown = false;

        // Traverse the string and place characters into their respective rows
        for (char c : s.toCharArray()) {
            rows[currentRow].append(c);

            // Reverse direction when hitting the top (0) or bottom (numRows - 1) row
            if (currentRow == 0 || currentRow == numRows - 1) {
                goingDown = !goingDown;
            }

            currentRow += goingDown ? 1 : -1;
        }

        // Combine all rows into the final string
        StringBuilder result = new StringBuilder();
        for (StringBuilder row : rows) {
            result.append(row);
        }

        return result.toString();
    }
}
