# ruff: noqa: FA100
from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class TumblingWindowModel(BaseModel):
    """Time window boundaries for Lambda tumbling window stream invocations."""

    start: datetime = Field(
        description="The time window started, in ISO-8601 format.",
        examples=["2020-07-30T17:00:00Z"],
    )
    end: datetime = Field(
        description="The time window will end, in ISO-8601 format.",
        examples=["2020-07-30T17:05:00Z"],
    )


class TumblingWindowEventMixin(BaseModel):
    """Optional AWS Lambda tumbling window fields shared by stream event models."""

    window: TumblingWindowModel | None = Field(
        default=None,
        description="Time window boundaries when tumbling windows are enabled.",
        examples=[{"start": "2020-07-30T17:00:00Z", "end": "2020-07-30T17:05:00Z"}],
    )
    state: dict[str, Any] | None = Field(
        default=None,
        description="State returned from the previous invocation for the current tumbling window.",
        examples=[{"1": "state1"}, {"1": 282}],
    )
    shardId: str | None = Field(
        default=None,
        description="Shard identifier associated with the tumbling window invocation.",
        examples=["shardId-000000000006"],
    )
    eventSourceARN: str | None = Field(
        default=None,
        description="The Amazon Resource Name (ARN) of the event source.",
        examples=["arn:aws:kinesis:us-east-1:123456789012:stream/lambda-stream"],
    )
    isFinalInvokeForWindow: bool | None = Field(
        default=None,
        description="Indicates whether this is the final invocation for the current window.",
        examples=[False],
    )
    isWindowTerminatedEarly: bool | None = Field(
        default=None,
        description="Indicates whether the window terminated early because state exceeded maximum size.",
        examples=[False],
    )
