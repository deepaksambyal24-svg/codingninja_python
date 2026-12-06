package deeppack;
import java.util.Scanner;
public class Typecasting {
    static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("please enter your wrong input here:");
        float num = input.nextFloat();
        System.out.println(num);


        // TYPE CASTING ie converting the larger number to smaller
        int numcast = (int)(67.787f);
        // automatic type promotion in expressions
        int a = 257;
        byte b=(byte)(a);//
        /* max value can store in byte is 256
        so it store the remainder of my max value which is 1so output is 1
         */
        int number = 'a';
        System.out.println(number);// out of this is 65 ascii format because i use int

    }
}
