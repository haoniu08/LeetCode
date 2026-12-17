import TwoPointers.ContainerWithMostWater11;

public class Main {
    public static void main(String[] args) {
        ContainerWithMostWater11 container = new ContainerWithMostWater11();

        int[] testHeight = {1, 8, 6, 2, 5, 4, 8, 3, 7};

        int maxArea = container.maxArea(testHeight);

        System.out.println("The maximum area is: " + maxArea);
    }
}