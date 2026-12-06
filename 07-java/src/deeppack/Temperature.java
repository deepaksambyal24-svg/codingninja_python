package deeppack;
import java.util.Scanner;
public class Temperature {
    static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        // convert degree to F IS Multiply by 1.8 and add 32
        System.out.println("please enter the temp in C:");
        float TempC = in.nextFloat();
        float TempF = (TempC  * 9/5) + 32;
        System.out.println("your temp is successfully converted into F :" + TempF);
    }
}
