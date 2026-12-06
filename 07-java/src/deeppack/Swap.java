package deeppack;

public class Swap {
    static void main(String[] args) {
        int a = 10;
        int b = 20;
        // to swap the value // the values are passed only by objects not references

        int temp = a;
        a=b;
        b= temp;
        System.out.println(a + " "+ b);
    }
}
