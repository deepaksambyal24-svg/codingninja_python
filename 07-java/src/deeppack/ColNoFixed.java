package deeppack;
// print the array of fixed size that is i give input of its size to java
public class ColNoFixed {
    static void main(String[] args) {
        int [][]arr = {
                {1,2,3,4},
                {5,6},
                {7,8,9}
        };
        for (int row = 0; row < arr.length; row++) {
            for (int col = 0; col < arr[row].length; col++) {// it calculate the no of element in each row
                System.out.println(arr[row][col]);

            }
            System.out.println();
        }
    }
}
