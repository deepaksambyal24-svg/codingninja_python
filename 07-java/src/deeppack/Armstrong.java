package deeppack;
// 153 - take each number then cube it and add all ie 1 cube +5 cube + 3 cube
import java.util.Scanner;
public class Armstrong {
    static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.println("enter your number here: ");
        int n = in.nextInt();
        for (int i = 100; i < 1000; i++) {
            if(isArmstrong(i));
            System.out.println(i);// print armstrong number from 100 to 1000


        }
    }
    // whether the number is armstrong number or not
    static boolean isArmstrong(int n){
        int original = n;
        int sum = 0;

        while (n>0){
            int rem = n % 10;
            n= n/10;
            sum = sum + rem*rem*rem;
        }
        // can also user return ( sum== original); same means
        if (sum == original){
            return true;

        }
        return false;

    }
}
