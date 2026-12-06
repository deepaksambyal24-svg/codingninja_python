package deeppack;
import java.sql.SQLOutput;
import java.util.Scanner;
public class NestedSwitch {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        System.out.println("Enter your emp id:");
        int empID = in.nextInt();
        String department = in.next();
        switch (empID) {
            case 1:
                System.out.println("deepak");
                break;
            case 2:
                System.out.println("sambyal");
                break;
            case 3:
                switch (department) {
                    case "IT":
                        System.out.println("it department");
                        break;
                    case "budget":
                        System.out.println("budget section");
                        break;
                    default:
                        System.out.println("NO DEPARTENT");
                }
                break;
        }

    }
}
