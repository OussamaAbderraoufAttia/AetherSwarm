import argparse
import sys
import os
import glob
from dotenv import load_dotenv
from src.utils.logger import log_experiment, ActionType
from src.agents.auditor import AuditorAgent
from src.agents.fixer import FixerAgent
from src.agents.judge import JudgeAgent
from src.tools.file_ops import FileOps

load_dotenv()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--target_dir", type=str, required=True)
    args = parser.parse_args()

    target_dir = args.target_dir
    if not os.path.exists(target_dir):
        print(f"❌ Dossier {target_dir} introuvable.")
        sys.exit(1)

    print(f"🚀 DEMARRAGE SUR : {target_dir}")
    log_experiment("System", "System", ActionType.ANALYSIS, 
                   {"input_prompt": "START", "output_response": f"Target: {target_dir}"}, "SUCCESS")

    # Initialize Agents
    auditor = AuditorAgent()
    fixer = FixerAgent()
    judge = JudgeAgent()
    file_ops = FileOps()

    # Get Python files
    files = glob.glob(os.path.join(target_dir, "*.py"))
    if not files:
        print("⚠️ Aucun fichier Python trouvé.")
        sys.exit(0)

    print(f"📂 Fichiers détectés: {files}")

    # PHASE 1: Initial Audit & Refactoring
    print("\n--- PHASE 1: Audit & Initial Fix ---")
    for file_path in files:
        print(f"🔍 Analyzing {file_path}...")
        plan = auditor.analyze(file_path)
        
        if "error" not in plan:
            print(f"🔧 Fixing {file_path}...")
            fixer.fix(file_path, plan=json.dumps(plan))
        else:
            print(f"⚠️ Audit failed for {file_path}: {plan}")

    # PHASE 2: Feedback Loop
    print("\n--- PHASE 2: Feedback Loop (Judge & Fix) ---")
    max_iterations = 10
    
    for i in range(max_iterations):
        print(f"\n🔄 Iteration {i+1}/{max_iterations}")
        
        # Judge
        result = judge.evaluate(target_dir)
        print(f"📝 Test Result: {'✅ PASS' if result['success'] else '❌ FAIL'}")
        
        if result['success']:
            print("🚀 SUCCESS! Code pass all tests.")
            break
        
        # If specific errors, try to fix again
        errors = result['output']
        print("🛠️ Attempting fixes based on errors...")
        
        # Naive approach: Pass errors to Fixer for ALL files. 
        # A smarter approach would identify which file caused the error.
        for file_path in files:
            fixer.fix(file_path, plan=None, execution_errors=errors)

    print("\n✅ MISSION_COMPLETE")

import json
if __name__ == "__main__":
    main()