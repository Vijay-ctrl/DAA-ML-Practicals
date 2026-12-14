
public class Main {

    // Iterative Fibonacci
    static void fibonacciIterative(int n) {
        int a = 0, b = 1;

        System.out.println("Fibonacci using Iteration:");

        for (int i = 0; i < n; i++) {
            System.out.print(a + " ");

            int next = a + b;
            a = b;
            b = next;
        }

        System.out.println();
    }

    // Recursive Fibonacci
    static int fibonacciRecursive(int n) {
        if (n == 0)
            return 0;

        if (n == 1)
            return 1;

        return fibonacciRecursive(n - 1)
             + fibonacciRecursive(n - 2);
    }

    public static void main(String[] args) {

        int n = 7;

        if (n < 0) {
            System.out.println("Enter a non-negative number.");
            return;
        }

        fibonacciIterative(n);

        System.out.println("Fibonacci using Recursion:");

        for (int i = 0; i < n; i++) {
            System.out.print(fibonacciRecursive(i) + " ");
        }

        System.out.println();
    }
}
