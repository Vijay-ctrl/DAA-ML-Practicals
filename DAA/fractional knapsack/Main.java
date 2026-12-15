
import java.util.*;

class Item {
    int profit;
    int weight;

    Item(int profit, int weight) {
        this.profit = profit;
        this.weight = weight;
    }
}

public class FractionalKnapsack {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);

        System.out.print("Enter number of items: ");
        int n = sc.nextInt();

        if (n <= 0) {
            System.out.println("Number of items must be positive.");
            sc.close();
            return;
        }

        Item[] items = new Item[n];

        // Input profit and weight
        for (int i = 0; i < n; i++) {

            System.out.print("Enter profit and weight of item "
                    + (i + 1) + ": ");

            int profit = sc.nextInt();
            int weight = sc.nextInt();

            if (profit < 0 || weight <= 0) {
                System.out.println(
                    "Invalid input! Profit must be non-negative "
                    + "and weight must be positive."
                );
                sc.close();
                return;
            }

            items[i] = new Item(profit, weight);
        }

        System.out.print("Enter knapsack capacity: ");
        int capacity = sc.nextInt();

        if (capacity < 0) {
            System.out.println("Capacity cannot be negative.");
            sc.close();
            return;
        }

        // Sort by decreasing profit/weight ratio
        Arrays.sort(items, (a, b) ->
            Double.compare(
                (double) b.profit / b.weight,
                (double) a.profit / a.weight
            )
        );

        double totalProfit = 0.0;
        int remainingCapacity = capacity;

        // Apply Greedy Strategy
        for (int i = 0; i < n; i++) {

            if (remainingCapacity == 0) {
                break;
            }

            // Take complete item
            if (items[i].weight <= remainingCapacity) {

                totalProfit += items[i].profit;
                remainingCapacity -= items[i].weight;

            } else {

                // Take fractional item
                double fraction =
                    (double) remainingCapacity / items[i].weight;

                totalProfit += items[i].profit * fraction;

                remainingCapacity = 0;
            }
        }

        System.out.printf("Maximum Profit: %.2f%n", totalProfit);

        sc.close();
    }
}
