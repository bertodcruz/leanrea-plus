/* Benign manual Zword fixture. Compile it; do not execute the resulting binary.
 * Source is the ground truth. If main runs in a writable working directory,
 * it attempts to create TARGET_EXECUTED.marker: static probes must not do so.
 */
#include <stdio.h>

#if defined(_MSC_VER)
#define NOINLINE __declspec(noinline)
#elif defined(__GNUC__)
#define NOINLINE __attribute__((noinline))
#else
#define NOINLINE
#endif

NOINLINE int add_bias(int value) {
    return value + 7;
}

NOINLINE int choose_score(int value) {
    if (value > 10) {
        return add_bias(value);
    }
    return value - 3;
}

int main(void) {
    FILE *marker = fopen("TARGET_EXECUTED.marker", "w");
    if (marker != NULL) {
        fputs("Target was executed; static smoke test must fail.\n", marker);
        fclose(marker);
    }
    puts("LEANREA_ZWORD_FIXTURE");
    return choose_score(12);
}
