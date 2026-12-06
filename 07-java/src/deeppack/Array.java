package deeppack;
import java.util.Arrays;
import java.util.Scanner;
//TIP To <b>Run</b> code, press <shortcut actionId="Run"/> or
// click the <icon src="AllIcons.Actions.Execute"/> icon in the gutter.
public class Array{
    public static void main(String[] args) {

// array syntax - datatype[] variable_name = new datatype[size};
        // store 5 roll no
        // all the type of data in array should be same
        int[] rno = new int[5];// where rno is reference variable a
        // or directly
        int[] rnos2 = {23,12,45,32,15};
        int[]ros;// declaration off array compile time*
        ros = new int[5]; // actually object creation called as initialization-runtime*
        // array may not be continues because it depends on jvm
        // by defaults value for an empty array is 0 and for string null
        // each element of array is object
        //using for loop for creating array
        // in heap memory array of ref variable is store whose object are store somewhere in heap
        Scanner in = new Scanner(System.in);

        for (int i = 0; i < rno.length; i++) {
            rno[i]= in.nextInt();

        // method to print the element of an array
            System.out.println(Arrays.toString(rno));
        //modify
         //   int rno[2] = 2;


        }
    }
}

