package deeppack;

import java.util.Arrays;

public class ChangeValue {
    static void main(String[] args) {
        // create a array
        int[] arr = {1,3,2,45,6};
        change(arr);
        System.out.println(Arrays.toString(arr));
    }
    static void change(int[] nums){
        // here changes are made because we change the array ,strings are final they cannot be changed
        nums[0] = 99;
    }
}
