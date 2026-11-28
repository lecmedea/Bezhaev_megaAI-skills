# Scroll as a deterministic scene timeline

Use one normalized progress value `p` in [0,1] for both camera and workers. Camera transforms, character poses, tools and machine states must be pure functions of this value. Scrolling back must restore the earlier pose; elapsed wall time must not keep an idle worker walking when the visitor stops.

A useful contract is `cameraPose(p)`, `workerPose(workerId,p)` and `applyPose(model,pose)`. Express orbit angle, vertical target and radius separately. Capture representative start, mid and end compositions, not only endpoint transforms.

For workers, use named joints or baked clips. A rigged glTF clip can be sampled by an AnimationMixer with explicit time, or a runtime rig can receive bounded rotations. Keep feet planted during inspection poses; move the root only during a walking phase and align gait phase to traveled distance. A tool should remain parented to the hand that holds it.

Reflection rendering must include the sampled state before the main view renders. Exclude the reflector itself from its reflection pass. Cap render target size and lower its update rate on mobile; this is a visual tradeoff to verify, not a universal budget.

Reduced-motion mode freezes camera and workers in a valid pose, while all section links remain usable. Suspend rendering on hidden documents, resize targets and camera projections together, and provide a poster on WebGL failure. Stop at a resting frame without unnecessary render loops when the scene is unchanged.
