
import java.io.*;
import java.util.*;

public class BruteForceWindowMax {

    private static final int REPEAT = 10000;

    public static long[] bruteForceMax(long[] arr, int k) {
        int windows = arr.length - k + 1;
        long[] out = new long[windows];

        for (int i = 0; i < windows; i++) {
            long curMax = arr[i];

            for (int j = 1; j < k; j++) {
                if (arr[i + j] > curMax) {
                    curMax = arr[i + j];
                }
            }

            out[i] = curMax;
        }

        return out;
    }

    public static void main(String[] args) throws IOException {
        Scanner sc = new Scanner(System.in);

        if (!sc.hasNextInt()) {
            System.err.println("Missing n.");
            return;
        }
        int n = sc.nextInt();

        if (!sc.hasNextInt()) {
            System.err.println("Missing k.");
            return;
        }
        int k = sc.nextInt();

        if (n <= 0 || k <= 0 || k > n) {
            System.err.println("Invalid n or k.");
            return;
        }

        long[] arr = new long[n];

        for (int i = 0; i < n; i++) {
            if (!sc.hasNextLong()) {
                System.err.println("Missing array values.");
                return;
            }
            arr[i] = sc.nextLong();
        }

        // Warm-up
        long[] out = bruteForceMax(arr, k);

        // Benchmark
        long start = System.nanoTime();

        for (int r = 0; r < REPEAT; r++) {
            out = bruteForceMax(arr, k);
        }

        long end = System.nanoTime();

        double totalMs = (end - start) / 1_000_000.0;
        double avgMs = totalMs / REPEAT;

        System.out.print("Peak Latency/CPU per Window (" + out.length + " windows): ");

        int shown = Math.min(out.length, 20);
        for (int i = 0; i < shown; i++) {
            System.out.print(out[i] + " ");
        }

        if (out.length > shown) {
            System.out.print("... [truncated]");
        }

        System.out.printf("%nTotal Execution Time (%d runs): %.4f ms%n", REPEAT, totalMs);
        System.out.printf("Average Time per Run: %.6f ms%n", avgMs);

        sc.close();
    }
}
