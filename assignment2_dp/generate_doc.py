from docx import Document
from docx.shared import Inches

def create_report():
    doc = Document()
    doc.add_heading('Ferry Loading Optimization: Project Report', 0)
    
    doc.add_paragraph('Name: [Your Name]')
    doc.add_paragraph('ID: [Your ID]')
    doc.add_paragraph('Date: [Date]')

    doc.add_heading('1. Methodological Approach and State Space', level=1)
    doc.add_paragraph('To determine the maximum number of vehicles that can board the left (port) and right (starboard) lanes of a ferry without violating the strict arrival sequence, this implementation leverages a top-down Dynamic Programming (DP) design with memoization.')
    doc.add_paragraph('The core challenge of the problem is tracking the remaining length on both sides of the barge. However, maintaining three separate states (current vehicle index, port space used, and starboard space used) is computationally heavy. To optimize this, the program calculates a prefixSum array which stores the cumulative length of all vehicles up to the current index. Because the total length of the cars loaded is simply the sum of what goes to port and what goes to starboard, the starboard capacity can be deduced mathematically: starboardCapacityUsed = prefixSum[index] - portCapacityUsed')
    doc.add_paragraph('Thanks to this mathematical reduction, the DP algorithm only needs to memorize two state variables: heavily reducing memory overhead.')
    doc.add_paragraph('At each recursive step, the algorithm branches in up to two directions:')
    doc.add_paragraph('- Port Assignment: Attempt to load the vehicle onto the port side, provided portCapacityUsed + currentCarLength <= ferryLength.', style='List Bullet')
    doc.add_paragraph('- Starboard Assignment: Attempt to load the vehicle onto the starboard side, provided starboardCapacityUsed + currentCarLength <= ferryLength.', style='List Bullet')
    doc.add_paragraph('The recursion bases out when either the queue is exhausted or physical memory caps are reached. The function explores both branches, picks the maximum yield, and stores it in a 2D cache (memo). Finally, a helper method reconstructAssignments retraces the highest-scoring sequence to print the step-by-step loading instructions.')

    doc.add_heading('2. Justification for DP over Greedy Strategies', level=1)
    doc.add_paragraph('A naive greedy approach—such as always placing the next car in the lane with the most available space—fails in this scenario. A large vehicle placed hastily might block two slightly smaller vehicles that could have perfectly filled that same gap later on.')
    doc.add_paragraph('Dynamic programming structurally overcomes this because it does not make local assumptions. Instead, it exhaustively maps out the consequences of both placement options (port and starboard) down to the end of the line before deciding. Because states are cached, the algorithm evaluates every mathematically valid combination of lane assignments without recalculating redundant sub-problems. This guarantees that the final loading sequence returned is the true, absolute maximum number of cars that can be fitted.')

    doc.add_heading('3. Computational and Memory Complexity', level=1)
    doc.add_paragraph('Let N represent the number of cars waiting to board, and L represent the length of the ferry in centimeters.')
    doc.add_paragraph('Time Complexity: The recursive function is controlled by the current car index and the portCapacityUsed. Therefore, the total number of unique states the algorithm has to compute is capped at N x L. The operations within each state calculation—array lookups, addition, and basic comparisons—resolve in constant time, O(1). The final time complexity is O(N x L). Given that real-world barge limits naturally restrict how large N can grow relative to L, this pseudo-polynomial execution is extremely fast.')
    doc.add_paragraph('Space Complexity: The primary consumer of memory is the 2D memo table, which requires an allocation proportional to the maximum vehicles and barge length. Along with the 1D prefixSum array, the auxiliary space used is exactly O(N x L). The depth of the recursion tree is at most N, which is negligible compared to the table limits. Everything scales linearly with the input parameters.')

    doc.add_heading('4. Execution Logs and Edge Case Handling', level=1)
    
    doc.add_heading('Figure 1: Standard Variation and Overflow', level=2)
    try:
        doc.add_picture('WhatsApp Image 2026-04-13 at 2.58.39 AM.jpeg', width=Inches(5.0))
    except Exception as e:
        doc.add_paragraph('(Image 1 could not be loaded: ' + str(e) + ')')
        
    doc.add_heading('Figure 2: Exact Boundary Limits', level=2)
    try:
        doc.add_picture('WhatsApp Image 2026-04-13 at 2.58.39 AM (1).jpeg', width=Inches(5.0))
    except Exception as e:
        doc.add_paragraph('(Image 2 could not be loaded: ' + str(e) + ')')

    doc.add_heading('Figure 3: Oversized Vehicle Blocking Queue', level=2)
    try:
        doc.add_picture('WhatsApp Image 2026-04-13 at 2.58.40 AM.jpeg', width=Inches(5.0))
    except Exception as e:
        doc.add_paragraph('(Image 3 could not be loaded: ' + str(e) + ')')

    doc.add_heading('Analysis of the Program\'s Output:', level=2)

    doc.add_heading('Case 1: Standard Variation and Overflow (Figure 1)', level=3)
    doc.add_paragraph('Ferry Length (L): 5000 cm (50 meters)')
    doc.add_paragraph('Vehicles: 2500, 3000, 1000, 1000, 1500, 700, 800')
    doc.add_paragraph('Process: The first vehicle (2500) goes to port. The second (3000) goes to starboard. Following this, the program safely parks the next two vehicles (1000 each) on the starboard side, entirely filling it up to 5000 cm. The algorithm then allocates the 1500 and 700 vehicles to the port side, utilizing 4700 cm out of its 5000 cm capacity. The final 800 cm vehicle is rejected since it exceeds the remaining 300 cm space.')
    doc.add_paragraph('Result: 6 vehicles accommodated (port, starboard, starboard, starboard, port, port).')

    doc.add_heading('Case 2: Exact Boundary Limits (Figure 2)', level=3)
    doc.add_paragraph('Ferry Length (L): 2000 cm (20 meters)')
    doc.add_paragraph('Vehicles: 1000, 1000, 1000, 1000, 500')
    doc.add_paragraph('Process: This test case proves the algorithm handles tight margins properly. The system sequentially loads the first two 1000 cm vehicles into the starboard lane, maxing it at precisely 2000 cm. It then directs the next two 1000 cm vehicles into the port lane, maxing it at 2000 cm. At this point, both lanes are entirely saturated. The final 500 cm vehicle is immediately dismissed.')
    doc.add_paragraph('Result: 4 vehicles accommodated tightly (starboard, starboard, port, port).')

    doc.add_heading('Case 3: Oversized Vehicle Blocking Queue (Figure 3)', level=3)
    doc.add_paragraph('Ferry Length (L): 3000 cm (30 meters)')
    doc.add_paragraph('Vehicles: 1000, 1500, 4000, 500')
    doc.add_paragraph('Process: The program places the 1000 and 1500 cm vehicles perfectly on the starboard side. The third vehicle stretches 4000 cm, which is longer than the barge itself. Since ferry loading strict rules mandate that skipping a vehicle is forbidden, the entire sequence breaks right here. Even though the fourth vehicle (500 cm) could easily fit, it is never evaluated.')
    doc.add_paragraph('Result: Only 2 vehicles accommodated (starboard, starboard).')

    doc.save('Final_HW2_Report.docx')

if __name__ == '__main__':
    create_report()
