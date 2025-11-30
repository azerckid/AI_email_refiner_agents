import dotenv

dotenv.load_dotenv()

import os
import vertexai
import vertexai.agent_engines
from vertexai.preview import reasoning_engines
from travel_advisor_agent.agent import travel_advisor_agent

PROJECT_ID = "gen-lang-client-0577338238"
LOCATION = "asia-southeast1"
BUCKET = "gs://travel_advisor_agent"

vertexai.init(
    project=PROJECT_ID,
    location=LOCATION,
    staging_bucket=BUCKET,
)

app = reasoning_engines.AdkApp(
    agent=travel_advisor_agent,
    enable_tracing=True,
)

remote_app = vertexai.agent_engines.create(
    display_name="Travel Advisor Agent",
    agent_engine=app,
    requirements=[
        "cloudpickle>=3.1.1",
        "google-cloud-aiplatform[adk,agent_engines]>=1.111.0",
        "google-genai>=1.31.0",
        "google-adk[eval]>=1.12.0,<1.16.0",
        "litellm>=1.76.0",
        "requests>=2.32.5",
        "sseclient-py>=1.8.0",
    ],
    extra_packages=["travel_advisor_agent"],
)

