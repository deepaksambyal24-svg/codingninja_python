package deeppack;
import java.util.Scanner;

public class Calculator {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        // take input from user til user does not press X or x
        int ans = 0;
        while (true) {
            char op = in.next().trim().charAt(0);
            if (op == '+' || op == '-' || op == '*' || op == '/' || op == '%') ;
            // input two number from user
            int num1 = in.nextInt();
            int num2 = in.nextInt();

            if (op == '+') {
                ans = num1 + num2;
            }

            if (op == '-') {
                ans = num1 - num2;
                if (op == '*') {
                    ans = num1 * num2;
                    if (op == '/') {
                        if (num2 != 0) {
                            ans = num1 / num2;
                        }
                    } else if (op == 'X') {
                        break;
                    } else {
                        System.out.println("invalid operation");
                    }
                }

            }

        }
    }
}

