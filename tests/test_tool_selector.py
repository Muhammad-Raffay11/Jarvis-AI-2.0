from ai.tool_calling.tool_selector import ToolSelector

selector = ToolSelector()

commands = [

    "Open Google",

    "Open Calculator",

    "Open YouTube",

    "Who created Python?"

]

for command in commands:

    print("=" * 60)

    print(command)

    print(selector.select(command))