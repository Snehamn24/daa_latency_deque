
#include <stdio.h>
#include <stdlib.h>
#include <time.h>

#define REPEAT 10000

void sliding_window_max(const long long *arr, int n, int k, long long *out)
{
    int *dq = (int *)malloc((size_t)n * sizeof(int));

    if (dq == NULL) {
        printf("Deque memory allocation failed\n");
        exit(1);
    }

    int front = 0;
    int back = -1;
    int out_idx = 0;

    for (int i = 0; i < n; i++)
    {
        // Remove indices outside the current window
        while (front <= back && dq[front] <= i - k)
        {
            front++;
        }

        // Maintain decreasing order of values
        while (front <= back && arr[dq[back]] <= arr[i])
        {
            back--;
        }

        // Insert current index
        dq[++back] = i;

        // Store maximum for each complete window
        if (i >= k - 1)
        {
            out[out_idx++] = arr[dq[front]];
        }
    }

    free(dq);
}

int main()
{
    int n, k;

    printf("Enter number of readings (n) and window size (k): ");

    if (scanf("%d %d", &n, &k) != 2 || n <= 0 || k <= 0 || k > n)
    {
        printf("Invalid input. Ensure 1 <= k <= n.\n");
        return 1;
    }

    long long *arr = (long long *)malloc((size_t)n * sizeof(long long));
    long long *out = (long long *)malloc((size_t)(n - k + 1) * sizeof(long long));

    if (arr == NULL || out == NULL)
    {
        printf("Memory allocation failed\n");
        free(arr);
        free(out);
        return 1;
    }

    printf("Enter %d latency/CPU values: ", n);

    for (int i = 0; i < n; i++)
    {
        if (scanf("%lld", &arr[i]) != 1)
        {
            printf("Invalid input.\n");
            free(arr);
            free(out);
            return 1;
        }
    }

    // Warm-up
    sliding_window_max(arr, n, k, out);

    // Measure execution time
    clock_t start = clock();

    for (int r = 0; r < REPEAT; r++)
    {
        sliding_window_max(arr, n, k, out);
    }

    clock_t end = clock();

    double total_ms = ((double)(end - start) / CLOCKS_PER_SEC) * 1000.0;
    double avg_ms = total_ms / REPEAT;

    int win_count = n - k + 1;

    printf("\nPeak Latency/CPU per Window (%d windows): ", win_count);

    for (int i = 0; i < win_count; i++)
    {
        printf("%lld ", out[i]);
    }

    printf("\nTotal Execution Time (%d runs): %.4f ms\n", REPEAT, total_ms);
    printf("Average Execution Time per Run: %.6f ms\n", avg_ms);

    free(arr);
    free(out);

    return 0;
}
