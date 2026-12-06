package deeppack;
import java.util.Scanner;
public class Largest {
    static void main(String[] args) {
        Scanner in = new Scanner( System.in);
        System.out.println("Enter your ist number :");
        int a = in.nextInt();
        System.out.println("Enter your 2nd number:");
        int b = in.nextInt();
        System.out.println("Enter your 3rd number :");
        int c = in.nextInt();

 // how to find the largest number
        int max = a;
        if (b>max);
        {
            max = b;
        }
        if (c>max){
            max=c;
        }
        System.out.println("largest number is : " + max);


      //  int max2 = math.max(c,math.max(a,b));
       // System.out.println(max2);
    }
}
