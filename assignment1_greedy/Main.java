import java.util.*;

public class Main {
    static class Result {
        int count;
        List<String> assignment;

        Result(int count, List<String> assignment) {
            this.count = count;
            this.assignment = assignment;
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        // Ensure there is input before reading T
        if (!sc.hasNextInt()) {
           sc.close();
           return;
        }

        int T = sc.nextInt();

        while (T-- > 0) {
            int L = sc.nextInt() * 100; // convert meters to cm

            List<Integer> cars = new ArrayList<>();
            while (true) {
                int x = sc.nextInt();
                if (x == 0) break;
                cars.add(x);
            }

            Result res = solve(L, cars);

            System.out.println(res.count);
            for (String s : res.assignment) {
                System.out.println(s);
            }

            // Print a blank line between consecutive test cases as per rubric
            if (T > 0) System.out.println();
        }

        sc.close();
    }

    private static Result solve(int L, List<Integer> cars) {
        // Use a dynamic list of boolean arrays to prevent OutOfMemory errors on huge inputs
        List<boolean[]> dp = new ArrayList<>();
        dp.add(new boolean[L + 1]);
        dp.get(0)[0] = true; // Base case: 0 cars loaded, 0 length used on port

        int prefixSum = 0;
        int maxCars = 0;

        for (int i = 1; i <= cars.size(); i++) {
            int len = cars.get(i - 1);
            boolean possible = false;
            
            boolean[] prevRow = dp.get(i - 1);
            boolean[] currRow = new boolean[L + 1];

            for (int p = 0; p <= L; p++) {
                if (!prevRow[p]) continue;

                // 1. Try placing on Port
                if (p + len <= L) {
                    currRow[p + len] = true;
                    possible = true;
                }

                // 2. Try placing on Starboard
                int starUsed = prefixSum - p;
                if (starUsed + len <= L) {
                    currRow[p] = true;
                    possible = true;
                }
            }

            if (!possible) break; // If no placement is valid, we can't load this car or any after it
            
            dp.add(currRow);
            prefixSum += len;
            maxCars = i;
        }

        // Reconstruct
        int p = -1;
        for (int i = 0; i <= L; i++) {
            if (dp.get(maxCars)[i]) {
                p = i;
                break;
            }
        }

        List<String> result = new ArrayList<>();
        int i = maxCars;

        while (i > 0) {
            int len = cars.get(i - 1);
            boolean[] prevRow = dp.get(i - 1);

            // Check if it was placed on Port 
            if (p - len >= 0 && prevRow[p - len]) {
                result.add("port");
                p -= len; // Trace backwards to the previous port capacity
            } else {
                result.add("starboard");
            }
            i--;
        }

        Collections.reverse(result);
        return new Result(maxCars, result);
    }
}
