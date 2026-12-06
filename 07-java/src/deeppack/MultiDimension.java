package deeppack;
import java.util.Arrays;
import java.util.Scanner;

import static java.lang.System.in;

public class MultiDimension {
    public static void main(String[] args) {
        /*
          1 2 3
          4 5 6
          7 8 9
        */
    int [] [] arr   =new int[3][];// where ist bracet rows and second bracet is no of column and no of rows is manadotary
        // to directly store the matrix
        int [] [] arr2 ={
                {1,2,3},// array of arrays each line is array " oth index"
                {4,5,6},// each array has a intenalthree elements "1st index"
                {7,8,9}// if  you retrieve arr[1]( first index of 2d array) =it gives {1,2,3} to go each element further
          // 2d can also some thing like this
          /*{1 2 3}
            {2 3}
            {2 3 4 4 5} that's why column no is mandatory

           */
                // can use for loop for input 2d array
        };


        System.out.println(arr.length);// this will give me the length of rows

        // for input
        for (int row= 0; row < arr.length; row++) {// row is less than length because index starts from zero 0
            for (int col = 0; col < arr[row].length; col++) {// arr[row]. length is every array at that row of length of that array
              arr [row][col] = in.nextint();

        }
        // for output
            for (int row= 0; row < arr.length; row++) {// row is less than length because index starts from zero 0
                for (int col = 0; col < arr[row].length; col++) {// arr[row]. length is every array at that row of length of that array
                    System.out.println(arr [row][col]+ "+");
// another way to print out the array
                    for (int row   = 0; row   <arr.length ; row  ++) {
                        System.out.println(Arrays.toString(a));
                    }

                    }
                }
                System.out.println();
        }
}
