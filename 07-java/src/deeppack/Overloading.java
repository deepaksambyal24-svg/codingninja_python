package deeppack;
// funtion overloading is two or more funtion with same names and different parameters
// which funtion is to be run is done by compile time by data type
// even the number of argument should be different or types of arguments should be different
public class Overloading {
    static void main(String[] args) {
        fun(5);
        fun("deepak");//funtion overloading
    }
    static void fun(int a){
        System.out.println(a);

    }
    static void fun(String name){
        System.out.println(name);

    }
}
