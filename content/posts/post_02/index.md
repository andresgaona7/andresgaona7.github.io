---
title: Teaching a Robot Trajectory in Virtual Reality
subtitle: Connecting a Unity digital twin to a physical robot for an intuitive painting demonstration
date: 2026-01-27T14:50:15+08:00
weight: 100
author: Andrés Gaona
featuredImage: post_02/cover-authentic.webp
categories:
  - Human-robot interaction
  - Robotics
tags:
  - Virtual reality
  - Digital twin
  - Robot calibration
facts:
  - label: Role
    value: "Virtual-to-robot communication, coordinate alignment and motion tests"
  - label: Team
    value: "Team prototype; colleagues built the VR interface"
  - label: Duration
    value: "About four months"
  - label: Stack
    value: "Unity, HTC Vive, TCP/IP, MCCL, QR markers"
  - label: Status
    value: "Prototype demonstration"
  - label: Key result
    value: "Average error below 1 mm in the tested setup"
draft: false
---

This four-month team prototype let an operator teach a painting trajectory with an HTC Vive controller, preview it on a Unity digital twin, and reproduce it on a physical robot. I worked on the communication between the virtual and real systems, their coordinate alignment, and the tests used to check the resulting motion.

<!--more-->

## The problem in plain language

Teaching an industrial robot usually means entering positions at the machine with a dedicated controller. The process is precise, but the operator has to think in robot coordinates and build the motion one point at a time.

This project explored a more direct interaction: **move a handheld VR controller along the desired route, record that route in a virtual scene, and let the robot reproduce it**. The goal was to make trajectory teaching easier to understand while keeping the motion accurate enough for a surface task.

## From a hand movement to robot motion

![Five-stage workflow from a Vive controller to physical robot validation](post_02/vr-robot-pipeline-portrait.svg "The project workflow: teach in VR, align the virtual and physical spaces, transfer the trajectory, execute it through MCCL, and measure the result.")

The operator wore an HTC Vive headset and used a tracked controller to trace a motion over a virtual workpiece. The Unity application recorded the trajectory and displayed it beside a model of the robot. The same interface could switch between simulation and real execution, stop the motion, and select the spray color used in the virtual demonstration.

The virtual path then passed to the real-robot controller over TCP/IP. MCCL handled the physical robot control. This separation kept the interactive VR environment on one side and the machine-control layer on the other.

![Operator in a VR headset beside the Unity view of the controller tracing a path over the workpiece](post_02/cover-operator.webp "Teaching in progress: the operator traces the route with a Vive controller while the Unity view shows the path forming over the workpiece. The camera at top left watches the real robot cell.")

## The main challenge: making two coordinate systems agree

A VR controller, a Unity scene, and an industrial robot each describe position from a different origin and orientation. A point that is correct in the headset is not automatically meaningful to the robot. Before transferring a trajectory, the system needed a shared spatial reference.

This alignment was the most difficult part of my work because coordinate calibration was new to me. We combined QR markers with Vive tracking reference points to relate the physical workspace to the virtual scene. A camera script detected QR markers at the corners of the workspace, on the robot, and on the workpiece, then expressed the robot and workpiece positions relative to that frame. I then used that relationship as part of the virtual-to-physical alignment and tested the mapped motion on the robot.

In practical terms, calibration acted like placing the same transparent grid over both worlds. Once their origins, directions, and scale agreed, a recorded VR position could be converted into a target the physical system could execute.

## A painting path with water

The team tested one physical application: a painting-style trajectory. The operator first guided the virtual tool over the workpiece. The system recorded the route, and the physical robot repeated it while spraying water. We used water rather than paint, so the demonstration validated the teaching, transfer, and robot motion without evaluating paint coverage or controlling a production paint process.

{{< project-video src="post_02/vr-painting-demo.mp4" poster="post_02/video-poster.webp" caption="The operator teaches a route with a Vive controller; the Unity robot and physical robot then reproduce the painting motion. The physical test sprayed water, not paint." >}}

The recording also shows menu options associated with other processes, but welding and polishing were not physically tested in this project.

## What we measured

We checked both the executed trajectory and the robot's final position using conventional physical measurements, including laser distance readings and marked distance references. The measured **average error was below 1 mm**.

That result describes the tested setup; it was not a formal benchmark across different robots, workpieces, or operating conditions. We also did not run a controlled comparison of programming time against a teach pendant. The prototype therefore demonstrates accurate transfer and an intuitive teaching workflow, not a quantified productivity improvement.

## What the prototype demonstrated

- **Direct trajectory teaching.** A person could describe a route with a tracked handheld controller instead of entering each position manually.
- **A synchronized digital and physical workflow.** The Unity scene provided a virtual representation while TCP/IP and MCCL connected the taught route to the real robot.
- **Coordinate alignment across systems.** QR markers and Vive references linked the VR workspace to the robot workspace.

## How I contributed

My work focused on the boundary between the virtual demonstration and the physical machine:

- I worked on the TCP/IP communication used to transfer information between the Unity simulation and the real-robot controller.
- I helped integrate the robot-control side through MCCL.
- I calibrated the virtual and physical coordinate frames using QR markers and Vive tracking references.
- I planned and carried out tests of the executed path and final robot position.

My colleagues developed the Unity/VR interface, Vive interaction, trajectory-recording workflow, and the other robot-control logic. I cooperated with them to connect those parts to the physical system and validate the complete loop.

## Why it matters

The project taught me that connecting a digital twin to a machine is largely a problem of trustworthy references. Communication can deliver a target perfectly, but the robot will still move to the wrong place if the two coordinate systems disagree.

Working through that alignment gave me practical experience with calibration, spatial transformations, TCP/IP integration, MCCL-based control, and physical validation. It also showed how a team can divide a robotics system into interactive software, machine control, and testing while still treating the complete motion loop as one engineering problem.
