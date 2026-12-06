package deeppack;
import java.util.Scanner;
public class Countnum {
    static void main(String[] args) {
        Scanner n = new Scanner(System.in);
        System.out.println("Enter you number :");
        int number = n.nextInt();
        System.out.println("Enter the number you want count");
        int countnum = n.nextInt();
        int count =0;
        while(number> 0){
            int rem = number%10;
            if (rem == countnum);
            count++;
            number = number/10;
        }


        System.out.println("your number is times:" + count);
    }

}
