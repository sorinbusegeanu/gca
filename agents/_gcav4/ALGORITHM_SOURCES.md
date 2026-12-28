# Algorithm references

GCA V4 independently implements the following algorithmic ideas. No source code
was copied from these projects.

- **Spatial cost maps:** VoxPoser `PathPlanner.optimize()` at commit
  [`e3a4c9e`](https://github.com/huangwl18/VoxPoser/blob/e3a4c9e57b6ecb45f91e19c80510091c8cbbce/src/planners.py).
  VoxPoser is MIT licensed; see its [license](https://github.com/huangwl18/VoxPoser/blob/e3a4c9e57b6ecb45f91e19c80510091c8cbbce/LICENSE).
- **Action-conditioned trajectory learning and scoring:** Nav2 DWB trajectory
  generation and core scoring at commit
  [`b000867`](https://github.com/ros-navigation/navigation2/tree/b0008676498551f7c02bc8c195349b437e5a0323/nav2_dwb_controller).
  Nav2 files may have package-specific licenses; its root [license notice](https://github.com/ros-navigation/navigation2/blob/b0008676498551f7c02bc8c195349b437e5a0323/LICENSE)
  directs users to each package's `package.xml`. The referenced DWB package is
  BSD-3-Clause for the referenced `dwb_plugins` and `dwb_core` packages, as recorded in their `package.xml` files.
- **Outcome-linked memory:** RoboMemory action outcome and semantic/episodic
  memory patterns at commit
  [`3aa4a16`](https://github.com/SP4595/RoboMemory-Code/tree/3aa4a167e0d16bb7c365eb5f1c4d0e2a639f8958).
  RoboMemory is Apache-2.0 licensed; see its [license](https://github.com/SP4595/RoboMemory-Code/blob/3aa4a167e0d16bb7c365eb5f1c4d0e2a639f8958/LICENSE).
- **Declarative behavioural composition:** Nav2 `PipelineSequence` and
  `RecoveryNode` at the same Nav2 commit, and the
  [Code as Policies](https://github.com/google-research/google-research/tree/b58316bfe718ba898b4a6f332624186b17140061/code_as_policies)
  geometric/compositional concepts.
- **Visual candidate annotation and semantic grounding:** MOKA's
  `moka/vision/segmentation.py::get_scene_object_bboxes` and
  `moka/planners/visual_prompt_utils.py::annotate_candidate_keypoints` /
  `annotate_visual_prompts`, as used by
  `moka/planners/visual_prompt_planner.py::get_segmentation_and_keypoints` and
  `sample_subtask`. See the [MOKA repository](https://github.com/moka-manipulation/moka),
  [segmentation source](https://github.com/moka-manipulation/moka/blob/main/moka/vision/segmentation.py),
  and [visual prompt utilities](https://github.com/moka-manipulation/moka/blob/main/moka/planners/visual_prompt_utils.py).
  MOKA is MIT licensed; its LICENSE credits Copyright 2024 Kuan Fang and Fangchen Liu.
  GCA independently adapts screenshot-scoped candidate marks and semantic grounding;
  no MOKA source code is copied. GroundingDINO and SAM are not added to GCA runtime.

These references inform independent GCA implementations in `behaviour.py`,
`prompt_v8.py`, `strategy.py`, and the existing episode/strategic memory modules.
Their upstream notices remain with their respective source repositories; GCA's
changes contain no copied upstream code requiring embedded source headers.
