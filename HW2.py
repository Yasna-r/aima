# State Class:

class State:
    def __eq__(self, other):
        raise NotImplementedError

    def __hash__(self):
        raise NotImplementedError

    def __str__(self):
        raise NotImplementedError


# Problem CLass:
    
class Problem:
    def __init__(self, initial_state, goal_state=None):
        self.initial_state = initial_state
        self.goal_state = goal_state

    def goal_test(self, state):
        raise NotImplementedError

    def successor(self, state):
        raise NotImplementedError

    def result(self, state, action):
        raise NotImplementedError

    def actions(self, state):
        return [action for action, _ in self.successor(state)]


# Tower of Hanoi State:

class TowerOfHanoiState(State):
    def __init__(self, pegs):
        self.pegs = pegs

    def __eq__(self, other):
        return self.pegs == other.pegs

    def __hash__(self):
        
        return hash(tuple(tuple(peg) for peg in self.pegs))

    def __str__(self):
        return str(self.pegs)


# Tower of Hanoi Problem:

class TowerOfHanoiProblem(Problem):
    def __init__(self, num_disks):
        initial_pegs = [list(range(num_disks, 0, -1)), [], []]
        goal_pegs = [[], [], list(range(num_disks, 0, -1))]

        initial_state = TowerOfHanoiState(initial_pegs)
        goal_state = TowerOfHanoiState(goal_pegs)

        super().__init__(initial_state, goal_state)

    def goal_test(self, state):
        return state == self.goal_state

    def successor(self, state):
        successors = []

        for from_peg in range(3):
            if not state.pegs[from_peg]:
                continue
            
            disk = state.pegs[from_peg][-1]

            for to_peg in range(3):
                if from_peg == to_peg:
                    continue

                if not state.pegs[to_peg] or state.pegs[to_peg][-1] > disk:

                    new_pegs = [peg[:] for peg in state.pegs]  
                 
                    new_pegs[to_peg].append(new_pegs[from_peg].pop())

                    new_state = TowerOfHanoiState(new_pegs)
                    action = f"Move disk {disk} from peg {from_peg} to peg {to_peg}"

                    successors.append((action, new_state))

        return successors

    def result(self, state, action):
        raise NotImplementedError("Not used — successor() already provides next states.")



# Example:

if __name__ == "__main__":
    problem = TowerOfHanoiProblem(3)
    print("Initial:", problem.initial_state)

    print("\nSuccessors:")
    for action, st in problem.successor(problem.initial_state):
        print(action, "->", st)
