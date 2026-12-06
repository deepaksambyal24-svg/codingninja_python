package deeppack;

public class Scoping {
    static void main(String[] args) {// a is access only in this main function ie scoping
        int a =10;//intialising a=100 // changing value
        int b = 20;
    }// values initialised in this block ,will remain in block , can reassign the value by using without int (used for initialised

    static void random(){
       // System.out.println(a);//  it donot allow me to print because of scoping

    }
}
