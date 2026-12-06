package deeppack;
import org.w3c.dom.ls.LSOutput;

import java.util.Scanner;
public class Functions {
    public static void main(String[] args) {
        Functions();// function call
        sum2();// sum2 function call
        sum3(4,7);// by parameters
    }
        static void Functions() {
            Scanner in = new Scanner(System.in);
            System.out.println("Enter your ist number:");
            int num1 = in.nextInt();
            System.out.println("Enter your 2nd number:");
            int num2 = in.nextInt();
            int sum = num1 + num2;
            System.out.println("the sum is:" + sum);
        }
        static int sum2(){
                Scanner in= new Scanner(System.in);
                System.out.println("Enter your ist number:");
                int num1 = in.nextInt();
                System.out.println("Enter your 2nd number:");
                int num2 = in.nextInt();
                int sum = num1 + num2;
                return sum;// return means this function ends
            }
            // pass the value of numbers when you are calling the method in main() by adding parameters
        static int sum3(int a,int b){
             int sum = a +b;
                return sum;

        }






        }



