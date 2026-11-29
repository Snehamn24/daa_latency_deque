import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayDeque;
import java.util.Deque;
import java.util.StringTokenizer;

public class LatencyDeque {

    private static final int REPEAT = 10000;

    public static long[] slidingWindowMax(long[] arr, int k) {
        int n = arr.length;
        long[] out = new long[n - k + 1];
        Deque<Integer> dq = new ArrayDeque<>(k);
        int outIdx = 0;

        for (int i = 0; i < n; i++) {
            while (!dq.isEmpty() && dq.peekFirst() <= i - k) {
                dq.pollFirst();
            }
            while (!dq.isEmpty() && arr[dq.peekLast()] <= arr[i]) {
                dq.pollLast();
            }
            dq.addLast(i);

            if (i >= k - 1) {
                out[outIdx++] = arr[dq.peekFirst()];
            }
        }
        return out;
    }

    public static void main(String[] args) throws IOException {
        BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

        System.out.print("Enter number of readings (n) and window size (k): ");
        System.out.flush();
        String firstLine = br.readLine();
        if (firstLine == null) {
            return;
        }

        StringTokenizer st = new StringTokenizer(firstLine);
        if (!st.hasMoreTokens()) {
            System.err.println("Invalid input. Ensure 1 <= k <= n.");
            return;
        }
        int n = Integer.parseInt(st.nextToken());
        if (!st.hasMoreTokens()) {
            String nextLine = br.readLine();
            if (nextLine == null) {
                System.err.println("Invalid input. Ensure 1 <= k <= n.");
                return;
            }
            st = new StringTokenizer(nextLine);
        }
        int k = Integer.parseInt(st.nextToken());

        if (n <= 0 || k <= 0 || k > n) {
            System.err.println("Invalid input. Ensure 1 <= k <= n.");
            return;
        }

        System.out.print("Enter " + n + " latency/CPU values (space or newline separated): ");
        System.out.flush();

        long[] arr = new long[n];
        int idx = 0;
        st = new StringTokenizer("");
        while (idx < n) {
            if (!st.hasMoreTokens()) {
                String line = br.readLine();
                if (line == null) {
                    break;
                }
                st = new StringTokenizer(line);
                continue;
            }
            arr[idx++] = Long.parseLong(st.nextToken());
        }

        if (idx < n) {
            System.err.println("Expected " + n + " values, received " + idx + ".");
            return;
        }

        // Warm-up run
        long[] out = slidingWindowMax(arr, k);

        // Measure execution time over REPEAT iterations
        long t0 = System.nanoTime();
        for (int r = 0; r < REPEAT; r++) {
            out = slidingWindowMax(arr, k);
        }
        long t1 = System.nanoTime();

        double totalMs = (t1 - t0) / 1e6;
        double avgMs = totalMs / REPEAT;

        StringBuilder sb = new StringBuilder();
        for (int i = 0; i < out.length; i++) {
            if (i > 0) {
                sb.append(' ');
            }
            sb.append(out[i]);
        }

        System.out.println("\nPeak Latency/CPU per Window (" + out.length + " windows): " + sb);
        System.out.printf("Total Execution Time (%d runs): %.4f ms%n", REPEAT, totalMs);
        System.out.printf("Average Execution Time per Run: %.6f ms%n", avgMs);
    }
}