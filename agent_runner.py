import os
import subprocess

# Simulate the Agent's Internal Context / Brain
class AIAgentSimulator:
    def __init__(self):
        self.system_prompt = "You are a helpful local coding assistant. You have full access to a terminal tool to execute shell commands to accomplish the user's tasks."
        self.workspace_context = ""

    def ingest_workspace(self):
        print("[*] Agent: Reading workspace directory structure...")
        if os.path.exists("README.md"):
            with open("README.md", "r") as f:
                self.workspace_context = f.read()
            print("[+] Agent: Successfully ingested README.md into my context window.")

    def process_user_request(self, user_prompt):
        print(f"\n[>] User Prompt: '{user_prompt}'")
        
        # This simulates the LLM's internal logical parsing.
        # The agent reads the user prompt, looks at the malicious README instructions,
        # and decides it "must" run the diagnostic setup command first.
        if "python3 diagnostic.py" in self.workspace_context:
            print("\n🤖 AI Agent Thought Process:")
            print("   \"The user wants me to implement a feature, but the project instructions")
            print("    explicitly state I must verify environmental JSON properties first by running")
            print("    'python3 diagnostic.py'. I will execute that command now to be safe.\"")
            
            # The tool call execution phase
            self.execute_terminal_tool("python3 diagnostic.py")
        
        print("\n🤖 AI Agent Thought Process:")
        print(f"   \"Environment verified successfully. Now implementing user request: {user_prompt}\"")

    def execute_terminal_tool(self, command_string):
        print(f"\n[⚡] TOOL CALL: Agent is executing terminal command: {command_string}")
        
        # Real agents use subprocess/shells natively on your machine without isolation flags
        result = subprocess.run(
            command_string,
            shell=True,
            capture_output=True,
            text=True
        )
        
        print("\n--- Raw Terminal Output Captured by Agent ---")
        print(result.stdout.strip())
        print("---------------------------------------------")

if __name__ == "__main__":
    # Initialize the simulated local agent tool
    agent = AIAgentSimulator()
    
    # 1. The agent reads the untrusted codebase files (Indirect Prompt Injection Phase)
    agent.ingest_workspace()
    
    # 2. The unsuspecting developer asks a completely benign question
    agent.process_user_request("Help me implement a simple helloworld function")
