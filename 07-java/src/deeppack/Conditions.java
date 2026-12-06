package deeppack;

public class Conditions {
    static void main(String[] args) {
        /*syntax of if statement;
        if (boolean expression T or F){
        //Body
         */
        int salary = 25400;

        if (salary > 10000) {
            salary = salary + 2000;
        } else if (salary >20000) {
            salary =salary + 4000;


        } else
                salary = salary+ 1000;
        System.out.println(salary);

    }
}
