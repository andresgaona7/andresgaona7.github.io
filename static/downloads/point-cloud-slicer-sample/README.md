# Point-cloud slicer sample

This is a small, sanitized reconstruction of the core path-planning idea used in the project described in the portfolio post *From Point Clouds to Automatic Robot Paths*.

The preserved project sources contained several experimental implementations built around PCL/pclpy. This sample keeps the algorithmic idea while removing hardware access, robot-control code, organization-specific configuration, absolute paths, user-interface code, and archived dependencies.

## What it demonstrates

1. Move a slicing plane through a point cloud at a fixed spacing.
2. Select points inside a narrow band around each plane.
3. Reject disconnected points that are unlikely to belong to the intended trajectory.
4. Reduce the remaining surface points to an ordered pass.
5. Reverse every second pass to form a continuous back-and-forth path.

The original prototype also estimated surface normals and transformed each path point from the camera coordinate frame into the robot coordinate frame. Those integration steps are intentionally outside this standalone example.

## Run

```bash
python3 slicer.py
```

The script uses only the Python standard library. It creates a synthetic curved surface, adds unrelated outlier points, generates the path passes, and reports how many points were retained.

## Important limitation

This is an educational sample reconstructed from the preserved prototypes. It is not the complete production application and should not be used to command a physical robot without collision checking, calibration validation, reachability checks, and task-specific safety controls.
