package deeppack;

import java.util.ArrayList;
import java.util.Scanner;

public class ArrayListExample {
    static void main(String[] args) {
        Scanner in =new Scanner(System.in);
        // syntax
       // ArrayList<datatype> list = new ArrayList<data type (not mandatoru> (intitialCapacity: 10 );

        ArrayList<Integer> list = new ArrayList<>(10);
        list.add(34);
        list.add(34);
        list.add(34);
        list.add(34);
        list.add(34);
        list.add(34);
        list.add(34);
        list.add(34);
        System.out.println(list);
        System.out.println(list.contains(34));// does it contains 264 it gives falls
        list.set(0,99); // update zeroth index with 99
        list.remove(5); // to remove the index no 5
        // use loop to add in list
        for (int i = 0; i < ; i++) {
            list.add(in.nextInt());// take input and add to the list
            // get item at any index
            for (int j = 0; j < 5; j++) {
                System.out.println(list.get(i));
            }
        }
    }
    // so when i print this it will add all these items

}
