#include <stdio.h>
#include <stdlib.h>

#ifdef _WIN32
#include <io.h>
#include <windows.h>
#define IS_TTY() (_isatty(_fileno(stdin)) != 0)
#else
#include <time.h>
#include <unistd.h>
#define IS_TTY() (isatty(STDIN_FILENO) != 0)
#endif

static double now_ms(void) {
#ifdef _WIN32
    static LARGE_INTEGER freq = {0};
    LARGE_INTEGER counter;
    if (freq.QuadPart == 0) {
        QueryPerformanceFrequency(&freq);
    }
    QueryPerformanceCounter(&counter);
    return ((double)counter.QuadPart * 1000.0) / (double)freq.QuadPart;
#else
    struct timespec ts;
    clock_gettime(CLOCK_MONOTONIC, &ts);
    return ((double)ts.tv_sec * 1000.0) + ((double)ts.tv_nsec / 1e6);
#endif
}

static void bruteForceMax(const int *arr, int n, int k, int *out) {
    int windows = n - k + 1;
    for (int i = 0; i < windows; i++) {
        int cur_max = arr[i];
        for (int j = 1; j < k; j++) {
            if (arr[i + j] > cur_max) {
                cur_max = arr[i + j];
            }
        }
        out[i] = cur_max;
    }
}

int main(int argc, char **argv) {
    int n = 0, k = 0;
    int runs = (argc >= 2) ? atoi(argv[1]) : 1000;
    int interactive = IS_TTY();

    if (interactive) {
        printf("Enter n: ");
        fflush(stdout);
    }
    if (scanf("%d", &n) != 1 || n <= 0) {
        fprintf(stderr, "Invalid n.\n");
        return 1;
    }

    if (interactive) {
        printf("Enter k: ");
        fflush(stdout);
    }
    if (scanf("%d", &k) != 1 || k <= 0 || k > n) {
        fprintf(stderr, "Invalid k.\n");
        return 1;
    }

    if (runs <= 0) {
        fprintf(stderr, "Invalid runs.\n");
        return 1;
    }

    int *arr = (int *)malloc((size_t)n * sizeof(int));
    if (!arr) {
        perror("malloc arr");
        return 1;
    }

    if (interactive) {
        printf("Enter %d values:\n", n);
        fflush(stdout);
    }
    for (int i = 0; i < n; i++) {
        if (scanf("%d", &arr[i]) != 1) {
            fprintf(stderr, "Missing value at index %d.\n", i);
            free(arr);
            return 1;
        }
    }

    int windows = n - k + 1;
    int *out = (int *)malloc((size_t)windows * sizeof(int));
    if (!out) {
        perror("malloc out");
        free(arr);
        return 1;
    }

    if (interactive && n <= 20) {
        bruteForceMax(arr, n, k, out);
        printf("Window max:");
        for (int i = 0; i < windows; i++) {
            printf(" %d", out[i]);
        }
        printf("\n");
    }

    double start_ms = now_ms();
    for (int r = 0; r < runs; r++) {
        bruteForceMax(arr, n, k, out);
    }
    double end_ms = now_ms();

    double total_ms = end_ms - start_ms;
    printf("Total Time (%d runs): %.4f ms\n", runs, total_ms);
    printf("Avg Time per Run: %.6f ms\n", total_ms / runs);

    free(out);
    free(arr);
    return 0;
}