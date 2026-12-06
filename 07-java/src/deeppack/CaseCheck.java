package deeppack;
import java.util.Scanner;
public class CaseCheck {
    static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        char ch  =in.next().trim().charAt(0);// give me the character at 0 eg hello - h
        if (ch >= 'a' && ch <= 'z'){
            System.out.println("lowercase");

        }else {
            System.out.println("uppercase");
        }


    }
}
