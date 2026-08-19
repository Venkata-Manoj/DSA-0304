# task2_fopc_manufacturing.py
class ForwardChainer:
    def __init__(self):
        self.facts = set()
        self.rules = []

    def add_fact(self, fact):
        self.facts.add(fact)

    def add_rule(self, premises, conclusion):
        # premises: list of predicates (e.g., ['Active', 'x'])
        # conclusion: predicate (e.g., ['Producing', 'x'])
        self.rules.append((premises, conclusion))

    def infer(self):
        new_facts = set()
        for premises, conclusion in self.rules:
            # Simple unification: we assume variables are single characters (e.g., 'x', 'y')
            # We'll match premises to existing facts
            # Since this is a small set, we brute-force match
            matched = []
            
            # Prepare facts for matching (convert tuple to list for easier handling)
            facts_list = [list(f) for f in self.facts]
            
            # If no premises, just add conclusion (but we have premises)
            # Check if all premises are in facts (with consistent variable mapping)
            # For simplicity, we treat variables as wildcards that must be consistent across premises.
            
            # We'll do a recursive match. Since it's a small demo, we use a simple backtracking.
            # We'll iterate over all combinations of facts for the premises.
            
            # Because the rules are simple, we can hardcode the logic for the given rules,
            # but let's implement a generic but simple matcher.
            
            # For brevity and clarity, I'll implement specific rule application for the given rules.
            # Rule 1: Active(x) -> Producing(x)
            # Rule 2: Produces(x,y) & Active(x) -> Available(y)
            # Rule 3: Maintenance(x) -> ¬Producing(x) [We'll handle this as removing a fact]
            
            pass # We'll implement in run() for clarity

    def run(self):
        # Rule 1: If Active(x) in facts, add Producing(x)
        to_add = set()
        for fact in self.facts:
            if fact[0] == 'Active':
                to_add.add(('Producing', fact[1]))
        
        # Rule 2: If Produces(x,y) and Active(x) in facts, add Available(y)
        produces_facts = [f for f in self.facts if f[0] == 'Produces']
        active_facts = [f for f in self.facts if f[0] == 'Active']
        for p in produces_facts:
            if ('Active', p[1]) in self.facts:
                to_add.add(('Available', p[2]))
        
        # Rule 3: If Maintenance(x), then NOT Producing(x).
        # We represent this by removing Producing(x) if it exists, or simply inferring non-production.
        # We'll just mark it.
        maintenance_facts = [f for f in self.facts if f[0] == 'Maintenance']
        for m in maintenance_facts:
            if ('Producing', m[1]) in self.facts:
                self.facts.remove(('Producing', m[1]))
                print(f"   🔧 Deduced: Machine {m[1]} is NOT producing due to maintenance.")
        
        self.facts.update(to_add)
        return self.facts

# --- Simulation ---
if __name__ == "__main__":
    engine = ForwardChainer()
    
    # Production Data Facts
    engine.add_fact(('Active', 'M1'))
    engine.add_fact(('Active', 'M2'))
    engine.add_fact(('Maintenance', 'M3'))
    engine.add_fact(('Active', 'M4'))
    
    # Domain Knowledge (which machines produce what)
    engine.add_fact(('Produces', 'M1', 'Gear'))
    engine.add_fact(('Produces', 'M2', 'Chassis'))
    engine.add_fact(('Produces', 'M3', 'Gear'))
    engine.add_fact(('Produces', 'M4', 'Gear'))
    
    print("INITIAL FACTS:")
    print(sorted(engine.facts))
    print("\nAPPLYING INFERENCE RULES...")
    engine.run()
    
    print("\nFINAL INFERRED FACTS:")
    sorted_facts = sorted(engine.facts)
    for fact in sorted_facts:
        if fact[0] == 'Available':
            print(f"   ✅ Product '{fact[1]}' is AVAILABLE.")
        else:
            print(f"   {fact}")
    
    # Analysis
    print("\n" + "="*50)
    print("ANALYSIS & CONCLUSION")
    print("="*50)
    if ('Available', 'Gear') in engine.facts:
        print("✅ Gear production is affected but NOT halted (M1 and M4 are producing Gears).")
    else:
        print("❌ Gear production is completely halted.")
    print("🧠 Predicate Logic allows deterministic reasoning but lacks temporal context.")