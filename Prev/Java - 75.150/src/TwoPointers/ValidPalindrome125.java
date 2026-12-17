package TwoPointers;


/*
* A phrase is a palindrome if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.
Given a string s, return true if it is a palindrome, or false otherwise.

Example 1:
Input: s = "A man, a plan, a canal: Panama"
Output: true
Explanation: "amanaplanacanalpanama" is a palindrome.

Example 2:
Input: s = "race a car"
Output: false
Explanation: "raceacar" is not a palindrome.

Example 3:
Input: s = " "
Output: true
Explanation: s is an empty string "" after removing non-alphanumeric characters.
Since an empty string reads the same forward and backward, it is a palindrome.
* */
public class ValidPalindrome125 {
    public boolean isPalindrome(String s) {
        if (s.isEmpty()) {
            return true;
        }

        StringBuilder word = new StringBuilder();

        for (int i = s.length() - 1; i >=0; i--) {
            char chr = s.charAt(i);
            if (Character.isLetterOrDigit(chr)) {
                word.append(Character.toLowerCase(chr));
            }
        }

        for (int i = 0; i <word.length(); i++) {
            if ( word.charAt(i) != word.charAt(word.length() - 1 - i) ) {
                return false;
            }
        }

        return true;
    }

    public static void main(String[] args) {
        ValidPalindrome125 validator = new ValidPalindrome125();

        String[] testInputs = {
                "A man, a plan, a canal: Panama",
                "race a car",
                " "
        };

        for (String testCase : testInputs) {
            boolean res = validator.isPalindrome(testCase);
            System.out.printf("Input:\"%s\" is a palindrome %n%b%n", testCase, res);
        }
    }
}
