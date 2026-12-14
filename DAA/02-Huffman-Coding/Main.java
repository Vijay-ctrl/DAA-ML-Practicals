
import java.util.*;

class HuffmanNode {
    char data;
    int frequency;
    HuffmanNode left, right;

    HuffmanNode(char data, int frequency) {
        this.data = data;
        this.frequency = frequency;
    }

    HuffmanNode(int frequency, HuffmanNode left,
                HuffmanNode right) {
        this.data = '\0';
        this.frequency = frequency;
        this.left = left;
        this.right = right;
    }
}

public class Main {

    static void printCodes(HuffmanNode root, String code) {

        if (root == null)
            return;

        // Leaf node
        if (root.left == null && root.right == null) {
            System.out.println(root.data + " : " +
                    (code.isEmpty() ? "0" : code));
            return;
        }

        printCodes(root.left, code + "0");
        printCodes(root.right, code + "1");
    }

    public static void main(String[] args) {

        char[] characters = {
            'A', 'B', 'C', 'D', 'E', 'F'
        };

        int[] frequencies = {
            5, 9, 12, 13, 16, 45
        };

        PriorityQueue<HuffmanNode> pq =
            new PriorityQueue<>(
                (a, b) -> Integer.compare(
                    a.frequency, b.frequency
                )
            );

        // Insert nodes into priority queue
        for (int i = 0; i < characters.length; i++) {
            pq.add(new HuffmanNode(
                characters[i], frequencies[i]
            ));
        }

        // Build Huffman tree
        while (pq.size() > 1) {

            HuffmanNode left = pq.poll();
            HuffmanNode right = pq.poll();

            HuffmanNode parent = new HuffmanNode(
                left.frequency + right.frequency,
                left,
                right
            );

            pq.add(parent);
        }

        HuffmanNode root = pq.poll();

        System.out.println("Huffman Codes:");

        printCodes(root, "");
    }
}
