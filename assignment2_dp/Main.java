import java.util.*;

public class Main {
    // Memoization table: memo[car_index][port_used]
    static Integer[][] memo;
    static int[] prefixSum;
    static List<Integer> vehicles;
    static int maxL;

    public static void main(String[] args) {
        Scanner inputScanner = new Scanner(System.in);
        if (!inputScanner.hasNextInt()) {
           inputScanner.close();
           return;
}

        
        int instances = inputScanner.nextInt();

        while (instances-- > 0) {
            maxL = inputScanner.nextInt() * 100; // Convert to cm

            vehicles = new ArrayList<>();
            while (true) {
                int carLength = inputScanner.nextInt();
                if (carLength == 0) break;
                vehicles.add(carLength);
            }

            // Calculate prefix sum for fast Starboard inference
            int totalCars = vehicles.size();
            prefixSum = new int[totalCars + 1];
            for (int i = 0; i < totalCars; i++) {
                prefixSum[i + 1] = prefixSum[i] + vehicles.get(i);
            }

            // Memory limit optimization: Max physical cars limit is (2 * BargeLength) / 100
            int maxPossibleCars = Math.min(totalCars, (2 * maxL) / 100 + 5);
            memo = new Integer[maxPossibleCars][maxL + 1];

            // 1. Kick off the recursive search from car 0
            int mostCarsLoaded = dive(0, 0);
            System.out.println(mostCarsLoaded);

            // 2. Re-trace our recursive steps to output assignments
            reconstructAssignments(0, 0, mostCarsLoaded);

            // Output formatting requirement
            if (instances > 0) System.out.println();
        }
        inputScanner.close();
    }

    
    // top-Down Dynamic Programming  
     
    private static int dive(int idx, int portCapacityUsed) {
        // Base case: out of queue bounds or exceeded theoretical memory limits
        if (idx == vehicles.size() || idx >= memo.length) {
            return 0;
        }
        
        // Return pre-calculated result if we've visited this state
        if (memo[idx][portCapacityUsed] != null) {
            return memo[idx][portCapacityUsed];
        }

        int currLength = vehicles.get(idx);
        int starboardCapacityUsed = prefixSum[idx] - portCapacityUsed;
        
        int optimalLoad = 0;

        // Path A: Attempt loading onto Port lane
        if (portCapacityUsed + currLength <= maxL) {
            optimalLoad = Math.max(optimalLoad, 1 + dive(idx + 1, portCapacityUsed + currLength));
        }

        // Path B: Attempt loading onto Starboard lane
        if (starboardCapacityUsed + currLength <= maxL) {
            optimalLoad = Math.max(optimalLoad, 1 + dive(idx + 1, portCapacityUsed));
        }

        // Save result in table and return
        return memo[idx][portCapacityUsed] = optimalLoad;
    }

    
     //* Follow the optimal recursive path to print the final answers
     
    private static void reconstructAssignments(int idx, int portCapacityUsed, int remainingCars) {
        if (remainingCars == 0 || idx == vehicles.size() || idx >= memo.length) return;

        int currLength = vehicles.get(idx);
        int starboardCapacityUsed = prefixSum[idx] - portCapacityUsed;

        // Was Path A (Port) the optimal choice?
        if (portCapacityUsed + currLength <= maxL) {
            int portBranchScore = 1 + dive(idx + 1, portCapacityUsed + currLength);
            if (portBranchScore == remainingCars) {
                System.out.println("port");
                reconstructAssignments(idx + 1, portCapacityUsed + currLength, remainingCars - 1);
                return;
            }
        }

        // Otherwise, Path B (Starboard) must have been the winner
        if (starboardCapacityUsed + currLength <= maxL) {
            int starboardBranchScore = 1 + dive(idx + 1, portCapacityUsed);
            if (starboardBranchScore == remainingCars) {
                System.out.println("starboard");
                reconstructAssignments(idx + 1, portCapacityUsed, remainingCars - 1);
                return;
            }
        }
    }
}

