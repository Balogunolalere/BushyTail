# 🦫 BushyTail - Flow Like Water, Fast Like Lightning ⚡

[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

Meet BushyTail - the async workflow library that's as smooth as a river and as swift as a cheetah! 🌊🐆

BushyTail helps you build and execute asynchronous workflows as directed acyclic graphs (DAGs). Think of it as your personal workflow conductor, orchestrating complex operations with elegance and efficiency.

## 🌟 Why BushyTail?

- **Async All the Way**: Built on asyncio for lightning-fast concurrent execution ⚡
- **DAG Magic**: Define workflows as directed acyclic graphs - no loops, no confusion! 🔄
- **Batch Mode**: Run the same workflow with different parameters concurrently 📦
- **Retry Hero**: Built-in retry logic with exponential backoff and jitter 🔄
- **Type Safety**: Fully typed API with Python type hints for fewer bugs 🐛
- **Fur-real Performance**: As smooth as a beaver's tail gliding through water! 🦫

## 🚀 Quick Installation

```bash
pip install bushytail
```

## 🎪 Let's Build a Workflow!

Ready to create some workflow magic? Let's dive in!

First, define your workflow nodes by inheriting from the `Node` class:

```python
from bushytail import Node, Context, Params

class FetchData(Node):
    async def __call__(self, ctx: Context, p: Params) -> tuple[str, Any]:
        print("🐿️ Fetching some data...")
        # Your data fetching logic here
        data = await fetch_some_data()
        return ("process", data)

class ProcessData(Node):
    async def __call__(self, ctx: Context, p: Params) -> tuple[str, Any]:
        print("🦫 Processing the data...")
        # Your data processing logic here
        result = await process_data(p.data)
        return ("end", result)
```

Now, let's connect these nodes to create a flow:

```python
from bushytail import Flow

# Create nodes
fetch_node = FetchData()
process_node = ProcessData()

# Create flow and connect nodes (like building a river!)
flow = Flow(fetch_node)
flow.edge("process", process_node)

# Run the flow
result = await flow.run(ctx={}, params=Params({"input": "value"}))
print(f"🎉 Final result: {result}")
```

## 📦 Batch Processing - Do It in Bulk!

Need to process multiple items? BushyTail's got your back:

```python
from bushytail import BatchFlow, Params

batch_flow = BatchFlow(fetch_node)
batch_flow.flow.edge("process", process_node)

params_list = [
    Params({"input": "value1"}),
    Params({"input": "value2"}),
    Params({"input": "value3"})
]

results = await batch_flow.run(ctx={}, params_list=params_list)
print(f"🎊 Batch results: {results}")
```

## 🔄 Retry Mechanism - Because We All Make Mistakes

Wrap any node with retry logic to handle failures gracefully:

```python
from bushytail import Retry

# Wrap any node with retry logic (3 tries by default)
retriable_node = Retry(
    inner=FetchData(),
    tries=3,
    backoff=0.1,
    jitter=True
)
```

## 🛠️ API Reference

### Core Classes

- `Node` 🧱: Base class for all workflow nodes
- `Flow` 🌊: Executor for a single workflow run
- `BatchFlow` 📦: Executor for running workflows with multiple parameter sets
- `Retry` 🔄: Wrapper node that adds retry logic to another node

### Data Classes

- `Context` 🌐: Immutable shared context passed to all nodes
- `Params` ⚙️: Frozen parameters for a single workflow run

## 🧪 Example: A Complete Workflow

Here's a complete example that ties everything together:

```python
import asyncio
from bushytail import Node, Flow, Params, Context, Retry

class GetData(Node):
    async def __call__(self, ctx: Context, p: Params) -> tuple[str, Any]:
        # Simulate fetching data
        await asyncio.sleep(0.1)
        return ("transform", {"id": p.data["id"], "value": 42})

class TransformData(Node):
    async def __call__(self, ctx: Context, p: Params) -> tuple[str, Any]:
        # Simulate data transformation
        await asyncio.sleep(0.1)
        transformed = p.data["value"] * 2
        return ("output", transformed)

# Create nodes with retry protection
get_node = Retry(GetData())
transform_node = TransformData()

# Build the flow
flow = Flow(get_node)
flow.edge("transform", transform_node)

# Run it!
async def main():
    result = await flow.run({}, Params({"id": 1}))
    print(f"🏁 Final result: {result}")

# asyncio.run(main())
```

## 🐍 Requirements

- Python 3.12 or higher (because we like to stay current! 🆕)

## 📜 License

MIT - Feel free to use, modify, and share! Just don't forget to give credit where it's due.

## 💬 Feedback & Contributions

Found a bug? Have an idea? We'd love to hear from you! Open an issue or submit a PR on our GitHub repository.

Happy coding, and may your workflows be as smooth as a beaver's tail! 🦫✨