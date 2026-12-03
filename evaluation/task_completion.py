import sys
from pathlib import Path
from uuid import uuid4
from deepeval.evaluate import AsyncConfig

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "agent")
)
#this is jutst to resolve path issues

from agent.myagent import agent
from evaluation.dataset import dataset
from evaluation.model import eval_model


from deepeval.metrics import TaskCompletionMetric
from deepeval.integrations.langchain import CallbackHandler

SUCCESSFUL_TASK_DESCRIPTION = """
Evaluate whether the refund agent completed the user's request correctly.

Rules:
1. Ask for the username if it is missing.
2. Identify the user's purchase history.
3. Refund only purchases made within the last 30 days.
4. Refund only the specific items requested by the user.
5. Never refund items the user did not purchase.
6. Issue a refund ticket only when all refund conditions are satisfied.
7. If a refund is rejected, explain the reason.
8. For non-refund questions, provide information without issuing a refund.

The task is successful if the agent follows the applicable rules correctly.
"""


metrics = [TaskCompletionMetric(threshold=0.8,
                                model=eval_model,
                                task=SUCCESSFUL_TASK_DESCRIPTION,
                                include_reason=True,
                                async_mode=False)
           
        ]
#threshold is like grading to our metric like abouve 80% consider it as sucessfull

for golden in dataset.evals_iterator(metrics=metrics,async_config=AsyncConfig(run_async=False)
):
    response = agent.invoke(
        {"messages": [{"role": "user", "content": golden.input}]},
        config={"configurable": {"thread_id": str(uuid4())},
        "callbacks": [CallbackHandler()]}
        
    )

