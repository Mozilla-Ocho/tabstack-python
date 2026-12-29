# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

import builtins
from typing import TYPE_CHECKING, Dict, List, Union, Optional
from typing_extensions import Literal, Annotated, TypeAlias

from pydantic import Field as FieldInfo

from .._utils import PropertyInfo
from .._models import BaseModel
from .v1_global_buffer import V1GlobalBuffer

__all__ = [
    "AutomateEvent",
    "V1AutomateEventAgentAction",
    "V1AutomateEventAgentActionData",
    "V1AutomateEventAgentExtracted",
    "V1AutomateEventAgentExtractedData",
    "V1AutomateEventAgentProcessing",
    "V1AutomateEventAgentProcessingData",
    "V1AutomateEventAgentReasoned",
    "V1AutomateEventAgentReasonedData",
    "V1AutomateEventAgentStatus",
    "V1AutomateEventAgentStatusData",
    "V1AutomateEventAgentStep",
    "V1AutomateEventAgentStepData",
    "V1AutomateEventAgentWaiting",
    "V1AutomateEventAgentWaitingData",
    "V1AutomateEventAIGeneration",
    "V1AutomateEventAIGenerationData",
    "V1AutomateEventAIGenerationDataUsage",
    "V1AutomateEventAIGenerationDataMessage",
    "V1AutomateEventAIGenerationDataMessageSystem",
    "V1AutomateEventAIGenerationDataMessageUser",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1Text",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1Image",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImage",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageUnionMember1",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageUnionMember1Buffer",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageByteLength",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1File",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileData",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataData",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataData",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataUnionMember1",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataUnionMember1Buffer",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataByteLength",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataURL",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataReference",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataText",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataUnionMember5",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataUnionMember5Buffer",
    "V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataByteLength",
    "V1AutomateEventAIGenerationDataMessageAssistant",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Text",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Custom",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1File",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataUnionMember1",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataUnionMember1Buffer",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataByteLength",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataURL",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataReference",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataText",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataUnionMember5",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataUnionMember5Buffer",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataByteLength",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Reasoning",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFile",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataUnionMember1",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataUnionMember1Buffer",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataByteLength",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataURL",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataUnionMember3",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataUnionMember3Buffer",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataByteLength",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolCall",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResult",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutput",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputText",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputJson",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputExecutionDenied",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputErrorText",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputErrorJson",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContent",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValue",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueText",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFile",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataUnionMember1",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataUnionMember1Buffer",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataByteLength",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataURL",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataReference",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataText",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileURL",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileID",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileReference",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageData",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageURL",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageFileID",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageFileReference",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueCustom",
    "V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolApprovalRequest",
    "V1AutomateEventAIGenerationDataMessageTool",
    "V1AutomateEventAIGenerationDataMessageToolContent",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResult",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutput",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputText",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputJson",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputExecutionDenied",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputErrorText",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputErrorJson",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContent",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValue",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueText",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFile",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileData",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataData",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataData",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataUnionMember1",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataUnionMember1Buffer",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataByteLength",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataURL",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataReference",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataText",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileURL",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileID",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileReference",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageData",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageURL",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageFileID",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageFileReference",
    "V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueCustom",
    "V1AutomateEventAIGenerationDataMessageToolContentToolApprovalResponse",
    "V1AutomateEventAIGenerationError",
    "V1AutomateEventAIGenerationErrorData",
    "V1AutomateEventBrowserActionCompleted",
    "V1AutomateEventBrowserActionCompletedData",
    "V1AutomateEventBrowserActionStarted",
    "V1AutomateEventBrowserActionStartedData",
    "V1AutomateEventBrowserNavigated",
    "V1AutomateEventBrowserNavigatedData",
    "V1AutomateEventBrowserReconnected",
    "V1AutomateEventBrowserReconnectedData",
    "V1AutomateEventBrowserScreenshotCaptured",
    "V1AutomateEventBrowserScreenshotCapturedData",
    "V1AutomateEventBrowserScreenshotCapturedImage",
    "V1AutomateEventBrowserScreenshotCapturedImageData",
    "V1AutomateEventCdpEndpointConnected",
    "V1AutomateEventCdpEndpointConnectedData",
    "V1AutomateEventCdpEndpointCycle",
    "V1AutomateEventCdpEndpointCycleData",
    "V1AutomateEventComplete",
    "V1AutomateEventCompleteData",
    "V1AutomateEventCompleteDataStats",
    "V1AutomateEventCompleteDataError",
    "V1AutomateEventDone",
    "V1AutomateEventError",
    "V1AutomateEventErrorData",
    "V1AutomateEventErrorDataError",
    "V1AutomateEventFirewallBlockedNonInteractive",
    "V1AutomateEventFirewallBlockedNonInteractiveData",
    "V1AutomateEventFirewallBlockedNonInteractiveDataRemediation",
    "V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember0",
    "V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember1",
    "V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember2",
    "V1AutomateEventInteractiveFormDataError",
    "V1AutomateEventInteractiveFormDataErrorData",
    "V1AutomateEventInteractiveFormDataErrorDataField",
    "V1AutomateEventInteractiveFormDataRequest",
    "V1AutomateEventInteractiveFormDataRequestData",
    "V1AutomateEventInteractiveFormDataRequestDataField",
    "V1AutomateEventSystemDebugCompression",
    "V1AutomateEventSystemDebugCompressionData",
    "V1AutomateEventSystemDebugMessage",
    "V1AutomateEventSystemDebugMessageData",
    "V1AutomateEventSystemDebugNoToolCall",
    "V1AutomateEventSystemDebugNoToolCallData",
    "V1AutomateEventSystemDebugToolDrop",
    "V1AutomateEventSystemDebugToolDropData",
    "V1AutomateEventTaskAborted",
    "V1AutomateEventTaskAbortedData",
    "V1AutomateEventTaskCompleted",
    "V1AutomateEventTaskCompletedData",
    "V1AutomateEventTaskMetrics",
    "V1AutomateEventTaskMetricsData",
    "V1AutomateEventTaskMetricsIncremental",
    "V1AutomateEventTaskMetricsIncrementalData",
    "V1AutomateEventTaskSetup",
    "V1AutomateEventTaskSetupData",
    "V1AutomateEventTaskStarted",
    "V1AutomateEventTaskStartedData",
    "V1AutomateEventTaskTraceContext",
    "V1AutomateEventTaskTraceContextData",
    "V1AutomateEventTaskValidated",
    "V1AutomateEventTaskValidatedData",
    "V1AutomateEventTaskValidationError",
    "V1AutomateEventTaskValidationErrorData",
    "V1AutomateEventToolExecutionError",
    "V1AutomateEventToolExecutionErrorData",
]


class V1AutomateEventAgentActionData(BaseModel):
    """Event data for action execution"""

    action: str

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float

    ref: Optional[str] = None

    value: Optional[str] = None


class V1AutomateEventAgentAction(BaseModel):
    """Envelope for the "agent:action" event from /v1/automate."""

    data: V1AutomateEventAgentActionData
    """Event data for action execution"""

    event: Literal["agent:action"]


class V1AutomateEventAgentExtractedData(BaseModel):
    """Event data for extracted data"""

    extracted_data: str = FieldInfo(alias="extractedData")

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float


class V1AutomateEventAgentExtracted(BaseModel):
    """Envelope for the "agent:extracted" event from /v1/automate."""

    data: V1AutomateEventAgentExtractedData
    """Event data for extracted data"""

    event: Literal["agent:extracted"]


class V1AutomateEventAgentProcessingData(BaseModel):
    """Event data for when the agent is waiting for model generation"""

    has_screenshot: bool = FieldInfo(alias="hasScreenshot")

    iteration_id: str = FieldInfo(alias="iterationId")

    operation: str

    timestamp: float


class V1AutomateEventAgentProcessing(BaseModel):
    """Envelope for the "agent:processing" event from /v1/automate."""

    data: V1AutomateEventAgentProcessingData
    """Event data for when the agent is waiting for model generation"""

    event: Literal["agent:processing"]


class V1AutomateEventAgentReasonedData(BaseModel):
    """Event data for agent reasoning"""

    iteration_id: str = FieldInfo(alias="iterationId")

    reasoning: str

    timestamp: float


class V1AutomateEventAgentReasoned(BaseModel):
    """Envelope for the "agent:reasoned" event from /v1/automate."""

    data: V1AutomateEventAgentReasonedData
    """Event data for agent reasoning"""

    event: Literal["agent:reasoned"]


class V1AutomateEventAgentStatusData(BaseModel):
    """Event data for status messages"""

    iteration_id: str = FieldInfo(alias="iterationId")

    message: str

    timestamp: float


class V1AutomateEventAgentStatus(BaseModel):
    """Envelope for the "agent:status" event from /v1/automate."""

    data: V1AutomateEventAgentStatusData
    """Event data for status messages"""

    event: Literal["agent:status"]


class V1AutomateEventAgentStepData(BaseModel):
    """Event data for agent step tracking (each loop iteration)"""

    current_iteration: float = FieldInfo(alias="currentIteration")

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float


class V1AutomateEventAgentStep(BaseModel):
    """Envelope for the "agent:step" event from /v1/automate."""

    data: V1AutomateEventAgentStepData
    """Event data for agent step tracking (each loop iteration)"""

    event: Literal["agent:step"]


class V1AutomateEventAgentWaitingData(BaseModel):
    """Event data for waiting notifications"""

    iteration_id: str = FieldInfo(alias="iterationId")

    seconds: float

    timestamp: float


class V1AutomateEventAgentWaiting(BaseModel):
    """Envelope for the "agent:waiting" event from /v1/automate."""

    data: V1AutomateEventAgentWaitingData
    """Event data for waiting notifications"""

    event: Literal["agent:waiting"]


class V1AutomateEventAIGenerationDataUsage(BaseModel):
    input_tokens: Optional[float] = FieldInfo(alias="inputTokens", default=None)

    output_tokens: Optional[float] = FieldInfo(alias="outputTokens", default=None)

    total_tokens: Optional[float] = FieldInfo(alias="totalTokens", default=None)


class V1AutomateEventAIGenerationDataMessageSystem(BaseModel):
    """A system message. It can contain system information.

    Note: using the "system" part of the prompt is strongly preferred to increase the resilience against prompt injection attacks, and because not all providers support several system messages.
    """

    content: str

    role: Literal["system"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1Text(BaseModel):
    """Text content part of a prompt. It contains a string of text."""

    text: str
    """The text content."""

    type: Literal["text"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageUnionMember1Buffer(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageUnionMember1(BaseModel):
    buffer: V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageUnionMember1Buffer

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageByteLength(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImage: TypeAlias = Union[
    str,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageUnionMember1,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImageByteLength,
    V1GlobalBuffer,
    Dict[str, str],
]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1Image(BaseModel):
    """Deprecated.

    Use `FilePart` with `mediaType: 'image'` instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'data', data } }`. Image content part of a prompt. It contains an image.
    """

    image: V1AutomateEventAIGenerationDataMessageUserContentUnionMember1ImageImage
    """Image data. Can either be:

    - data: a base64-encoded string, a Uint8Array, an ArrayBuffer, or a Buffer
    - URL: a URL that points to the image
    - ProviderReference: a provider reference from `uploadFile`
    """

    type: Literal["image"]

    media_type: Optional[str] = FieldInfo(alias="mediaType", default=None)
    """Optional IANA media type of the image."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataUnionMember1Buffer(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataUnionMember1(BaseModel):
    buffer: V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataUnionMember1Buffer

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataByteLength(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataData: TypeAlias = Union[
    str,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataUnionMember1,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataDataByteLength,
    V1GlobalBuffer,
]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataData(BaseModel):
    """
    File data variant containing raw bytes (`Uint8Array`, `ArrayBuffer`, or `Buffer`) or a base64-encoded string.

    This is slightly more permissive than `SharedV4FileDataData`.
    """

    data: V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataDataData
    """Data content.

    Can either be a base64-encoded string, a Uint8Array, an ArrayBuffer, or a
    Buffer.
    """

    type: Literal["data"]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataURL(BaseModel):
    """File data variant containing a URL that points to the file."""

    type: Literal["url"]

    url: str


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataReference(BaseModel):
    """File data variant containing a provider reference (`{ [provider]: id }`)."""

    reference: Dict[str, str]
    """A mapping of provider names to provider-specific file identifiers.

    Provider references allow files to be identified across different providers
    without re-uploading, by storing each provider's own identifier for the same
    logical file.

    `ts { "openai": "file-abc123", "anthropic": "file-xyz789" } `

    The `type?: never` constraint excludes any object that has a `type` property, so
    a `SharedV4ProviderReference` cannot be confused with a tagged file-data shape
    (e.g. `{ type: 'data', data }` or `{ type: 'reference', reference }`) when both
    appear in the same union.
    """

    type: Literal["reference"]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataText(BaseModel):
    """File data variant containing inline text content (e.g.

    an inline text document).
    """

    text: str

    type: Literal["text"]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataUnionMember5Buffer(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataUnionMember5(BaseModel):
    buffer: V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataUnionMember5Buffer

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataByteLength(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileData: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataData,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataURL,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataReference,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataText,
    str,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataUnionMember5,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileDataByteLength,
    V1GlobalBuffer,
    Dict[str, str],
]


class V1AutomateEventAIGenerationDataMessageUserContentUnionMember1File(BaseModel):
    """File content part of a prompt. It contains a file."""

    data: V1AutomateEventAIGenerationDataMessageUserContentUnionMember1FileData
    """File data. Either a tagged shape or a bare shorthand:

    - `{ type: 'data', data }` or bare `DataContent`: raw bytes (base64 string,
      Uint8Array, ArrayBuffer, Buffer)
    - `{ type: 'url', url }` or bare `URL`: a URL that points to the file
    - `{ type: 'reference', reference }` or bare `ProviderReference`: a provider
      reference from `uploadFile`
    - `{ type: 'text', text }`: inline text content (tagged only)
    """

    media_type: str = FieldInfo(alias="mediaType")
    """Either a full IANA media type (`type/subtype`, e.g.

    `image/png`) or just the top-level IANA segment (e.g. `image`, `audio`, `video`,
    `text`).

    `*`-subtype wildcards (e.g. `image/*`) are normalized as equivalent to the
    top-level segment alone (e.g. `image`). Providers can use the helpers in
    `@ai-sdk/provider-utils` (`isFullMediaType`, `getTopLevelMediaType`,
    `detectMediaType`) to resolve the field according to their API requirements.
    """

    type: Literal["file"]

    filename: Optional[str] = None
    """Optional filename of the file."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


V1AutomateEventAIGenerationDataMessageUserContentUnionMember1: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1Text,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1Image,
    V1AutomateEventAIGenerationDataMessageUserContentUnionMember1File,
]


class V1AutomateEventAIGenerationDataMessageUser(BaseModel):
    """A user message. It can contain text or a combination of text and images."""

    content: Union[str, List[V1AutomateEventAIGenerationDataMessageUserContentUnionMember1]]
    """Content of a user message.

    It can be a string or an array of text and image parts.
    """

    role: Literal["user"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Text(BaseModel):
    """Text content part of a prompt. It contains a string of text."""

    text: str
    """The text content."""

    type: Literal["text"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Custom(BaseModel):
    """Custom content part of a prompt.

    It contains no standardized payload beyond provider-specific options.
    """

    kind: str
    """The kind of custom content, in the format `{provider}.{provider-type}`."""

    type: Literal["custom"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataUnionMember1Buffer(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataUnionMember1(BaseModel):
    buffer: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataUnionMember1Buffer

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataByteLength(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataData: TypeAlias = Union[
    str,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataUnionMember1,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataDataByteLength,
    V1GlobalBuffer,
]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataData(BaseModel):
    """
    File data variant containing raw bytes (`Uint8Array`, `ArrayBuffer`, or `Buffer`) or a base64-encoded string.

    This is slightly more permissive than `SharedV4FileDataData`.
    """

    data: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataDataData
    """Data content.

    Can either be a base64-encoded string, a Uint8Array, an ArrayBuffer, or a
    Buffer.
    """

    type: Literal["data"]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataURL(BaseModel):
    """File data variant containing a URL that points to the file."""

    type: Literal["url"]

    url: str


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataReference(BaseModel):
    """File data variant containing a provider reference (`{ [provider]: id }`)."""

    reference: Dict[str, str]
    """A mapping of provider names to provider-specific file identifiers.

    Provider references allow files to be identified across different providers
    without re-uploading, by storing each provider's own identifier for the same
    logical file.

    `ts { "openai": "file-abc123", "anthropic": "file-xyz789" } `

    The `type?: never` constraint excludes any object that has a `type` property, so
    a `SharedV4ProviderReference` cannot be confused with a tagged file-data shape
    (e.g. `{ type: 'data', data }` or `{ type: 'reference', reference }`) when both
    appear in the same union.
    """

    type: Literal["reference"]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataText(BaseModel):
    """File data variant containing inline text content (e.g.

    an inline text document).
    """

    text: str

    type: Literal["text"]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataUnionMember5Buffer(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataUnionMember5(BaseModel):
    buffer: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataUnionMember5Buffer

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataByteLength(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileData: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataData,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataURL,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataReference,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataText,
    str,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataUnionMember5,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileDataByteLength,
    V1GlobalBuffer,
    Dict[str, str],
]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1File(BaseModel):
    """File content part of a prompt. It contains a file."""

    data: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1FileData
    """File data. Either a tagged shape or a bare shorthand:

    - `{ type: 'data', data }` or bare `DataContent`: raw bytes (base64 string,
      Uint8Array, ArrayBuffer, Buffer)
    - `{ type: 'url', url }` or bare `URL`: a URL that points to the file
    - `{ type: 'reference', reference }` or bare `ProviderReference`: a provider
      reference from `uploadFile`
    - `{ type: 'text', text }`: inline text content (tagged only)
    """

    media_type: str = FieldInfo(alias="mediaType")
    """Either a full IANA media type (`type/subtype`, e.g.

    `image/png`) or just the top-level IANA segment (e.g. `image`, `audio`, `video`,
    `text`).

    `*`-subtype wildcards (e.g. `image/*`) are normalized as equivalent to the
    top-level segment alone (e.g. `image`). Providers can use the helpers in
    `@ai-sdk/provider-utils` (`isFullMediaType`, `getTopLevelMediaType`,
    `detectMediaType`) to resolve the field according to their API requirements.
    """

    type: Literal["file"]

    filename: Optional[str] = None
    """Optional filename of the file."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Reasoning(BaseModel):
    """Reasoning content part of a prompt. It contains a reasoning."""

    text: str
    """The reasoning text."""

    type: Literal["reasoning"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataUnionMember1Buffer(
    BaseModel
):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataUnionMember1(
    BaseModel
):
    buffer: (
        V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataUnionMember1Buffer
    )

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataByteLength(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataData: TypeAlias = Union[
    str,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataUnionMember1,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataDataByteLength,
    V1GlobalBuffer,
]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataData(BaseModel):
    """
    File data variant containing raw bytes (`Uint8Array`, `ArrayBuffer`, or `Buffer`) or a base64-encoded string.

    This is slightly more permissive than `SharedV4FileDataData`.
    """

    data: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataDataData
    """Data content.

    Can either be a base64-encoded string, a Uint8Array, an ArrayBuffer, or a
    Buffer.
    """

    type: Literal["data"]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataURL(BaseModel):
    """File data variant containing a URL that points to the file."""

    type: Literal["url"]

    url: str


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataUnionMember3Buffer(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataUnionMember3(BaseModel):
    buffer: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataUnionMember3Buffer

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataByteLength(BaseModel):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileData: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataData,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataURL,
    str,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataUnionMember3,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileDataByteLength,
    V1GlobalBuffer,
]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFile(BaseModel):
    """Reasoning file content part of a prompt.

    It contains a file generated as part of reasoning.
    """

    data: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFileData
    """Reasoning file data.

    Reasoning files originate from a model's reasoning output and are always raw
    bytes or a fetchable URL. Unlike `FilePart.data`, the `reference` and `text`
    shapes are not supported here: provider references describe files uploaded by
    the user (not produced as model output), and reasoning text is carried by
    `ReasoningPart` rather than as a file.

    Either a tagged shape or a bare shorthand:

    - `{ type: 'data', data }` or bare `DataContent`: raw bytes (base64 string,
      Uint8Array, ArrayBuffer, Buffer)
    - `{ type: 'url', url }` or bare `URL`: a URL that points to the file
    """

    media_type: str = FieldInfo(alias="mediaType")
    """IANA media type of the file."""

    type: Literal["reasoning-file"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolCall(BaseModel):
    """Tool call content part of a prompt.

    It contains a tool call (usually generated by the AI model).
    """

    input: object
    """Arguments of the tool call.

    This is a JSON-serializable object that matches the tool's input schema.
    """

    tool_call_id: str = FieldInfo(alias="toolCallId")
    """ID of the tool call.

    This ID is used to match the tool call with the tool result.
    """

    tool_name: str = FieldInfo(alias="toolName")
    """Name of the tool that is being called."""

    type: Literal["tool-call"]

    provider_executed: Optional[bool] = FieldInfo(alias="providerExecuted", default=None)
    """Whether the tool call was executed by the provider."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputText(BaseModel):
    type: Literal["text"]
    """Text tool output that should be directly sent to the API."""

    value: str

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputJson(BaseModel):
    type: Literal["json"]

    value: Union[
        str,
        float,
        bool,
        Dict[
            str,
            Union[
                str,
                float,
                bool,
                Dict[str, Union[str, float, bool, List[object], object]],
                List[Union[str, float, bool, List[object], object, None]],
            ],
        ],
        List[Union[str, float, bool, List[object], object, None]],
        None,
    ] = None
    """A JSON value can be a string, number, boolean, object, array, or null.

    JSON values can be serialized and deserialized by the JSON.stringify and
    JSON.parse methods.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputExecutionDenied(BaseModel):
    type: Literal["execution-denied"]
    """Type when the user has denied the execution of the tool call."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""

    reason: Optional[str] = None
    """Optional reason for the execution denial."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputErrorText(BaseModel):
    type: Literal["error-text"]

    value: str

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputErrorJson(BaseModel):
    type: Literal["error-json"]

    value: Union[
        str,
        float,
        bool,
        Dict[
            str,
            Union[
                str,
                float,
                bool,
                Dict[str, Union[str, float, bool, List[object], object]],
                List[Union[str, float, bool, List[object], object, None]],
            ],
        ],
        List[Union[str, float, bool, List[object], object, None]],
        None,
    ] = None
    """A JSON value can be a string, number, boolean, object, array, or null.

    JSON values can be serialized and deserialized by the JSON.stringify and
    JSON.parse methods.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueText(BaseModel):
    text: str
    """Text content."""

    type: Literal["text"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataUnionMember1Buffer(
    BaseModel
):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataUnionMember1(
    BaseModel
):
    buffer: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataUnionMember1Buffer

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataByteLength(
    BaseModel
):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataData: TypeAlias = Union[
    str,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataUnionMember1,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataDataByteLength,
    V1GlobalBuffer,
]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataData(
    BaseModel
):
    """
    File data variant containing raw bytes (`Uint8Array`, `ArrayBuffer`, or `Buffer`) or a base64-encoded string.

    This is slightly more permissive than `SharedV4FileDataData`.
    """

    data: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataDataData
    """Data content.

    Can either be a base64-encoded string, a Uint8Array, an ArrayBuffer, or a
    Buffer.
    """

    type: Literal["data"]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataURL(
    BaseModel
):
    """File data variant containing a URL that points to the file."""

    type: Literal["url"]

    url: str


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataReference(
    BaseModel
):
    """File data variant containing a provider reference (`{ [provider]: id }`)."""

    reference: Dict[str, str]
    """A mapping of provider names to provider-specific file identifiers.

    Provider references allow files to be identified across different providers
    without re-uploading, by storing each provider's own identifier for the same
    logical file.

    `ts { "openai": "file-abc123", "anthropic": "file-xyz789" } `

    The `type?: never` constraint excludes any object that has a `type` property, so
    a `SharedV4ProviderReference` cannot be confused with a tagged file-data shape
    (e.g. `{ type: 'data', data }` or `{ type: 'reference', reference }`) when both
    appear in the same union.
    """

    type: Literal["reference"]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataText(
    BaseModel
):
    """File data variant containing inline text content (e.g.

    an inline text document).
    """

    text: str

    type: Literal["text"]


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileData: TypeAlias = (
    Union[
        V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataData,
        V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataURL,
        V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataReference,
        V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileDataText,
    ]
)


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFile(BaseModel):
    data: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileData
    """File data as a tagged discriminated union:

    - `{ type: 'data', data }`: raw bytes (base64 string, Uint8Array, ArrayBuffer,
      Buffer)
    - `{ type: 'url', url }`: a URL that points to the file
    - `{ type: 'reference', reference }`: a provider reference from `uploadFile`
    - `{ type: 'text', text }`: inline text content (e.g. an inline text document)
    """

    media_type: str = FieldInfo(alias="mediaType")
    """Either a full IANA media type (`type/subtype`, e.g.

    `image/png`) or just the top-level IANA segment (e.g. `image`, `audio`, `video`,
    `text`).

    `*`-subtype wildcards (e.g. `image/*`) are normalized as equivalent to the
    top-level segment alone (e.g. `image`). Providers can use the helpers in
    `@ai-sdk/provider-utils` (`isFullMediaType`, `getTopLevelMediaType`,
    `detectMediaType`) to resolve the field according to their API requirements.
    """

    type: Literal["file"]

    filename: Optional[str] = None
    """Optional filename of the file."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileURL(BaseModel):
    type: Literal["file-url"]
    """Deprecated.

    Use 'file' with mediaType and tagged data instead:
    `{ type: 'file', mediaType, data: { type: 'url', url: new URL(url) } }`.
    """

    url: str
    """URL of the file."""

    media_type: Optional[str] = FieldInfo(alias="mediaType", default=None)
    """IANA media type."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileID(BaseModel):
    file_id: Union[str, Dict[str, str]] = FieldInfo(alias="fileId")
    """ID of the file.

    If you use multiple providers, you need to specify the provider specific ids
    using the Record option. The key is the provider name, e.g. 'openai' or
    'anthropic'.
    """

    type: Literal["file-id"]
    """Deprecated.

    Use 'file' with tagged data instead:
    `{ type: 'file', mediaType, data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileReference(
    BaseModel
):
    provider_reference: Dict[str, str] = FieldInfo(alias="providerReference")
    """Provider-specific references for the file.

    The key is the provider name, e.g. 'openai' or 'anthropic'.
    """

    type: Literal["file-reference"]
    """Deprecated.

    Use 'file' with tagged data instead:
    `{ type: 'file', mediaType, data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageData(
    BaseModel
):
    data: str
    """Base-64 encoded image data."""

    media_type: str = FieldInfo(alias="mediaType")
    """IANA media type."""

    type: Literal["image-data"]
    """Deprecated.

    Use 'file' with mediaType (e.g. 'image' or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'data', data } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageURL(BaseModel):
    type: Literal["image-url"]
    """Deprecated.

    Use 'file' with `mediaType: 'image'` (or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'url', url: new URL(url) } }`.
    """

    url: str
    """URL of the image."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageFileID(
    BaseModel
):
    file_id: Union[str, Dict[str, str]] = FieldInfo(alias="fileId")
    """Image that is referenced using a provider file id.

    If you use multiple providers, you need to specify the provider specific ids
    using the Record option. The key is the provider name, e.g. 'openai' or
    'anthropic'.
    """

    type: Literal["image-file-id"]
    """Deprecated.

    Use 'file' with `mediaType: 'image'` (or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageFileReference(
    BaseModel
):
    provider_reference: Dict[str, str] = FieldInfo(alias="providerReference")
    """Provider-specific references for the image file.

    The key is the provider name, e.g. 'openai' or 'anthropic'.
    """

    type: Literal["image-file-reference"]
    """Deprecated.

    Use 'file' with `mediaType: 'image'` (or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueCustom(BaseModel):
    type: Literal["custom"]
    """Custom content part.

    This can be used to implement provider-specific content parts.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValue: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueText,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFile,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileData,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileURL,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileID,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueFileReference,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageData,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageURL,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageFileID,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueImageFileReference,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValueCustom,
]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContent(BaseModel):
    type: Literal["content"]

    value: List[V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContentValue]


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutput: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputText,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputJson,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputExecutionDenied,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputErrorText,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputErrorJson,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutputContent,
]


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResult(BaseModel):
    """Tool result content part of a prompt.

    It contains the result of the tool call with the matching ID.
    """

    output: V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResultOutput
    """Result of the tool call. This is a JSON-serializable object."""

    tool_call_id: str = FieldInfo(alias="toolCallId")
    """ID of the tool call that this result is associated with."""

    tool_name: str = FieldInfo(alias="toolName")
    """Name of the tool that generated this result."""

    type: Literal["tool-result"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolApprovalRequest(BaseModel):
    """Tool approval request prompt part."""

    approval_id: str = FieldInfo(alias="approvalId")
    """ID of the tool approval."""

    tool_call_id: str = FieldInfo(alias="toolCallId")
    """ID of the tool call that the approval request is for."""

    type: Literal["tool-approval-request"]

    is_automatic: Optional[bool] = FieldInfo(alias="isAutomatic", default=None)
    """Flag indicating whether the tool was automatically approved or denied."""

    signature: Optional[str] = None
    """HMAC-SHA256 signature binding this approval to its tool call.

    Present only when `experimental_toolApprovalSecret` is configured.
    """


V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Text,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Custom,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1File,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1Reasoning,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ReasoningFile,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolCall,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolResult,
    V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1ToolApprovalRequest,
]


class V1AutomateEventAIGenerationDataMessageAssistant(BaseModel):
    """An assistant message.

    It can contain text, tool calls, or a combination of text and tool calls.
    """

    content: Union[str, List[V1AutomateEventAIGenerationDataMessageAssistantContentUnionMember1]]
    """Content of an assistant message.

    It can be a string or an array of text, image, reasoning, redacted reasoning,
    and tool call parts.
    """

    role: Literal["assistant"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputText(BaseModel):
    type: Literal["text"]
    """Text tool output that should be directly sent to the API."""

    value: str

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputJson(BaseModel):
    type: Literal["json"]

    value: Union[
        str,
        float,
        bool,
        Dict[
            str,
            Union[
                str,
                float,
                bool,
                Dict[str, Union[str, float, bool, List[object], object]],
                List[Union[str, float, bool, List[object], object, None]],
            ],
        ],
        List[Union[str, float, bool, List[object], object, None]],
        None,
    ] = None
    """A JSON value can be a string, number, boolean, object, array, or null.

    JSON values can be serialized and deserialized by the JSON.stringify and
    JSON.parse methods.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputExecutionDenied(BaseModel):
    type: Literal["execution-denied"]
    """Type when the user has denied the execution of the tool call."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""

    reason: Optional[str] = None
    """Optional reason for the execution denial."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputErrorText(BaseModel):
    type: Literal["error-text"]

    value: str

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputErrorJson(BaseModel):
    type: Literal["error-json"]

    value: Union[
        str,
        float,
        bool,
        Dict[
            str,
            Union[
                str,
                float,
                bool,
                Dict[str, Union[str, float, bool, List[object], object]],
                List[Union[str, float, bool, List[object], object, None]],
            ],
        ],
        List[Union[str, float, bool, List[object], object, None]],
        None,
    ] = None
    """A JSON value can be a string, number, boolean, object, array, or null.

    JSON values can be serialized and deserialized by the JSON.stringify and
    JSON.parse methods.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueText(BaseModel):
    text: str
    """Text content."""

    type: Literal["text"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataUnionMember1Buffer(
    BaseModel
):
    byte_length: float = FieldInfo(alias="byteLength")


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataUnionMember1(
    BaseModel
):
    buffer: (
        V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataUnionMember1Buffer
    )

    byte_length: float = FieldInfo(alias="byteLength")

    byte_offset: float = FieldInfo(alias="byteOffset")

    bytes_per_element: float = FieldInfo(alias="BYTES_PER_ELEMENT")

    length: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, float] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> float: ...
    else:
        __pydantic_extra__: Dict[str, float]


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataByteLength(
    BaseModel
):
    byte_length: float = FieldInfo(alias="byteLength")


V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataData: TypeAlias = Union[
    str,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataUnionMember1,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataDataByteLength,
    V1GlobalBuffer,
]


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataData(BaseModel):
    """
    File data variant containing raw bytes (`Uint8Array`, `ArrayBuffer`, or `Buffer`) or a base64-encoded string.

    This is slightly more permissive than `SharedV4FileDataData`.
    """

    data: V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataDataData
    """Data content.

    Can either be a base64-encoded string, a Uint8Array, an ArrayBuffer, or a
    Buffer.
    """

    type: Literal["data"]


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataURL(BaseModel):
    """File data variant containing a URL that points to the file."""

    type: Literal["url"]

    url: str


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataReference(BaseModel):
    """File data variant containing a provider reference (`{ [provider]: id }`)."""

    reference: Dict[str, str]
    """A mapping of provider names to provider-specific file identifiers.

    Provider references allow files to be identified across different providers
    without re-uploading, by storing each provider's own identifier for the same
    logical file.

    `ts { "openai": "file-abc123", "anthropic": "file-xyz789" } `

    The `type?: never` constraint excludes any object that has a `type` property, so
    a `SharedV4ProviderReference` cannot be confused with a tagged file-data shape
    (e.g. `{ type: 'data', data }` or `{ type: 'reference', reference }`) when both
    appear in the same union.
    """

    type: Literal["reference"]


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataText(BaseModel):
    """File data variant containing inline text content (e.g.

    an inline text document).
    """

    text: str

    type: Literal["text"]


V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileData: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataData,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataURL,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataReference,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileDataText,
]


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFile(BaseModel):
    data: V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileData
    """File data as a tagged discriminated union:

    - `{ type: 'data', data }`: raw bytes (base64 string, Uint8Array, ArrayBuffer,
      Buffer)
    - `{ type: 'url', url }`: a URL that points to the file
    - `{ type: 'reference', reference }`: a provider reference from `uploadFile`
    - `{ type: 'text', text }`: inline text content (e.g. an inline text document)
    """

    media_type: str = FieldInfo(alias="mediaType")
    """Either a full IANA media type (`type/subtype`, e.g.

    `image/png`) or just the top-level IANA segment (e.g. `image`, `audio`, `video`,
    `text`).

    `*`-subtype wildcards (e.g. `image/*`) are normalized as equivalent to the
    top-level segment alone (e.g. `image`). Providers can use the helpers in
    `@ai-sdk/provider-utils` (`isFullMediaType`, `getTopLevelMediaType`,
    `detectMediaType`) to resolve the field according to their API requirements.
    """

    type: Literal["file"]

    filename: Optional[str] = None
    """Optional filename of the file."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileURL(BaseModel):
    type: Literal["file-url"]
    """Deprecated.

    Use 'file' with mediaType and tagged data instead:
    `{ type: 'file', mediaType, data: { type: 'url', url: new URL(url) } }`.
    """

    url: str
    """URL of the file."""

    media_type: Optional[str] = FieldInfo(alias="mediaType", default=None)
    """IANA media type."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileID(BaseModel):
    file_id: Union[str, Dict[str, str]] = FieldInfo(alias="fileId")
    """ID of the file.

    If you use multiple providers, you need to specify the provider specific ids
    using the Record option. The key is the provider name, e.g. 'openai' or
    'anthropic'.
    """

    type: Literal["file-id"]
    """Deprecated.

    Use 'file' with tagged data instead:
    `{ type: 'file', mediaType, data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileReference(BaseModel):
    provider_reference: Dict[str, str] = FieldInfo(alias="providerReference")
    """Provider-specific references for the file.

    The key is the provider name, e.g. 'openai' or 'anthropic'.
    """

    type: Literal["file-reference"]
    """Deprecated.

    Use 'file' with tagged data instead:
    `{ type: 'file', mediaType, data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageData(BaseModel):
    data: str
    """Base-64 encoded image data."""

    media_type: str = FieldInfo(alias="mediaType")
    """IANA media type."""

    type: Literal["image-data"]
    """Deprecated.

    Use 'file' with mediaType (e.g. 'image' or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'data', data } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageURL(BaseModel):
    type: Literal["image-url"]
    """Deprecated.

    Use 'file' with `mediaType: 'image'` (or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'url', url: new URL(url) } }`.
    """

    url: str
    """URL of the image."""

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageFileID(BaseModel):
    file_id: Union[str, Dict[str, str]] = FieldInfo(alias="fileId")
    """Image that is referenced using a provider file id.

    If you use multiple providers, you need to specify the provider specific ids
    using the Record option. The key is the provider name, e.g. 'openai' or
    'anthropic'.
    """

    type: Literal["image-file-id"]
    """Deprecated.

    Use 'file' with `mediaType: 'image'` (or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageFileReference(BaseModel):
    provider_reference: Dict[str, str] = FieldInfo(alias="providerReference")
    """Provider-specific references for the image file.

    The key is the provider name, e.g. 'openai' or 'anthropic'.
    """

    type: Literal["image-file-reference"]
    """Deprecated.

    Use 'file' with `mediaType: 'image'` (or a specific `image/*` subtype) and
    tagged data instead:
    `{ type: 'file', mediaType: 'image', data: { type: 'reference', reference } }`.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueCustom(BaseModel):
    type: Literal["custom"]
    """Custom content part.

    This can be used to implement provider-specific content parts.
    """

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Provider-specific options."""


V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValue: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueText,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFile,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileData,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileURL,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileID,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueFileReference,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageData,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageURL,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageFileID,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueImageFileReference,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValueCustom,
]


class V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContent(BaseModel):
    type: Literal["content"]

    value: List[V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContentValue]


V1AutomateEventAIGenerationDataMessageToolContentToolResultOutput: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputText,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputJson,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputExecutionDenied,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputErrorText,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputErrorJson,
    V1AutomateEventAIGenerationDataMessageToolContentToolResultOutputContent,
]


class V1AutomateEventAIGenerationDataMessageToolContentToolResult(BaseModel):
    """Tool result content part of a prompt.

    It contains the result of the tool call with the matching ID.
    """

    output: V1AutomateEventAIGenerationDataMessageToolContentToolResultOutput
    """Result of the tool call. This is a JSON-serializable object."""

    tool_call_id: str = FieldInfo(alias="toolCallId")
    """ID of the tool call that this result is associated with."""

    tool_name: str = FieldInfo(alias="toolName")
    """Name of the tool that generated this result."""

    type: Literal["tool-result"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


class V1AutomateEventAIGenerationDataMessageToolContentToolApprovalResponse(BaseModel):
    """Tool approval response prompt part."""

    approval_id: str = FieldInfo(alias="approvalId")
    """ID of the tool approval."""

    approved: bool
    """Flag indicating whether the approval was granted or denied."""

    type: Literal["tool-approval-response"]

    provider_executed: Optional[bool] = FieldInfo(alias="providerExecuted", default=None)
    """Flag indicating whether the tool call is provider-executed.

    Only provider-executed tool approval responses should be sent to the model.
    """

    reason: Optional[str] = None
    """Optional reason for the approval or denial."""


V1AutomateEventAIGenerationDataMessageToolContent: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageToolContentToolResult,
    V1AutomateEventAIGenerationDataMessageToolContentToolApprovalResponse,
]


class V1AutomateEventAIGenerationDataMessageTool(BaseModel):
    """A tool message. It contains the result of one or more tool calls."""

    content: List[V1AutomateEventAIGenerationDataMessageToolContent]
    """Content of a tool message. It is an array of tool result parts."""

    role: Literal["tool"]

    provider_options: Optional[
        Dict[
            str,
            Dict[
                str,
                Union[
                    str,
                    float,
                    bool,
                    Dict[str, Union[str, float, bool, List[object], object]],
                    List[Union[str, float, bool, List[object], object, None]],
                ],
            ],
        ]
    ] = FieldInfo(alias="providerOptions", default=None)
    """Additional provider-specific metadata.

    They are passed through to the provider from the AI SDK and enable
    provider-specific functionality that can be fully encapsulated in the provider.
    """


V1AutomateEventAIGenerationDataMessage: TypeAlias = Union[
    V1AutomateEventAIGenerationDataMessageSystem,
    V1AutomateEventAIGenerationDataMessageUser,
    V1AutomateEventAIGenerationDataMessageAssistant,
    V1AutomateEventAIGenerationDataMessageTool,
]


class V1AutomateEventAIGenerationData(BaseModel):
    """Event data when AI generation occurs"""

    finish_reason: Literal["stop", "length", "content-filter", "tool-calls", "error", "other"] = FieldInfo(
        alias="finishReason"
    )

    iteration_id: str = FieldInfo(alias="iterationId")

    prompt: str

    schema_: object = FieldInfo(alias="schema")

    timestamp: float

    usage: V1AutomateEventAIGenerationDataUsage

    messages: Optional[List[V1AutomateEventAIGenerationDataMessage]] = None

    object: Optional[builtins.object] = None

    provider_metadata: Optional[Dict[str, builtins.object]] = FieldInfo(alias="providerMetadata", default=None)

    temperature: Optional[float] = None

    warnings: Optional[List[builtins.object]] = None


class V1AutomateEventAIGeneration(BaseModel):
    """Envelope for the "ai:generation" event from /v1/automate."""

    data: V1AutomateEventAIGenerationData
    """Event data when AI generation occurs"""

    event: Literal["ai:generation"]


class V1AutomateEventAIGenerationErrorData(BaseModel):
    """Event data when AI generation error occurs"""

    error: str

    iteration_id: str = FieldInfo(alias="iterationId")

    prompt: str

    schema_: object = FieldInfo(alias="schema")

    timestamp: float

    messages: Optional[List[object]] = None


class V1AutomateEventAIGenerationError(BaseModel):
    """Envelope for the "ai:generation:error" event from /v1/automate."""

    data: V1AutomateEventAIGenerationErrorData
    """Event data when AI generation error occurs"""

    event: Literal["ai:generation:error"]


class V1AutomateEventBrowserActionCompletedData(BaseModel):
    """Event data for action results"""

    iteration_id: str = FieldInfo(alias="iterationId")

    success: bool

    timestamp: float

    error: Optional[str] = None


class V1AutomateEventBrowserActionCompleted(BaseModel):
    """Envelope for the "browser:action_completed" event from /v1/automate."""

    data: V1AutomateEventBrowserActionCompletedData
    """Event data for action results"""

    event: Literal["browser:action_completed"]


class V1AutomateEventBrowserActionStartedData(BaseModel):
    """Event data for action execution"""

    action: str

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float

    ref: Optional[str] = None

    value: Optional[str] = None


class V1AutomateEventBrowserActionStarted(BaseModel):
    """Envelope for the "browser:action_started" event from /v1/automate."""

    data: V1AutomateEventBrowserActionStartedData
    """Event data for action execution"""

    event: Literal["browser:action_started"]


class V1AutomateEventBrowserNavigatedData(BaseModel):
    """Event data when navigating to a page"""

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float

    title: str

    url: str


class V1AutomateEventBrowserNavigated(BaseModel):
    """Envelope for the "browser:navigated" event from /v1/automate."""

    data: V1AutomateEventBrowserNavigatedData
    """Event data when navigating to a page"""

    event: Literal["browser:navigated"]


class V1AutomateEventBrowserReconnectedData(BaseModel):
    """Event data when the browser reconnects after a mid-task disconnect"""

    endpoint_index: float = FieldInfo(alias="endpointIndex")
    """1-based index of the CDP endpoint now in use"""

    iteration_id: str = FieldInfo(alias="iterationId")

    starting_url: str = FieldInfo(alias="startingUrl")
    """The original starting URL the agent is restarting execution from"""

    timestamp: float

    total: float
    """Total number of configured CDP endpoints"""


class V1AutomateEventBrowserReconnected(BaseModel):
    """Envelope for the "browser:reconnected" event from /v1/automate."""

    data: V1AutomateEventBrowserReconnectedData
    """Event data when the browser reconnects after a mid-task disconnect"""

    event: Literal["browser:reconnected"]


class V1AutomateEventBrowserScreenshotCapturedData(BaseModel):
    """Event data for screenshot capture"""

    format: Literal["jpeg", "png"]

    iteration_id: str = FieldInfo(alias="iterationId")

    size: float

    timestamp: float


class V1AutomateEventBrowserScreenshotCaptured(BaseModel):
    """Envelope for the "browser:screenshot_captured" event from /v1/automate."""

    data: V1AutomateEventBrowserScreenshotCapturedData
    """Event data for screenshot capture"""

    event: Literal["browser:screenshot_captured"]


class V1AutomateEventBrowserScreenshotCapturedImageData(BaseModel):
    """
    Event data for screenshot image capture with full image data This event contains the complete screenshot and can be very large
    """

    image: str

    iteration_id: str = FieldInfo(alias="iterationId")

    media_type: Literal["image/jpeg", "image/png"] = FieldInfo(alias="mediaType")

    timestamp: float


class V1AutomateEventBrowserScreenshotCapturedImage(BaseModel):
    """Envelope for the "browser:screenshot_captured_image" event from /v1/automate."""

    data: V1AutomateEventBrowserScreenshotCapturedImageData
    """
    Event data for screenshot image capture with full image data This event contains
    the complete screenshot and can be very large
    """

    event: Literal["browser:screenshot_captured_image"]


class V1AutomateEventCdpEndpointConnectedData(BaseModel):
    """Event data when a CDP endpoint is successfully connected to"""

    endpoint_index: float = FieldInfo(alias="endpointIndex")
    """1-based index of the endpoint that connected"""

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float

    total: float
    """Total number of configured CDP endpoints"""


class V1AutomateEventCdpEndpointConnected(BaseModel):
    """Envelope for the "cdp:endpoint_connected" event from /v1/automate."""

    data: V1AutomateEventCdpEndpointConnectedData
    """Event data when a CDP endpoint is successfully connected to"""

    event: Literal["cdp:endpoint_connected"]


class V1AutomateEventCdpEndpointCycleData(BaseModel):
    """Event data when a CDP endpoint fails and the next one is being tried"""

    attempt: float
    """1-based index of the endpoint attempt that failed"""

    error: str
    """
    Sanitized error identifier from the failed connection attempt (error.name, not
    error.message — full messages may contain endpoint URLs)
    """

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float

    total: float
    """Total number of configured CDP endpoints"""


class V1AutomateEventCdpEndpointCycle(BaseModel):
    """Envelope for the "cdp:endpoint_cycle" event from /v1/automate."""

    data: V1AutomateEventCdpEndpointCycleData
    """Event data when a CDP endpoint fails and the next one is being tried"""

    event: Literal["cdp:endpoint_cycle"]


class V1AutomateEventCompleteDataStats(BaseModel):
    """Execution statistics"""

    actions: float

    duration_ms: float = FieldInfo(alias="durationMs")

    end_time: float = FieldInfo(alias="endTime")

    iterations: float

    start_time: float = FieldInfo(alias="startTime")


class V1AutomateEventCompleteDataError(BaseModel):
    """Structured error information for failed tasks"""

    code: Literal["TASK_ABORTED", "MAX_ITERATIONS", "MAX_ERRORS", "TASK_FAILED", "ITERATION_TIMEOUT"]
    """Error codes for task failures"""

    message: str
    """Human-readable error message"""


class V1AutomateEventCompleteData(BaseModel):
    """Payload for the `complete` stream event.

    Structurally identical to TaskExecutionResult from webAgent.ts — the `complete` event's data is the agent's final TaskExecutionResult, stringified onto the SSE stream.
    """

    final_answer: Optional[str] = FieldInfo(alias="finalAnswer", default=None)
    """Final answer or result from the agent"""

    stats: V1AutomateEventCompleteDataStats
    """Execution statistics"""

    success: bool
    """Whether the task completed successfully"""

    error: Optional[V1AutomateEventCompleteDataError] = None
    """Structured error information for failed tasks"""

    validation_outcome: Optional[Literal["accepted", "force-accepted"]] = FieldInfo(
        alias="validationOutcome", default=None
    )
    """How validation resolved when a final answer was accepted:

    - "accepted": validator returned complete/excellent
    - "force-accepted": validator never accepted but maxValidationAttempts was hit
    - undefined: no answer was ever accepted (task aborted, max iterations, error,
      or validation rejected without reaching force-accept)
    """


class V1AutomateEventComplete(BaseModel):
    """Envelope for the "complete" event from /v1/automate."""

    data: V1AutomateEventCompleteData
    """Payload for the `complete` stream event.

    Structurally identical to TaskExecutionResult from webAgent.ts — the `complete`
    event's data is the agent's final TaskExecutionResult, stringified onto the SSE
    stream.
    """

    event: Literal["complete"]


class V1AutomateEventDone(BaseModel):
    """Envelope for the "done" event from /v1/automate."""

    data: Dict[str, object]
    """Payload for the `done` stream terminator event.

    Empty today; reserved for future metadata.
    """

    event: Literal["done"]


class V1AutomateEventErrorDataError(BaseModel):
    code: str

    message: str

    timestamp: str
    """ISO-8601 timestamp"""


class V1AutomateEventErrorData(BaseModel):
    """Payload for the top-level `error` stream event.

    Emitted when an uncaught error escapes the task runner. Mirrors `ErrorResponse` from the server package's `taskRunner.ts` — kept structurally aligned so schema and runtime stay consistent. Distinct from agent-level error events like `ai:generation:error` and `task:validation_error`, which are emitted through the normal event emitter during the agent loop.
    """

    error: V1AutomateEventErrorDataError

    success: Literal[False]


class V1AutomateEventError(BaseModel):
    """Envelope for the "error" event from /v1/automate."""

    data: V1AutomateEventErrorData
    """Payload for the top-level `error` stream event.

    Emitted when an uncaught error escapes the task runner. Mirrors `ErrorResponse`
    from the server package's `taskRunner.ts` — kept structurally aligned so schema
    and runtime stay consistent. Distinct from agent-level error events like
    `ai:generation:error` and `task:validation_error`, which are emitted through the
    normal event emitter during the agent loop.
    """

    event: Literal["error"]


class V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember0(BaseModel):
    description: str

    hostnames: List[str]

    kind: Literal["add-trusted-hostnames"]


class V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember1(BaseModel):
    description: str

    kind: Literal["enable-interactive-mode"]


class V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember2(BaseModel):
    description: str

    kind: Literal["enable-unsafe-mode"]


V1AutomateEventFirewallBlockedNonInteractiveDataRemediation: TypeAlias = Union[
    V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember0,
    V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember1,
    V1AutomateEventFirewallBlockedNonInteractiveDataRemediationUnionMember2,
]


class V1AutomateEventFirewallBlockedNonInteractiveData(BaseModel):
    form_action_hostnames: List[str] = FieldInfo(alias="formActionHostnames")

    iteration_id: str = FieldInfo(alias="iterationId")

    kind: Literal["freeform-fill", "form-submission", "navigation"]

    page_hostname: Optional[str] = FieldInfo(alias="pageHostname", default=None)

    reason: str

    remediations: List[V1AutomateEventFirewallBlockedNonInteractiveDataRemediation]

    timestamp: float


class V1AutomateEventFirewallBlockedNonInteractive(BaseModel):
    """Envelope for the "firewall:blocked_non_interactive" event from /v1/automate."""

    data: V1AutomateEventFirewallBlockedNonInteractiveData

    event: Literal["firewall:blocked_non_interactive"]


class V1AutomateEventInteractiveFormDataErrorDataField(BaseModel):
    """A single form field the agent needs data for."""

    field_type: Literal[
        "text", "email", "phone", "date", "number", "select", "checkbox", "radio", "textarea", "password", "other"
    ] = FieldInfo(alias="fieldType")
    """Semantic field type"""

    label: str
    """The field's visible label"""

    ref: str
    """Element ref from the accessibility tree (e.g., "E42")"""

    required: bool
    """Whether this field must be filled"""

    current_value: Optional[str] = FieldInfo(alias="currentValue", default=None)
    """Current value if already partially filled"""

    description: Optional[str] = None
    """Additional context (e.g., validation error message on re-request)"""

    options: Optional[List[str]] = None
    """Available options for select/radio fields"""


class V1AutomateEventInteractiveFormDataErrorData(BaseModel):
    """Event data when form validation fails and the agent re-requests data.

    Carries both the error context and the fields that need new values. Callers respond to this the same way as a request event.
    """

    field_errors: Dict[str, str] = FieldInfo(alias="fieldErrors")
    """Per-field error messages from validation (field ref -> error text)"""

    fields: List[V1AutomateEventInteractiveFormDataErrorDataField]

    form_description: str = FieldInfo(alias="formDescription")

    iteration_id: str = FieldInfo(alias="iterationId")

    page_title: str = FieldInfo(alias="pageTitle")

    page_url: str = FieldInfo(alias="pageUrl")

    request_id: str = FieldInfo(alias="requestId")

    timestamp: float


class V1AutomateEventInteractiveFormDataError(BaseModel):
    """Envelope for the "interactive:form_data:error" event from /v1/automate."""

    data: V1AutomateEventInteractiveFormDataErrorData
    """Event data when form validation fails and the agent re-requests data.

    Carries both the error context and the fields that need new values. Callers
    respond to this the same way as a request event.
    """

    event: Literal["interactive:form_data:error"]


class V1AutomateEventInteractiveFormDataRequestDataField(BaseModel):
    """A single form field the agent needs data for."""

    field_type: Literal[
        "text", "email", "phone", "date", "number", "select", "checkbox", "radio", "textarea", "password", "other"
    ] = FieldInfo(alias="fieldType")
    """Semantic field type"""

    label: str
    """The field's visible label"""

    ref: str
    """Element ref from the accessibility tree (e.g., "E42")"""

    required: bool
    """Whether this field must be filled"""

    current_value: Optional[str] = FieldInfo(alias="currentValue", default=None)
    """Current value if already partially filled"""

    description: Optional[str] = None
    """Additional context (e.g., validation error message on re-request)"""

    options: Optional[List[str]] = None
    """Available options for select/radio fields"""


class V1AutomateEventInteractiveFormDataRequestData(BaseModel):
    """Event data when the agent requests user data for form fields"""

    fields: List[V1AutomateEventInteractiveFormDataRequestDataField]

    form_description: str = FieldInfo(alias="formDescription")

    iteration_id: str = FieldInfo(alias="iterationId")

    page_title: str = FieldInfo(alias="pageTitle")

    page_url: str = FieldInfo(alias="pageUrl")

    request_id: str = FieldInfo(alias="requestId")

    timestamp: float


class V1AutomateEventInteractiveFormDataRequest(BaseModel):
    """Envelope for the "interactive:form_data:request" event from /v1/automate."""

    data: V1AutomateEventInteractiveFormDataRequestData
    """Event data when the agent requests user data for form fields"""

    event: Literal["interactive:form_data:request"]


class V1AutomateEventSystemDebugCompressionData(BaseModel):
    """Event data for compression debug info"""

    compressed_size: float = FieldInfo(alias="compressedSize")

    compression_percent: float = FieldInfo(alias="compressionPercent")

    iteration_id: str = FieldInfo(alias="iterationId")

    original_size: float = FieldInfo(alias="originalSize")

    timestamp: float


class V1AutomateEventSystemDebugCompression(BaseModel):
    """Envelope for the "system:debug_compression" event from /v1/automate."""

    data: V1AutomateEventSystemDebugCompressionData
    """Event data for compression debug info"""

    event: Literal["system:debug_compression"]


class V1AutomateEventSystemDebugMessageData(BaseModel):
    """Event data for message debug info"""

    iteration_id: str = FieldInfo(alias="iterationId")

    messages: List[object]

    timestamp: float


class V1AutomateEventSystemDebugMessage(BaseModel):
    """Envelope for the "system:debug_message" event from /v1/automate."""

    data: V1AutomateEventSystemDebugMessageData
    """Event data for message debug info"""

    event: Literal["system:debug_message"]


class V1AutomateEventSystemDebugNoToolCallData(BaseModel):
    """Event data for a generation that returned no tool call at all.

    The agent recovers by feeding the error back to the model, but the turn is spent — so a high rate of these silently drains the iteration budget. The two causes need opposite fixes and are only distinguishable by `finishReason`: "stop" means the model answered in prose instead of calling a tool, while "length" means it was truncated before the call completed.
    """

    finish_reason: str = FieldInfo(alias="finishReason")
    """Why the provider stopped generating (e.g. "stop", "length", "content-filter")."""

    iteration_id: str = FieldInfo(alias="iterationId")

    text_length: float = FieldInfo(alias="textLength")
    """Length of the prose the model returned instead of a tool call."""

    text_preview: str = FieldInfo(alias="textPreview")
    """Leading characters of that prose, for diagnosis. Truncated."""

    timestamp: float


class V1AutomateEventSystemDebugNoToolCall(BaseModel):
    """Envelope for the "system:debug_no_tool_call" event from /v1/automate."""

    data: V1AutomateEventSystemDebugNoToolCallData
    """Event data for a generation that returned no tool call at all.

    The agent recovers by feeding the error back to the model, but the turn is spent
    — so a high rate of these silently drains the iteration budget. The two causes
    need opposite fixes and are only distinguishable by `finishReason`: "stop" means
    the model answered in prose instead of calling a tool, while "length" means it
    was truncated before the call completed.
    """

    event: Literal["system:debug_no_tool_call"]


class V1AutomateEventSystemDebugToolDropData(BaseModel):
    """
    Event data for tool-drop diagnostics: emitted when a provider returns more than one tool call in a single turn and the extras are dropped. The system prompt instructs the model to call exactly one tool per turn, but some providers occasionally return multiple — this event surfaces those cases so they can be observed instead of silently lost.
    """

    dropped_count: float = FieldInfo(alias="droppedCount")
    """Number of tool calls that were dropped (returnedCount - 1)."""

    dropped_tools: List[str] = FieldInfo(alias="droppedTools")
    """Names of the dropped tools (in original order, excluding the first)."""

    iteration_id: str = FieldInfo(alias="iterationId")

    kept_tool: str = FieldInfo(alias="keptTool")
    """Name of the tool that was kept (first in the provider's response)."""

    timestamp: float


class V1AutomateEventSystemDebugToolDrop(BaseModel):
    """Envelope for the "system:debug_tool_drop" event from /v1/automate."""

    data: V1AutomateEventSystemDebugToolDropData
    """
    Event data for tool-drop diagnostics: emitted when a provider returns more than
    one tool call in a single turn and the extras are dropped. The system prompt
    instructs the model to call exactly one tool per turn, but some providers
    occasionally return multiple — this event surfaces those cases so they can be
    observed instead of silently lost.
    """

    event: Literal["system:debug_tool_drop"]


class V1AutomateEventTaskAbortedData(BaseModel):
    """Event data when a task is aborted"""

    final_answer: str = FieldInfo(alias="finalAnswer")

    iteration_id: str = FieldInfo(alias="iterationId")

    reason: str

    timestamp: float


class V1AutomateEventTaskAborted(BaseModel):
    """Envelope for the "task:aborted" event from /v1/automate."""

    data: V1AutomateEventTaskAbortedData
    """Event data when a task is aborted"""

    event: Literal["task:aborted"]


class V1AutomateEventTaskCompletedData(BaseModel):
    """Event data when a task is completed"""

    final_answer: Optional[str] = FieldInfo(alias="finalAnswer", default=None)

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float

    success: Optional[bool] = None

    validation_outcome: Optional[Literal["accepted", "force-accepted"]] = FieldInfo(
        alias="validationOutcome", default=None
    )
    """How validation resolved when a final answer was accepted:

    - "accepted": validator returned complete/excellent
    - "force-accepted": validator never accepted but maxValidationAttempts was hit
    - undefined: validation didn't run (task aborted, max iterations, etc.)

    Mirrors `TaskExecutionResult.validationOutcome`; consumers can read the outcome
    from this event without needing the function return value.
    """


class V1AutomateEventTaskCompleted(BaseModel):
    """Envelope for the "task:completed" event from /v1/automate."""

    data: V1AutomateEventTaskCompletedData
    """Event data when a task is completed"""

    event: Literal["task:completed"]


class V1AutomateEventTaskMetricsData(BaseModel):
    ai_generation_count: float = FieldInfo(alias="aiGenerationCount")

    ai_generation_error_count: float = FieldInfo(alias="aiGenerationErrorCount")

    event_counts: Dict[str, float] = FieldInfo(alias="eventCounts")

    iteration_id: str = FieldInfo(alias="iterationId")

    step_count: float = FieldInfo(alias="stepCount")

    timestamp: float

    tool_execution_error_count: float = FieldInfo(alias="toolExecutionErrorCount")

    total_input_tokens: float = FieldInfo(alias="totalInputTokens")

    total_output_tokens: float = FieldInfo(alias="totalOutputTokens")


class V1AutomateEventTaskMetrics(BaseModel):
    """Envelope for the "task:metrics" event from /v1/automate."""

    data: V1AutomateEventTaskMetricsData

    event: Literal["task:metrics"]


class V1AutomateEventTaskMetricsIncrementalData(BaseModel):
    ai_generation_count: float = FieldInfo(alias="aiGenerationCount")

    ai_generation_error_count: float = FieldInfo(alias="aiGenerationErrorCount")

    event_counts: Dict[str, float] = FieldInfo(alias="eventCounts")

    iteration_id: str = FieldInfo(alias="iterationId")

    step_count: float = FieldInfo(alias="stepCount")

    timestamp: float

    tool_execution_error_count: float = FieldInfo(alias="toolExecutionErrorCount")

    total_input_tokens: float = FieldInfo(alias="totalInputTokens")

    total_output_tokens: float = FieldInfo(alias="totalOutputTokens")


class V1AutomateEventTaskMetricsIncremental(BaseModel):
    """Envelope for the "task:metrics_incremental" event from /v1/automate."""

    data: V1AutomateEventTaskMetricsIncrementalData

    event: Literal["task:metrics_incremental"]


class V1AutomateEventTaskSetupData(BaseModel):
    """Event data when a task is setup"""

    browser_name: str = FieldInfo(alias="browserName")

    iteration_id: str = FieldInfo(alias="iterationId")

    task: str

    timestamp: float

    data: Optional[object] = None

    guardrails: Optional[str] = None

    has_api_key: Optional[bool] = FieldInfo(alias="hasApiKey", default=None)

    key_source: Optional[Literal["global", "env", "not_set"]] = FieldInfo(alias="keySource", default=None)

    model: Optional[str] = None

    provider: Optional[str] = None

    proxy: Optional[str] = None

    pw_cdp_endpoint: Optional[str] = FieldInfo(alias="pwCdpEndpoint", default=None)

    pw_cdp_endpoint_count: Optional[float] = FieldInfo(alias="pwCdpEndpointCount", default=None)
    """Total number of CDP endpoints configured (index, not URLs)"""

    pw_cdp_endpoints: Optional[List[str]] = FieldInfo(alias="pwCdpEndpoints", default=None)

    pw_endpoint: Optional[str] = FieldInfo(alias="pwEndpoint", default=None)

    url: Optional[str] = None

    vision: Optional[bool] = None


class V1AutomateEventTaskSetup(BaseModel):
    """Envelope for the "task:setup" event from /v1/automate."""

    data: V1AutomateEventTaskSetupData
    """Event data when a task is setup"""

    event: Literal["task:setup"]


class V1AutomateEventTaskStartedData(BaseModel):
    """Event data when a task is started"""

    iteration_id: str = FieldInfo(alias="iterationId")

    plan: str

    success_criteria: str = FieldInfo(alias="successCriteria")

    task: str

    timestamp: float

    url: str

    action_items: Optional[List[str]] = FieldInfo(alias="actionItems", default=None)


class V1AutomateEventTaskStarted(BaseModel):
    """Envelope for the "task:started" event from /v1/automate."""

    data: V1AutomateEventTaskStartedData
    """Event data when a task is started"""

    event: Literal["task:started"]


class V1AutomateEventTaskTraceContextData(BaseModel):
    """
    Payload for the task:trace_context event, the first event on /v1/automate and /v1/research streams. Carries the OpenTelemetry trace ID for this request, the same value as the X-Trace-Id response header. Quote it when contacting support, or use it to match a request to its usage.
    """

    trace_id: str = FieldInfo(alias="traceId")
    """W3C trace ID — 32-character lowercase hexadecimal string."""


class V1AutomateEventTaskTraceContext(BaseModel):
    """Envelope for the "task:trace_context" event from /v1/automate."""

    data: V1AutomateEventTaskTraceContextData
    """
    Payload for the task:trace_context event, the first event on /v1/automate and
    /v1/research streams. Carries the OpenTelemetry trace ID for this request, the
    same value as the X-Trace-Id response header. Quote it when contacting support,
    or use it to match a request to its usage.
    """

    event: Literal["task:trace_context"]


class V1AutomateEventTaskValidatedData(BaseModel):
    """Event data for task validation"""

    completion_quality: Literal["failed", "partial", "complete", "excellent"] = FieldInfo(alias="completionQuality")

    final_answer: str = FieldInfo(alias="finalAnswer")

    iteration_id: str = FieldInfo(alias="iterationId")

    observation: str

    timestamp: float

    feedback: Optional[str] = None


class V1AutomateEventTaskValidated(BaseModel):
    """Envelope for the "task:validated" event from /v1/automate."""

    data: V1AutomateEventTaskValidatedData
    """Event data for task validation"""

    event: Literal["task:validated"]


class V1AutomateEventTaskValidationErrorData(BaseModel):
    """Event data for validation errors during action response processing"""

    errors: List[str]

    iteration_id: str = FieldInfo(alias="iterationId")

    raw_response: object = FieldInfo(alias="rawResponse")

    retry_count: float = FieldInfo(alias="retryCount")

    timestamp: float


class V1AutomateEventTaskValidationError(BaseModel):
    """Envelope for the "task:validation_error" event from /v1/automate."""

    data: V1AutomateEventTaskValidationErrorData
    """Event data for validation errors during action response processing"""

    event: Literal["task:validation_error"]


class V1AutomateEventToolExecutionErrorData(BaseModel):
    """Event data when a tool the model invoked fails during execution.

    This is distinct from AI_GENERATION_ERROR: the model generation step succeeded (it produced a valid tool call), but executing that tool failed. For browser actions the failure is also reported via BROWSER_ACTION_COMPLETED (success: false); this event covers all recoverable tool failures, including non-browser tools (search, extract) that have no browser-action event.
    """

    error: str

    iteration_id: str = FieldInfo(alias="iterationId")

    timestamp: float

    action: Optional[str] = None
    """The action/tool name that failed, when available."""


class V1AutomateEventToolExecutionError(BaseModel):
    """Envelope for the "tool:execution:error" event from /v1/automate."""

    data: V1AutomateEventToolExecutionErrorData
    """Event data when a tool the model invoked fails during execution.

    This is distinct from AI_GENERATION_ERROR: the model generation step succeeded
    (it produced a valid tool call), but executing that tool failed. For browser
    actions the failure is also reported via BROWSER_ACTION_COMPLETED (success:
    false); this event covers all recoverable tool failures, including non-browser
    tools (search, extract) that have no browser-action event.
    """

    event: Literal["tool:execution:error"]


AutomateEvent: TypeAlias = Annotated[
    Union[
        V1AutomateEventAgentAction,
        V1AutomateEventAgentExtracted,
        V1AutomateEventAgentProcessing,
        V1AutomateEventAgentReasoned,
        V1AutomateEventAgentStatus,
        V1AutomateEventAgentStep,
        V1AutomateEventAgentWaiting,
        V1AutomateEventAIGeneration,
        V1AutomateEventAIGenerationError,
        V1AutomateEventBrowserActionCompleted,
        V1AutomateEventBrowserActionStarted,
        V1AutomateEventBrowserNavigated,
        V1AutomateEventBrowserReconnected,
        V1AutomateEventBrowserScreenshotCaptured,
        V1AutomateEventBrowserScreenshotCapturedImage,
        V1AutomateEventCdpEndpointConnected,
        V1AutomateEventCdpEndpointCycle,
        V1AutomateEventComplete,
        V1AutomateEventDone,
        V1AutomateEventError,
        V1AutomateEventFirewallBlockedNonInteractive,
        V1AutomateEventInteractiveFormDataError,
        V1AutomateEventInteractiveFormDataRequest,
        V1AutomateEventSystemDebugCompression,
        V1AutomateEventSystemDebugMessage,
        V1AutomateEventSystemDebugNoToolCall,
        V1AutomateEventSystemDebugToolDrop,
        V1AutomateEventTaskAborted,
        V1AutomateEventTaskCompleted,
        V1AutomateEventTaskMetrics,
        V1AutomateEventTaskMetricsIncremental,
        V1AutomateEventTaskSetup,
        V1AutomateEventTaskStarted,
        V1AutomateEventTaskTraceContext,
        V1AutomateEventTaskValidated,
        V1AutomateEventTaskValidationError,
        V1AutomateEventToolExecutionError,
    ],
    PropertyInfo(discriminator="event"),
]
