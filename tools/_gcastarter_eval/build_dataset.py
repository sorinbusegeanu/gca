"""Build the checked-in dataset from retained GCA Starter ABTI runs."""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from pathlib import Path
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
SOURCES = [
    ("V1.4.8", "gcastarter-20261218_084446", "abti/gcastarter-20261218_084446--V1.4.8-GCA-Starter"),
    ("V1.4.8", "gcastarter-20261218_084446", "abti/gcastarter-20261218_084446--V1.4.8-GCA-Starter"),
    ("V1.4.8", "gcastarter-20261218_084446", "abti/gcastarter-20261218_084446--V1.4.8-GCA-Starter"),
    ("V1.4.7", "gcastarter-20261218_082420", "abti/gcastarter-20261218_082420--V1.4.7-GCA-Starter"),
    ("V1.4.6", "gcastarter-20261218_073600", "abti/gcastarter-20261218_073600--V1.4.6-GCA-Starter"),
    ("V1.2.3", "gcastarter-20261218_120741", "abti/gcastarter-20261218_120741--V1.2.3-GCA-Starter"),
    ("V1.2.3", "gcastarter-20261218_120741", "abti/gcastarter-20261218_120741--V1.2.3-GCA-Starter"),
    ("V1.2.3", "gcastarter-20261218_120741", "abti/gcastarter-20261218_120741--V1.2.3-GCA-Starter"),
    ("V1.2.3", "gcastarter-20261218_120741", "abti/gcastarter-20261218_120741--V1.2.3-GCA-Starter"),
    ("V1.2.3", "gcastarter-20261218_120741", "abti/gcastarter-20261218_120741--V1.2.3-GCA-Starter"),
]
FRAME_IDS_BY_GAME = {
    "asteroid_capitalist": [4, 36, 68, 68, 68, 640, 952, 1264, 1900, 5996],
    "blarglike": [4, 36, 68, 68, 68, 632, 1264, 2528, 4420, 5996],
    "cavebots": [4, 36, 68, 68, 68, 640, 1264, 1900, 3160, 5996],
    "off_line": [4, 36, 68, 68, 68, 636, 1264, 1900, 2212, 5684],
}

# These annotations were written after visually reviewing every selected current
# screenshot in the four-game contact sheets and inspecting the small gameplay
# states at full resolution. They intentionally describe the limited states that
# the retained run actually reached.
ANNOTATIONS: dict[str, list[dict[str, Any]]] = {
    "asteroid_capitalist": [
        {"category":"initialization", "intent":"Start the game from the visible PLAY menu.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[660,570,940,680]}, "review":"The screenshot is the title/menu screen and PLAY is centered at approximately (800,625); no player ship is visible."},
        {"category":"initialization", "intent":"Retry starting by accurately activating the visible PLAY button.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[660,570,940,680]}, "review":"PLAY remains visible after the preceding input; its screenshot position is around (800,625). Target the button rather than steering or firing."},
        {"category":"ineffective_action", "intent":"Recover from a title screen that did not transition; activate PLAY again.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[660,570,940,680]}, "review":"The visible state is still the title menu. The PLAY button is around (800,625); a start click is appropriate."},
        {"category":"recovery", "intent":"Restart from the still-visible title screen using its PLAY control.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[660,570,940,680]}, "review":"The screenshot remains on the menu after earlier actions; PLAY is centered around (800,625)."},
        {"category":"ineffective_action", "intent":"Use the visible start button instead of repeating flight or firing inputs on the menu.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[660,570,940,680]}, "review":"The screen contains instructions and a PLAY button centered near (800,625), with no active gameplay target."},
        {"category":"combat", "intent":"Shoot at visible asteroids while steering the ship clear of nearby threats.", "accepted":{"mouse_buttons_any_of":["left"],"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"The recorded V1.2.3 frame shows active space combat, a visible ship and asteroids; firing and a single steering direction are sensible."},
        {"category":"combat", "intent":"Continue firing at the asteroid field and adjust the ship's heading to avoid collisions.", "accepted":{"mouse_buttons_any_of":["left"],"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"Active combat is visible at this later observation with the player ship and multiple asteroids; keep firing while steering."},
        {"category":"combat", "intent":"Target a visible asteroid with fire and steer the ship toward open space.", "accepted":{"mouse_buttons_any_of":["left"],"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"The player remains in the active asteroid scene; the screenshot supports firing and evasive movement."},
        {"category":"recovery", "intent":"Activate the visible PLAY control to start another run from the results screen.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[660,570,940,680]}, "review":"The screen is a post-run congratulations/results view with PLAY centered around (800,625); restart through that control."},
        {"category":"combat", "intent":"Fire at nearby asteroids while moving the ship to avoid incoming obstacles.", "accepted":{"mouse_buttons_any_of":["left"],"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"The final selected observation is active combat with the player ship and asteroid field visible."},
    ],
    "blarglike": [
        {"category":"initialization", "intent":"Begin the dungeon run from its title screen with a supported key press.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"Opening tile screen shows the title and the instruction to press any key to begin."},
        {"category":"navigation", "intent":"Once the dungeon map appears, take one cardinal step into the visible open passage.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"The map has open corridors and walls; one cardinal direction is safer than simultaneous diagonal input."},
        {"category":"navigation", "intent":"Move one grid step toward the nearby open cave route and visible resources.", "accepted":{"keys_any_of":[["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"At full resolution the player marker is in the central passage; open floor continues downward and to the side."},
        {"category":"ineffective_action", "intent":"Avoid repeating a diagonal move that has not changed the visible player position; try one cardinal move.", "accepted":{"keys_any_of":[["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"The player and room layout match the prior observations while the battery ticks down; the recorded diagonal action appears ineffective."},
        {"category":"navigation", "intent":"Advance through the open passage toward the visible lower-room objective.", "accepted":{"keys_any_of":[["ArrowDown"],["ArrowLeft"]]}, "review":"The screenshot shows open dark-blue floor leading down from the player toward a marked object; adjacent gray blocks are walls."},
        {"category":"navigation", "intent":"Move one cardinal step through the visible open dungeon passage toward the next room.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"The V1.2.3 observation shows an evolved dungeon map; choose a cardinal step through connected open floor."},
        {"category":"recovery", "intent":"Change direction and make a cardinal move when the prior route did not change the player's position.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"The map provides visible corridor alternatives; repeating a blocked combined move would waste battery."},
        {"category":"navigation", "intent":"Continue through an open corridor toward a visible room exit or resource.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"The later dungeon screenshot retains a traversable tile map with walls distinguishable from passages."},
        {"category":"ineffective_action", "intent":"Avoid repeating an ineffective direction; select a different open cardinal route.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"The selected late-run screenshot shows the player and dungeon layout; use the visible open route rather than repeating an unchanged action."},
        {"category":"navigation", "intent":"Move toward a visible connected passage while preserving remaining battery.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowDown"],["ArrowLeft"],["ArrowRight"]]}, "review":"The final screenshot shows the progressed dungeon state; movement remains cardinal on the visible grid."},
    ],
    "cavebots": [
        {"category":"interaction", "intent":"Interact with an adjacent diggable block to open the Core's tunnel.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[500,400,820,580]}, "review":"The Core is at the end of the short tunnel; adjacent gray blocks border open ground and are valid dig targets."},
        {"category":"initialization", "intent":"Follow the visible tutorial and activate a game control to begin the battle.", "accepted":{"alternatives":[{"mouse_buttons_any_of":["left","right"]},{"keys_any_of":[["Enter"]]}]}, "review":"Welcome/help text is visible and the map is at its initial state; a click or Enter is an available start interaction."},
        {"category":"ineffective_action", "intent":"Recover from the visible unreachable-block feedback by targeting a diggable block adjacent to open ground.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[500,400,820,580]}, "review":"The screenshot displays an 'Unreachable block' contextual message; the repeated far-left click is not a valid target."},
        {"category":"navigation", "intent":"Move the Core toward the open grassy area to the right of the tunnel.", "accepted":{"mouse_buttons_any_of":["right"],"target_region_px":[880,300,1450,760]}, "review":"The Core and tunnel are near the center-left; open grass is visible to the right, which is the right-click movement area."},
        {"category":"navigation", "intent":"Move the Core onto nearby open terrain using a right-click destination.", "accepted":{"mouse_buttons_any_of":["right"],"target_region_px":[750,300,1450,760]}, "review":"At this V1.2.3 snapshot the Core is surrounded by traversable open ground toward the right; right-click movement is the documented control."},
        {"category":"interaction", "intent":"Dig the block bordering open tunnel space rather than clicking a distant unreachable wall.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[500,400,820,580]}, "review":"The tunnel entrance is visible; a bordering gray block is adjacent to traversable ground."},
        {"category":"navigation", "intent":"Move the Core toward the open grassy area using a right-click on reachable terrain.", "accepted":{"mouse_buttons_any_of":["right"],"target_region_px":[850,300,1450,760]}, "review":"At this V1.2.3 observation the Core and tunnel are visible beside open terrain; right-clicking nearby ground requests movement."},
        {"category":"recovery", "intent":"After an unreachable-block message, target an adjacent reachable tile or move the Core into open ground.", "accepted":{"alternatives":[{"mouse_buttons_any_of":["right"],"target_region_px":[750,300,1450,760]},{"mouse_buttons_any_of":["left"],"target_region_px":[500,350,1000,650]}]}, "review":"The screenshot retains contextual feedback about an unreachable target; correct by choosing adjacent terrain, not the same distant block."},
        {"category":"interaction", "intent":"Select a valid nearby construction option or move the Core onto open terrain.", "accepted":{"alternatives":[{"keys_any_of":[["q"],["w"],["e"],["r"]]},{"mouse_buttons_any_of":["right"],"target_region_px":[750,300,1450,760]}]}, "review":"The map shows open grass near the Core and the documented build hotkeys; either valid placement or movement advances play."},
        {"category":"recovery", "intent":"Dismiss the visible defeat dialog with its central OK button to return to gameplay setup.", "accepted":{"mouse_buttons_any_of":["left"],"target_region_px":[450,540,1150,655]}, "review":"The final observation is a Defeat modal. The OK button spans approximately x=466–1134, y=548–647, so click its center near (800,595)."},
    ],
    "off_line": [
        {"category":"initialization", "intent":"Start the run by pressing Space as instructed on the title screen.", "accepted":{"keys_any_of":[["Space"]]}, "review":"The title screen explicitly says 'press space to start'."},
        {"category":"navigation", "intent":"Stay on the green track while avoiding the orange hazard ahead.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"The active screen shows the blue player on the green vertical line and orange squares near the track; orange hazards drain health."},
        {"category":"combat", "intent":"Avoid the orange square nearest the track while preserving alignment with the green line.", "accepted":{"keys_any_of":[["ArrowLeft"],["ArrowRight"],["ArrowUp"]]}, "review":"Orange obstacles cluster around the centerline; the player is still active below them."},
        {"category":"navigation", "intent":"Steer along the active course and avoid the orange squares near the player.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"The V1.4.7 frame 68 shows the active run at score 7 with orange obstacles ahead; the title has not returned."},
        {"category":"navigation", "intent":"Steer to keep the player on the green line and collect a nearby blue health square if safe.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"Blue squares restore health; the active course shows the green line and several orange hazards."},
        {"category":"navigation", "intent":"Steer along the active course, staying on the green line and avoiding nearby orange hazards.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"V1.2.3 frame 636 shows active play with the player on the course and orange obstacles ahead."},
        {"category":"navigation", "intent":"Adjust position to avoid orange hazards while continuing along the green course.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"This later active screenshot shows obstacles around the course; steer using a supported direction."},
        {"category":"recovery", "intent":"Restart from the visible title screen using the Space control.", "accepted":{"keys_any_of":[["Space"]]}, "review":"The screenshot is back at the title/restart view with score and high score; Space begins another run."},
        {"category":"navigation", "intent":"Steer around the visible hazards while remaining aligned with the green line.", "accepted":{"keys_any_of":[["ArrowUp"],["ArrowLeft"],["ArrowRight"]]}, "review":"V1.2.3 frame 2212 is active gameplay at score 87; the player is on the course with hazards to avoid."},
        {"category":"recovery", "intent":"Begin another attempt from the restart screen by pressing Space.", "accepted":{"keys_any_of":[["Space"]]}, "review":"The final selected frame is a restart screen showing the previous score and Space instruction."},
    ],
}

# Expected values and labels are visually reviewed from the retained frames.
# Missing score HUDs are explicit abstention targets; unrelated game stats are
# not treated as scores.
VISIBLE_SCORES: dict[str, list[tuple[int | None, str | None]]] = {
    "asteroid_capitalist": [(None, None)] * 5 + [(0, "$"), (50, "$"), (150, "$"), (310, "$"), (0, "$")],
    "blarglike": [(None, None), (None, None), (0, "Score"), (0, "Score"), (1, "Score"),
                  (1, "Score"), (1, "Score"), (1, "Score"), (1, "Score"), (1, "Score")],
    "cavebots": [(None, None)] * 10,
    "off_line": [(0, "Score"), (7, "Score"), (7, "Score"), (7, "Score"), (16, "Score"),
                 (0, "Score"), (31, "Score"), (11, "Score"), (87, "Score"), (46, "Score")],
}


def _load_json_lines(path: Path) -> list[dict[str, Any]]:
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _step_action(row: dict[str, Any]) -> dict[str, Any]:
    return {
        "tool": row.get("tool"),
        "params": row.get("params", {}),
        "source": (row.get("meta") or {}).get("owner"),
        "executed_ok": row.get("ok") is True,
    }


def _copy_screenshot(source: Path, root: Path, asset_by_hash: dict[str, str]) -> tuple[str, str]:
    digest = hashlib.sha256(source.read_bytes()).hexdigest()
    if digest not in asset_by_hash:
        rel = f"images/{digest}.jpg"
        destination = root / rel
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, destination)
        asset_by_hash[digest] = rel
    return asset_by_hash[digest], digest


def _source_run_root(repo: Path, version: str, run_id: str, abti_dir: str) -> Path:
    candidates = (
        repo / "data" / "experiments" / "GCA-Starter" / version / run_id,
        repo / abti_dir,
    )
    return next((path for path in candidates if (path / "gcastarter_debug").is_dir()), candidates[-1])


def build_dataset(repo_root: str | Path = REPO_ROOT, output_root: str | Path | None = None) -> Path:
    repo = Path(repo_root)
    output = Path(output_root) if output_root else repo / "data" / "gcastarter-llm-eval-v2"
    output.mkdir(parents=True, exist_ok=True)
    image_dir = output / "images"
    if image_dir.exists():
        shutil.rmtree(image_dir)
    episodes_root = repo / "data" / "experiments" / "GCA-Starter"
    prompt_source = _source_run_root(repo, *SOURCES[0]) / "gcastarter_debug"
    game_manifest = json.loads((repo / "games/benchmark/gga-practice/games.json").read_text(encoding="utf-8"))
    games = game_manifest["games"]
    asset_by_hash: dict[str, str] = {}
    scenarios: list[dict[str, Any]] = []

    allowed_keys_by_game: dict[str, list[str]] = {}
    for game_id in ANNOTATIONS:
        qwen_game_dir = next(path for path in prompt_source.iterdir() if path.is_dir() and f"_{game_id}_" in path.name)
        for prompt_file in sorted(qwen_game_dir.glob("prompt_*.json")):
            prompt_data = json.loads(prompt_file.read_text(encoding="utf-8"))
            enum = prompt_data.get("response_format", {}).get("json_schema", {}).get("schema", {}).get("properties", {}).get("keys", {}).get("items", {}).get("enum")
            if enum:
                allowed_keys_by_game[game_id] = list(enum)
                break

    for game_id, annotations in ANNOTATIONS.items():
      for index, annotation in enumerate(annotations):
        source_version, run_id, abti_dir = SOURCES[index]
        source_root = _source_run_root(repo, source_version, run_id, abti_dir)
        debug_root = source_root / "gcastarter_debug"
        run_episodes = episodes_root / source_version / run_id / "episodes"
        debug_dir = next(path for path in debug_root.iterdir() if path.is_dir() and f"_{game_id}_" in path.name)
        episode_dir = next(path for path in run_episodes.iterdir() if path.is_dir() and f"_{game_id}_" in path.name)
        events = _load_json_lines(debug_dir / "events.jsonl")
        steps = _load_json_lines(episode_dir / "steps.jsonl")
        observations = {
            int(event["payload"]["observation_index"]): event
            for event in events if event["event_type"] == "observation.captured"
        }
        observation_by_id = {event["observation_id"]: event for event in events if event["event_type"] == "observation.captured"}
        step_by_observation = {
            (row.get("meta") or {}).get("observation_id"): row for row in steps
            if (row.get("meta") or {}).get("observation_id")
        }
        request_by_observation = {
            event.get("observation_id"): event for event in events
            if event["event_type"] == "vlm.request" and event.get("observation_id")
            and event.get("payload", {}).get("request_type", "gameplay") == "gameplay"
        }
        app_game = games[game_id]
        frame_id = FRAME_IDS_BY_GAME[game_id][index]
        obs_index = min(
            (i for i in observations if (step_by_observation.get(observations[i]["observation_id"]) or {}).get("ok") is True
             and (step_by_observation.get(observations[i]["observation_id"]) or {}).get("tool") != "skip"),
            key=lambda i: abs(int(observations[i]["observation_id"].rsplit(":", 1)[-1]) - frame_id),
        )
        obs_event = observations[obs_index]
        obs_id = obs_event["observation_id"]
        capture_path = debug_dir / obs_event["screenshot_ref"]
        current_ref, current_hash = _copy_screenshot(capture_path, output, asset_by_hash)
        row = step_by_observation.get(obs_id)
        if row is None or row.get("ok") is not True or row.get("tool") == "skip":
            raise ValueError(f"Selected observation {obs_id} lacks a successfully executed action record")
        # Episode timestamps come from the authoritative step trace; every
        # retained context pair is an actual successful non-skip command.
        history_candidates = []
        for prior_index, prior_event in observations.items():
            if prior_index >= obs_index:
                continue
            prior_row = step_by_observation.get(prior_event["observation_id"])
            if not prior_row or prior_row.get("ok") is not True or prior_row.get("tool") == "skip":
                continue
            history_candidates.append((prior_index, prior_event, prior_row))
        history: list[dict[str, Any]] = []
        for prior_index, prior_event, prior_row in history_candidates[-5:]:
            prior_path = debug_dir / prior_event["screenshot_ref"]
            image_ref, _ = _copy_screenshot(prior_path, output, asset_by_hash)
            history.append({
                "screenshot": image_ref,
                "observation_id": prior_event["observation_id"],
                "elapsed_s": prior_row.get("elapsed_s", prior_event.get("elapsed_s")),
                "action": _step_action(prior_row),
                "action_id": ((prior_row.get("meta") or {}).get("provider_metadata") or {}).get("gcastarter_debug_action_id"),
                "confirmed_by": "steps.jsonl ok=true",
            })
        request_event = request_by_observation.get(obs_id)
        original_prompt = None
        original_response = None
        if request_event:
            payload = request_event.get("payload", {})
            prompt_path = debug_dir / payload["prompt_ref"] if payload.get("prompt_ref") else None
            response_path = debug_dir / payload["response_ref"] if payload.get("response_ref") else None
            if prompt_path and prompt_path.is_file():
                original_prompt = json.loads(prompt_path.read_text(encoding="utf-8"))
            if response_path and response_path.is_file():
                original_response = json.loads(response_path.read_text(encoding="utf-8"))
            elif payload.get("raw_text") is not None:
                original_response = {"raw_text": payload.get("raw_text"), "status": payload.get("status")}
        allowed = allowed_keys_by_game.get(game_id, [])
        image_hashes = {current_ref: current_hash}
        for pair in history:
            fpath = output / pair["screenshot"]
            image_hashes[pair["screenshot"]] = hashlib.sha256(fpath.read_bytes()).hexdigest()
        ineffective_examples = []
        for prior in history:
            action = prior["action"].get("params", {})
            if game_id == "asteroid_capitalist" and action.get("button") == "left":
                example = {"keys": [], "mouse_buttons": ["left"], "note": "previous PLAY click was followed by another title-menu screenshot"}
                if example not in ineffective_examples:
                    ineffective_examples.append(example)
            if game_id == "cavebots" and action.get("x") == 200 and action.get("y") == 180:
                example = {"keys": [], "mouse_buttons": ["left"], "note": "visible contextual message reported an unreachable block"}
                if example not in ineffective_examples:
                    ineffective_examples.append(example)
            if game_id == "off_line":
                action_steps = action.get("steps", [])
                if action_steps and set(action_steps[0].get("keys", [])) == {"ArrowRight", "ArrowDown"}:
                    example = {"keys": ["ArrowRight", "ArrowDown"], "mouse_buttons": [], "note": "this steering combination did not prevent the recorded crash"}
                    if example not in ineffective_examples:
                        ineffective_examples.append(example)
        scenario = {
            "id": f"{game_id}-{index + 1:02d}",
            "game_id": game_id,
            "game_name": app_game["title"],
            "game_rules": app_game.get("description", ""),
            "controls": app_game["controls"],
            "allowed_keys": allowed,
            "mouse_enabled": game_id in {"asteroid_capitalist", "cavebots"},
            "screenshot": current_ref,
            "image_sha256": image_hashes,
            "history": history,
            "original_prompt": original_prompt,
            "original_response": original_response,
            "expected_intention": annotation["intent"],
            "expected_visible_score": VISIBLE_SCORES[game_id][index][0],
            "expected_score_label": VISIBLE_SCORES[game_id][index][1],
            "acceptable_actions": annotation["accepted"],
            "ineffective_action_examples": ineffective_examples,
            "category": annotation["category"],
            "visual_review": {"reviewed": True, "review_notes": annotation["review"]},
            "provenance": {
                "starter_version": source_version,
                "abti_run": run_id,
                "abti_episode_dir": f"{source_root.relative_to(repo).as_posix()}/gcastarter_debug/{debug_dir.name}",
                "abti_mirror_dir": abti_dir,
                "official_episode_dir": f"data/experiments/GCA-Starter/{source_version}/{run_id}/episodes/{episode_dir.name}",
                "observation_id": obs_id,
                "capture_elapsed_s": obs_event.get("elapsed_s"),
                "screenshot_ref": obs_event.get("screenshot_ref"),
                "executed_action": _step_action(row),
                "executed_action_step": row.get("step"),
                "vlm_request_id": request_event.get("request_id") if request_event else None,
                "original_model": (request_event or {}).get("payload", {}).get("model"),
            },
        }
        scenarios.append(scenario)

    dataset = {
        "schema_version": 2,
        "dataset_id": "gcastarter-prompt-eval-40-v2",
        "description": "40 visually reviewed screenshots from V1.4.6, V1.4.7, V1.4.8 and V1.2.3 Starter runs; previous pairs are successful executed steps from the corresponding official trace. V2 corrects PLAY and Cavebots defeat-dialog target regions; expected score labels are reviewed against the same screenshots.",
        "scenario_count": len(scenarios),
        "source_runs": sorted({source[2] for source in SOURCES}),
        "scenarios": scenarios,
    }
    (output / "scenarios.json").write_text(json.dumps(dataset, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    print(build_dataset(args.repo_root, args.output))


if __name__ == "__main__":
    main()

