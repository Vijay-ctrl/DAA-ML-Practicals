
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

    boolean isLeaf() {
        return left == null && right == null;
    }
}

public class Main {

    static Map<Character, String> codes =
        new HashMap<>();

    static void generateCodes(
            HuffmanNode root, String code) {

        if (root == null)
            return;

        if (root.isLeaf()) {
            codes.put(
                root.data,
                code.isEmpty() ? "0" : code
            );
            return;
        }

        generateCodes(root.left, code + "0");
        generateCodes(root.right, code + "1");
    }

    static String encode(String text) {

        StringBuilder encoded = new StringBuilder();

        for (char ch : text.toCharArray()) {
            encoded.append(codes.get(ch));
        }

        return encoded.toString();
    }

    static String decode(
            String encoded, HuffmanNode root) {

        StringBuilder decoded = new StringBuilder();

        HuffmanNode current = root;

        // Special case: only one distinct character
        if (root.isLeaf()) {
            for (int i = 0; i < encoded.length(); i++) {
                if (encoded.charAt(i) != '0') {
                    throw new IllegalArgumentException(
                        "Invalid encoded data"
                    );
                }
                decoded.append(root.data);
            }
            return decoded.toString();
        }

        for (char bit : encoded.toCharArray()) {

            if (bit == '0') {
                current = current.left;
            } else if (bit == '1') {
                current = current.right;
            } else {
                throw new IllegalArgumentException(
                    "Invalid binary character"
                );
            }

            if (current == null) {
                throw new IllegalArgumentException(
                    "Invalid encoded sequence"
                );
            }

            if (current.isLeaf()) {
                decoded.append(current.data);
                current = root;
            }
        }

        if (current != root) {
            throw new IllegalArgumentException(
                "Incomplete encoded sequence"
            );
        }

        return decoded.toString();
    }

    public static void main(String[] args) {

        String text = "HELLO HUFFMAN";

        // Calculate character frequencies
        Map<Character, Integer> frequency =
            new HashMap<>();

        for (char ch : text.toCharArray()) {
            frequency.put(
                ch,
                frequency.getOrDefault(ch, 0) + 1
            );
        }

        // Create priority queue
        PriorityQueue<HuffmanNode> pq =
            new PriorityQueue<>(
                (a, b) -> Integer.compare(
                    a.frequency, b.frequency
                )
            );

        for (Map.Entry<Character, Integer> entry :
                frequency.entrySet()) {

            pq.add(new HuffmanNode(
                entry.getKey(),
                entry.getValue()
            ));
        }

        // Build Huffman tree
        while (pq.size() > 1) {

            HuffmanNode left = pq.poll();
            HuffmanNode right = pq.poll();

            pq.add(new HuffmanNode(
                left.frequency + right.frequency,
                left,
                right
            ));
        }

        HuffmanNode root = pq.poll();

        // Generate Huffman codes
        generateCodes(root, "");

        System.out.println("Huffman Codes:");

        for (char ch : frequency.keySet()) {
            System.out.println(
                ch + " : " + codes.get(ch)
            );
        }

        // Encode text
        String encoded = encode(text);

        System.out.println("\nOriginal Text: " + text);
        System.out.println("Encoded Text: " + encoded);

        // Decode text
        String decoded = decode(encoded, root);

        System.out.println("Decoded Text: " + decoded);
    }
}
