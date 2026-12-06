package deeppack;

import org.w3c.dom.ls.LSOutput;

public class Shadowing {
    static int x = 10;// scope of x is for all between showding class
   // scope is actually begin when it initialized
    static void main(String[] args) {
        int x;// shadowing (declaring)
        // if
        x=19;// initializing

    }
    static void fun(){
        System.out.println(x);//  x giving no error
    }
}
