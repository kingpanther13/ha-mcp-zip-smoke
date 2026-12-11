"""Print the run block of one step of the copied dev release workflow."""
import os

import yaml

workflow = yaml.safe_load(open("probe/publish-dev.yml", encoding="utf-8"))
steps = workflow["jobs"][os.environ["JOB"]]["steps"]
(step,) = [s for s in steps if s.get("name") == os.environ["STEP"]]
print(step["run"])
