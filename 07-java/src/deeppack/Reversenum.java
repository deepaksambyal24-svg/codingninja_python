package deeppack;
import java.util.Scanner;
public class Reversenum {
    public static void main(String[] args) {
        Scanner n= new Scanner(System.in);
        System.out.println("Enter you number :");
        int number = n.nextInt();

        int ans =0;
        while(number> 0) {
            int rem = number % 10;
            number= number/10;

            ans = ans * 10 + rem;
        }
        System.out.println("your rev number is " + ans);
    }



}
