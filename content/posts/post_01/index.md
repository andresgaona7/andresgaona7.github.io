---
title: From Point Clouds to Automatic Robot Paths
subtitle: Turning a 3D scan into a surface-following motion program
date: 2026-01-26T19:25:15+08:00
weight: 90
author: Andrés Gaona
featuredImage: post_01/cover-authentic.webp
categories:
  - Robotics
tags:
  - Path planning
  - Point clouds
  - Motion control
facts:
  - label: Role
    value: "Main developer: point-cloud processing, path generation, calibration and robot hand-off"
  - label: Team
    value: "A mentor defined the initial requirements"
  - label: Duration
    value: "About three to four months"
  - label: Stack
    value: "Python, PCL, Intel RealSense, PyQt5, V-REP, C#, MCCL"
  - label: Status
    value: "Prototype tested on a physical robot"
  - label: Key result
    value: "Robot paths generated from 3D scans for weld inspection and spray painting"
  - label: Code
    value: point-cloud-path-planner on GitHub
    url: https://github.com/andresgaona7/point-cloud-path-planner
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

This prototype turns a 3D scan into a path for a 6-DoF industrial robot. I built it during my first three to four months on the project to support two surface-following tasks: camera-based weld inspection and spray painting.

<!--more-->

## The problem in plain language

Inspection and painting over a curved part can require hundreds of closely spaced robot positions. Teaching every position with a handheld controller is slow, and a change in the part can mean teaching the path again.

This prototype takes a different approach: **scan the surface, calculate the path, check it in simulation, and send it to the robot**.

## What is a point cloud?

A RealSense depth camera does not see a solid 3D model. It returns thousands of measured points. Together, those points form a *point cloud*: a rough digital copy of the visible surface.

![A reconstructed point cloud containing objects with different sizes and surface shapes](post_01/pointcloud-reconstruction.webp "A depth-camera recording reconstructed as a 3D point cloud. The gaps and rough edges show the real sensor data rather than an ideal CAD model.")

Before planning can start, the software removes points outside the selected depth range and applies voxel downsampling to reduce the data to a manageable density. These controls matter because real scans contain noise, missing areas, and background surfaces.

## How the system works

![Six-stage architecture from RealSense capture through calibrated robot execution](post_01/pipeline-portrait.svg "The project architecture: capture, prepare, plan, calibrate, transfer, and execute.")

The central idea is a **slicer algorithm**. Imagine moving a flat sheet through the scanned object. Where that sheet intersects the surface, the algorithm estimates the boundary and selects a row of points. Repeating the operation produces the parallel passes needed for a surface task.

### The main technical challenge

The difficult part was not simply displaying the point cloud. It was deciding which measured points belonged to a usable trajectory and which points came from another surface, a gap, or background noise. The path also had to remain ordered so that what looked correct on the screen would translate into sensible robot motion.

The preserved implementation handles this as a sequence: isolate a narrow band around the slicing plane, estimate its surface boundary, project the candidates onto the working plane, trace the connected boundary points, and discard candidates that fall outside the trajectory. Every second pass is reversed so the robot can continue in a back-and-forth pattern instead of returning to the same side after each row.

In brief: **select the band → keep its connected boundary → sample the path → reverse every second pass**.

[See the slicer on GitHub](https://github.com/andresgaona7/point-cloud-path-planner). It is a clean, dependency-free reimplementation of the prototype's path-planning core, with a synthetic point cloud and tests, and without camera drivers, organization-specific configuration, networking, or robot-control commands.

The operator can adjust:

- the part of the scan that should be used;
- the distance between neighboring passes;
- the direction of the slicing plane; and
- the point density used to describe the path.

PCL estimates surface normals so the camera or spray tool can remain oriented toward the part. Consecutive rows are stored in alternating directions—left to right, then right to left—to avoid unnecessary travel back to the start of each pass.

I calibrated the camera using a checkerboard, then transformed the selected points from the camera coordinate frame into the robot-base frame. Each result becomes a target pose: a position plus the direction in which the tool should face. The perception application sends these poses over TCP/IP to a C# motion-control application, which issues position commands through MCCL.

![A generated path shown as green points over the measured white surface](post_01/generated-path.webp "Green points mark the generated robot path on the measured surface. The same scene also shows the simulator and the path-generation controls.")

## From calculation to robot motion

Simulation in V-REP provides a safety check before moving the physical arm. It makes it possible to inspect the robot posture, path order, and reachable workspace. The demonstration then shows the generated path in the point-cloud viewer, the simulated motion, and the real robot executing the task.

{{< project-video src="post_01/path-execution-clean.mp4" poster="post_01/cover-authentic.webp" caption="A short extract from the project recording, showing the generated points, simulated motion, and physical robot side by side." >}}

## Two tested applications

### Camera-guided weld inspection

The robot moved a camera along a path generated over welded areas. The system positioned the camera; a human operator reviewed the imagery for the actual inspection. It did **not** perform automatic defect detection.

### Spray painting

The robot followed generated paths over simple objects with curved bodies. My work controlled the robot path, not spray triggering or paint-flow regulation. Complex shapes were outside the scope of this early prototype.

## What the prototype demonstrated

- **Paths generated from measured geometry.** The planner worked from RealSense depth data rather than a manually prepared CAD path.
- **Control over coverage.** Depth range, point-cloud density, pass spacing, and slicing direction could be adjusted for the task.
- **A complete test loop.** The workflow connected perception, path generation, calibration, frame transformation, TCP/IP communication, simulation, MCCL motion control, and physical execution.
- **Two physical demonstrations.** Both camera-guided weld inspection and spray-painting paths were tested on the robot.

![Path samples produced with different coverage areas and slicing directions](post_01/img3.webp "Examples of how the selected area and slicing direction change the generated path.")

### Observed processing time

In one recorded run, the path-generation dialog is visible at approximately 00:54.5 and the generated path appears at approximately 00:56.0—about **1.5 seconds** for that object and parameter set. This is an observation from the project recording, not a formal benchmark. Other objects could take a few seconds depending on their complexity, point density, pass spacing, and the selected parameters.

Camera capture ran at the rate supported by the RealSense SDK. Because this was an early prototype, we did not formally measure teaching-time reduction, coverage accuracy, or tracking error.

## How I built the system

I developed the pipeline in stages, starting with camera acquisition and ending with an ordered path the robot could follow. The saved prototypes capture most of my work on **3D perception and path generation**, including the operator interface and the slicer algorithm.

**RealSense capture → point-cloud preparation → surface slicing → path preview → path export**

**Capture and preparation.** I used the RealSense SDK to acquire aligned depth and color images. OpenCV displayed the camera feed, while NumPy and PCL converted the measurements into a point cloud and removed data outside the selected working range.

**Path generation.** The slicer was built around PCL operations exposed through `pclpy`. It estimated surface normals and boundaries, projected candidate points onto the working planes, and arranged the result into continuous back-and-forth passes.

**Operator control.** I built a PyQt5 interface so the user could connect the camera, select the working area, change the depth limits and point density, choose a slicing direction, and preview the result before saving it.

**Robot handoff.** The application exported the ordered points and normals together with `LIN`, `ARC`, and tool on/off commands. I checked the generated motion in V-REP, then sent the target poses over TCP/IP to a separate C# application that commanded the robot through MCCL.

Alongside the main prototype, I also used smaller C++ experiments to test RealSense capture and direct PCL integration. The saved source is strongest on the perception and slicer side, which is why the public code focuses on the path-generation algorithm.

## My contribution

I was the main developer and ran the experiments. I owned the point-cloud processing, slicer and path-generation algorithms, checkerboard calibration, camera-to-robot frame transformation, TCP/IP data transfer, user interface, MCCL configuration, and implementation of the robot position commands.

A mentor defined the initial algorithm requirements and taught me how to use the MCCL library; most of the physical hardware was already installed. Integrating the MCCL control board was my introduction to hard real-time motion systems and to the boundary between perception software and deterministic machine control.

## Why it matters

The useful result is not only a path on a screen. It is a repeatable way to move from real, imperfect depth data to verified robot motion. The project also connected several disciplines—3D perception, calibration, geometry, networking, simulation, and hard real-time control—inside one working prototype.
