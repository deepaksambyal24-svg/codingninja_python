package deeppack;
import java.util.Scanner;

public class Switch {
    public static void main(String[] args) {
        Scanner in = new Scanner(System.in);
        String fruit = in.next();

        if(fruit.equals("mango")){
            System.out.println("king of fruit");

        }
        if (fruit.equals("apple")){
            System.out.println("a sweet red fruit");
        }

        /*the above case is very lengthy so we use switch
        in switch statement u can jump to various case
        based on your expression eg case 1 ..2 so on
        and use break; after every case

         */
        switch (fruit) {
            case "mango":
                System.out.println("king of fruit");
                break;
            case "apple":
                System.out.println("sweet red fruit");
                break;
            case "grapes":
                System.out.println("small sweet fruit");
                break;
            case "orange":
                System.out.println("round fruit");
                break;
            default:
                System.out.println("please enter a vallid fruit");
                break;

// press alt +enter for enhance switch mode ie auto suggestions
//            switch (fruit) {
//                case "mango" -> System.out.println("king of fruit");
//                case "apple" -> System.out.println("sweet red fruit");
//                case "grapes" -> System.out.println("small sweet fruit");
//                case "orange" -> System.out.println("round fruit");
//                default -> System.out.println("please enter a vallid fruit");
            //

            // nestted switch cases

            }




    }
}
