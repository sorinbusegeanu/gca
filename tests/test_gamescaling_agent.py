from __future__ import annotations

from types import SimpleNamespace






























def test_gamescaling_client_uses_actual_history_and_current_screenshot(monkeypatch):
    import base64
    import io
    from PIL import Image
    from types import SimpleNamespace

    from agents.gamescaling import GameScalingProposalClient

    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "red").save(buffer, format="JPEG")
    old_image = buffer.getvalue()
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "blue").save(buffer, format="JPEG")
    current_image = buffer.getvalue()
    client = GameScalingProposalClient(history_len=1)
    client.system_prompt = "official gamescaling prompt"
    observation = SimpleNamespace(image_bytes=current_image, execution_history=(
        {"observation_index": 2, "image_bytes": old_image,
         "executed_action": "ACTUAL INPUT"},
        {"observation_index": 3, "image_bytes": current_image,
         "executed_action": "SECOND ACTUAL INPUT"},
        {"observation_index": 4, "image_bytes": old_image,
         "executed_action": "UNCONFIRMED INPUT", "confirmed": False},
    ))
    messages = client._request_messages(observation)
    assert messages[0] == {"role": "system", "content": client.system_prompt}
    assert len(messages) == 4
    assert messages[2] == {"role": "assistant", "content": "SECOND ACTUAL INPUT"}




def test_gamescaling_client_sends_vllm_contract_and_translates_reply():
    import asyncio
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient

    buffer = io.BytesIO()
    Image.new("RGB", (320, 200), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices":[{"message":{"content":
                "<think></think><|action_start|>0 0 0 ; A ; ; ; ; ;<|action_end>"},
                "finish_reason":"stop"}],"usage":{"completion_tokens":12}}
    class Session:
        def post(self, url, *, json, timeout, headers):
            self.call = (url, json, timeout, headers)
            return Response()
        def close(self): pass
    client = GameScalingProposalClient(base_url="http://vllm.local/v1",
        model="served-checkpoint", max_tokens=64)
    client.session = Session()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs):
            self.events.append((kind, payload, kwargs))
    trace = Trace()
    client.trace_writer = trace
    captured = []
    client.debug_writer = SimpleNamespace(submit=lambda prompt, answer, **kwargs:
        captured.append((prompt, answer)))
    client.system_prompt = "native GameScaling prompt"
    observation = SimpleNamespace(image_bytes=buffer.getvalue(), public_info={
        "width":320,"height":200}, held_state={}, observation_id="ep:1", t=1.0)
    proposal = asyncio.run(client.decide(observation))

    url, body, timeout, headers = client.session.call
    assert url == "http://vllm.local/v1/chat/completions"
    assert body["model"] == "served-checkpoint"
    assert body["max_tokens"] == 64
    assert body["skip_special_tokens"] is False
    assert body["continue_final_message"] is True
    assert timeout == client.timeout_s
    assert proposal.controller_id == "gamescaling"
    assert proposal.decision.plan.actions[0]["steps"][0]["keys"] == ["a"]
    assert client.last_trace["gamescaling_inference_state"] == "completed"
    assert client.metrics["http_requests"] == 1
    assert client.metrics["model_calls"] == 1
    request = next(row for row in trace.events if row[0] == "model.request.created")
    response = next(row for row in trace.events if row[0] == "model.response")
    assert request[1]["request_id"] == response[1]["request_id"] == proposal.request_id
    assert request[1]["observation_id"] == response[1]["observation_id"] == "ep:1"
    assert response[1]["request_type"] == "gamescaling"
    assert response[1]["state"] == "completed"
    assert response[1]["model_response_received"] is True
    assert response[1]["response_latency_s"] == response[1]["latency_s"]
    assert response[1]["request_elapsed_s"] >= response[1]["response_latency_s"]
    assert response[1]["usage"] == {"completion_tokens": 12}
    assert response[1]["latency_s"] >= 0
    assert captured == [(body, Response().json())]
    assert len(client.metrics["model_response_latency_s"]) == 1
    assert client.metrics["model_response_latency_s"][0] >= 0


def test_strata_prefix_covers_stable_system_and_bootstrap_messages_only(tmp_path):
    import io
    from PIL import Image
    from agents.gamescaling import GameScalingProposalClient

    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices": [{"message": {"content": "{}"},
                "finish_reason": "stop"}], "usage": {
                    "prompt_tokens_details": {"cached_tokens": 6}}}

    class Session:
        def __init__(self): self.bodies = []
        def post(self, _url, *, json, **_kwargs):
            self.bodies.append(json)
            return Response()
        def close(self): pass

    images = []
    for name, colour in (("first.jpg", "red"), ("second.jpg", "blue")):
        path = tmp_path / name
        Image.new("RGB", (8, 8), colour).save(path, format="JPEG")
        images.append(path)

    client = GameScalingProposalClient(strata_prefix_cache=True)
    client.session = Session()
    schema = {"type": "object", "properties": {}, "required": []}
    stable_context = [{"role": "user", "content":
        "Episode bootstrap: same game, rules and available controls"}]
    client._run_structured("score is 1", [images[0]], schema,
        system_prompt="Stable strategic system instructions",
        text_context_messages=stable_context)
    client._run_structured("score is now 2", [images[1]], schema,
        system_prompt="Stable strategic system instructions",
        text_context_messages=stable_context)

    first, second = client.session.bodies
    assert first["strata_prefix"] == second["strata_prefix"] == {"messages": 2}
    assert len(first["messages"]) == len(second["messages"]) == 3
    assert first["messages"][:2] == second["messages"][:2]
    assert first["messages"][2]["role"] == second["messages"][2]["role"] == "user"
    assert first["messages"][2]["content"][0]["text"] == "score is 1"
    assert second["messages"][2]["content"][0]["text"] == "score is now 2"
    assert first["messages"][2]["content"][1] != second["messages"][2]["content"][1]
    assert client.metrics["cached_prompt_tokens"] == 12


def test_gamescaling_http_request_failure_still_counts_the_actual_post():
    import io
    import pytest
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Session:
        exc = TimeoutError
        def post(self, *_args, **_kwargs):
            raise self.exc("request failed")
    client = GameScalingProposalClient()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs): self.events.append((kind, payload, kwargs))
    trace = Trace()
    client.trace_writer = trace
    client.session = Session()
    with pytest.raises(TimeoutError):
        client._infer(SimpleNamespace(image_bytes=buffer.getvalue(),
            execution_history=(), observation_id="timeout", t=1))
    assert client.metrics["http_requests"] == 1
    assert client.metrics["model_calls"] == 1
    assert client.metrics["inference_failures"] == 1
    request = next(row for row in trace.events if row[0] == "model.request.created")
    response = next(row for row in trace.events if row[0] == "model.response")
    assert request[1]["request_id"] == response[1]["request_id"]
    assert response[1]["state"] == "timeout"
    client.session.exc = RuntimeError
    with pytest.raises(RuntimeError):
        client._infer(SimpleNamespace(image_bytes=buffer.getvalue(),
            execution_history=(), observation_id="failed", t=2), request_id="request-failed")
    failed_response = [row[1] for row in trace.events if row[0] == "model.response"][-1]
    assert failed_response["request_id"] == "request-failed"
    assert failed_response["state"] == "failed"
    assert client.metrics["model_calls"] == 2
    assert client.metrics["model_response_latency_s"] == []
    assert failed_response["model_response_received"] is False


def test_gamescaling_model_latency_stops_at_http_response_before_action_parsing():
    import io
    import pytest
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient

    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")

    class Response:
        status_code = 200
        def raise_for_status(self): pass
        def json(self): raise ValueError("bad response JSON")

    class Session:
        def post(self, *_args, **_kwargs): return Response()

    client = GameScalingProposalClient()
    client.session = Session()
    with pytest.raises(ValueError, match="bad response JSON"):
        client._infer(SimpleNamespace(image_bytes=buffer.getvalue(),
            execution_history=(), observation_id="parse-error", t=1))

    assert len(client.metrics["model_response_latency_s"]) == 1
    assert client.metrics["model_response_latency_s"][0] >= 0


def test_structured_truncated_and_invalid_responses_are_fully_accounted():
    import pytest
    from agents.gamescaling import GameScalingProposalClient, IncompleteStructuredResponse

    class Response:
        def __init__(self, content, finish="stop"):
            self.content, self.finish = content, finish
        def raise_for_status(self): pass
        def json(self): return {"choices": [{"message": {"content": self.content},
            "finish_reason": self.finish}], "usage": {"prompt_tokens": 11,
            "completion_tokens": 7, "prompt_tokens_details": {"cached_tokens": 5}}}

    class Session:
        def __init__(self): self.response = Response('{"partial":', "length")
        def post(self, *_args, **_kwargs): return self.response

    client = GameScalingProposalClient()
    client.session = Session()
    with pytest.raises(IncompleteStructuredResponse):
        client._run_structured("prompt", [], {"type": "object"})
    client.session.response = Response("not json")
    with pytest.raises(ValueError):
        client._run_structured("prompt", [], {"type": "object"})
    assert client.metrics["model_response_latency_s"] and len(
        client.metrics["model_response_latency_s"]) == 2
    assert client.metrics["prompt_tokens"] == 22
    assert client.metrics["completion_tokens"] == 14
    assert client.metrics["cached_prompt_tokens"] == 10


def test_async_structured_http_transport_is_cancelled_with_request_task():
    import asyncio
    import httpx
    from agents.gamescaling import GameScalingProposalClient

    async def exercise():
        entered = asyncio.Event()
        cancelled = asyncio.Event()
        async def handler(_request):
            entered.set()
            try:
                await asyncio.Future()
            except asyncio.CancelledError:
                cancelled.set()
                raise
        client = GameScalingProposalClient(timeout_s=30)
        client.async_transport = httpx.MockTransport(handler)
        task = asyncio.create_task(client.run_structured(prompt="x", image_paths=[],
            schema={"type": "object"}))
        await entered.wait()
        task.cancel()
        try:
            await task
        except asyncio.CancelledError:
            pass
        assert cancelled.is_set()
        assert client.metrics["http_requests"] == 1
    asyncio.run(exercise())


def test_gamescaling_empty_response_is_accounted_as_http_success_without_proposal():
    import asyncio, io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self): return {"choices": [{"message": {"content": "no action"}}],
                               "usage": {"prompt_tokens": 7, "completion_tokens": 3}}
    class Session:
        def post(self, *_args, **_kwargs): return Response()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs): self.events.append((kind, payload, kwargs))
    client = GameScalingProposalClient()
    trace = Trace()
    client.session, client.trace_writer = Session(), trace
    proposal = asyncio.run(client.decide(SimpleNamespace(image_bytes=buffer.getvalue(),
        execution_history=(), observation_id="empty", t=1)))
    response = next(row[1] for row in trace.events if row[0] == "model.response")
    assert proposal.decision.plan.actions == []
    assert response["state"] == "completed_empty"
    assert response["usage"] == {"prompt_tokens": 7, "completion_tokens": 3,
                                  "total_tokens": 10}
    assert client.metrics["model_calls"] == 1


def test_gamescaling_invalidated_inflight_response_keeps_terminal_accounting():
    import io
    from PIL import Image
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self): return {"choices": [{"message": {"content": "no action"}}]}
    class Session:
        def __init__(self, client): self.client = client
        def post(self, *_args, **_kwargs):
            self.client.invalidate_pending()
            return Response()
    class Trace:
        def __init__(self): self.events = []
        def emit(self, kind, payload, **kwargs): self.events.append((kind, payload, kwargs))
    client = GameScalingProposalClient()
    trace = Trace()
    client.trace_writer, client.session = trace, Session(client)
    client._infer(SimpleNamespace(image_bytes=buffer.getvalue(), execution_history=(),
        observation_id="invalidated", t=1), request_id="request-invalidated")
    response = next(row[1] for row in trace.events if row[0] == "model.response")
    assert response["request_id"] == "request-invalidated"
    assert response["state"] == "completed_empty"
    assert response["proposal_disposition"] == "invalidated"
    assert client.metrics["model_calls"] == 1






























def test_gamescaling_finish_episode_cancels_pending_request_without_waiting():
    import asyncio
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    class Client:
        metrics={}; last_trace={}
        async def close(self): pass
    async def run():
        policy = GameScalingCPUAdapter(client=Client(), explorer=SimpleNamespace(),
            lifecycle=SimpleNamespace(reset=lambda:None))
        async def pending(_observation):
            await asyncio.Event().wait()
        policy.client.decide = pending
        policy._task = asyncio.create_task(policy.client.decide(None))
        await asyncio.wait_for(policy.finish_episode(), timeout=.05)
        assert policy._task is None and not policy._cached_proposals
    asyncio.run(run())


def test_gamescaling_metrics_mirror_client_inference_counters():
    from types import SimpleNamespace
    from agents.gamescaling import GameScalingCPUAdapter
    client = SimpleNamespace(metrics={"inference_calls":3,"inference_attempts":4,
        "inference_failures":1,"http_requests":4,"model_calls":4}, last_trace={})
    policy = GameScalingCPUAdapter(client=client, explorer=SimpleNamespace(), lifecycle=SimpleNamespace())
    policy._sync_client_metrics()
    assert policy.metrics["inference_calls"] == 3
    assert policy.metrics["gamescaling_inference_failures"] == 1
    assert policy.metrics["model_calls"] == 4


def test_gamescaling_request_trace_records_only_pairs_in_actual_request(monkeypatch):
    import io
    from PIL import Image
    from types import SimpleNamespace
    import agents.gamescaling as module
    from agents.gamescaling import GameScalingProposalClient
    buffer = io.BytesIO()
    Image.new("RGB", (8, 8), "black").save(buffer, format="JPEG")
    class Response:
        def raise_for_status(self): pass
        def json(self):
            return {"choices":[{"message":{"content":"<think></think>"},
                "finish_reason":"stop"}]}
    class Session:
        def post(self, *_args, **_kwargs): return Response()
    monkeypatch.setattr(module, "_image_url", lambda _image: "image-url")
    client = GameScalingProposalClient(history_len=1)
    client.session = Session()
    observation = SimpleNamespace(image_bytes=buffer.getvalue(), observation_id="o4", t=1,
        execution_history=({"observation_index":1,"image_bytes":buffer.getvalue(),
            "executed_action":"A"}, {"observation_index":2,"image_bytes":buffer.getvalue(),
            "executed_action":"B"}, {"observation_index":3,"image_bytes":buffer.getvalue(),
            "executed_action":"C","confirmed":False}))
    client._infer(observation)
    assert client.last_trace["gamescaling_history_observation_indices"] == [2]
