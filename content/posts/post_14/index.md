---
title: Steering a Six-Legged Platform to Simulate Drone Motion
subtitle: The control application and live control for an in-house Stewart platform
date: 2026-12-14T13:00:00+08:00
weight: 77
author: Andrés Gaona
featuredImage: post_14/cover-authentic.webp
categories:
  - Motion control
  - Robotics control
tags:
  - Stewart platform
  - Parallel robots
  - EtherCAT
  - C#
  - Joystick control
  - Motion control
facts:
  - label: Role
    value: "Built the operator control application, preset motions and live control"
  - label: Team
    value: "Colleagues built the platform and its real-time kinematics"
  - label: Duration
    value: "About three months"
  - label: Stack
    value: "C#, WPF, EtherCAT motion controller"
  - label: Status
    value: "In-house test platform"
  - label: Key result
    value: "Preset vibration motions and live keyboard control of a six-legged platform"
  - label: Code
    value: stewart-platform-control on GitHub
    url: https://github.com/andresgaona7/stewart-platform-control
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

Our team built a Stewart platform, a six-legged parallel robot, as a motion simulator for drones. It could tilt, shake, and shift a drone or its payload the way flight would, so they could be tested on the ground. I built the control application that an operator uses to run the platform, with preset motions and live keyboard control, plus a joystick prototype. Colleagues built the platform and its real-time kinematics.

<!--more-->

## The problem in plain language

A drone in the air never sits still. It rolls, pitches, and vibrates constantly, and everything it carries has to cope with that motion. Testing that in flight is slow and risky. It is far easier to reproduce the motion on the ground, on a platform that moves the same way, while engineers watch.

A Stewart platform can do that. The hard part is control. An operator thinks "tilt forward five degrees", but the machine only understands six separate leg positions. The control application has to bridge that gap safely, and make the platform easy to drive.

## What is a Stewart platform?

Picture a tabletop held up by six telescopic legs, each with a motor that makes it longer or shorter. Change one leg and the table tips. Change all six in just the right way and the table can move up, down, and sideways, and tilt in any direction, all at once. That gives six independent motions: three for position and three for tilt (roll, pitch, and yaw).

The catch is that no leg works alone. To tilt the top plate even slightly, all six legs have to change length together, by different amounts. The calculation that turns a desired plate position into six leg lengths is called inverse kinematics.

## How the system works

![Control workflow from operator input to target pose, inverse kinematics, six-actuator motion over EtherCAT, and feedback](post_14/hexapod-control-portrait.svg "The operator works in terms of position and tilt. The application turns that into a target pose, the real-time library turns the pose into six leg lengths, and the readings return to the screen. The labels show which steps were mine and which came from the team.")

The platform ran on the company's EtherCAT motion controller. Its real-time library already handled the inverse kinematics and the coordinated motion of all six actuators. My application sat on top of it. It decided what the platform should do, sent target poses to the library, and showed the operator what was happening.

### The main technical challenge

The challenge on my side was turning human input into smooth, safe motion of a machine with six coupled legs.

Live commands from a keyboard or joystick arrive as a stream of small, uneven steps. Sent straight to the platform as poses, they would make it jerk, or push it toward a pose the legs can't reach. In the joystick prototype I mapped each axis to a limited range of motion, for example a few degrees of tilt and a small height change. In the application I sent the moves as blended motion, so each new command flowed into the previous one instead of stopping and starting. The application also watched for inverse-kinematics and controller errors, so a pose the platform couldn't reach was reported instead of attempted.

## What the operator could do

- **Set up and connect:** connect to the controller, switch the six servos on and off, reset errors, and define the platform's home position.
- **Move to a pose:** type a target position and tilt, and let the platform move there.
- **Run preset motions:** roll vibration, pitch vibration, and combined roll and pitch, to reproduce typical drone movement.
- **Drive it live:** steer the platform directly from the keyboard, moving it or tilting it with a key held down.
- **Watch and stop:** see the six joint positions and the platform pose in real time, and abort any motion immediately.

{{< project-video src="post_14/hexapod-motion.mp4" poster="post_14/video-poster.webp" caption="The Stewart platform moving through tilting motions, with a spirit level on top to make the tilt easy to see. The EtherCAT controller and the emergency stop are on the right." >}}

This was a test platform, not a commercial simulator. We did not formally measure how closely its motion matched recorded drone flight, or characterize its accuracy and bandwidth.

## How I built it

I worked on the project for about three months.

**Control application in C#.** I wrote the operator application in C# with WPF. It connected to the EtherCAT motion controller through its library, and called the platform's kinematics functions to check and move to target poses.

**Preset motions.** The roll, pitch, and combined vibration patterns run on a separate motion thread, with blending turned on, so the platform keeps moving smoothly while the interface stays responsive.

**Keyboard and joystick control.** I added keyboard control to the main application. I also built a separate joystick prototype that read each axis and mapped it to a limited range of motion, as a step toward controlling the platform with a joystick.

## My contribution

My part was the software an operator uses: the control application, the preset motions, the position readout and error handling, the keyboard control, and the joystick prototype. Colleagues designed and built the platform itself, and wrote the inverse kinematics and coordinated motion in the real-time library that my application relied on.

## Why it matters

A drone motion simulator is only useful if engineers can make it do what they want, quickly and safely. My work turned a capable machine into one an operator could actually drive, with ready-made motions for testing and live control for exploring. It also gave me hands-on experience with parallel robots. I learned how a small, simple-looking command fans out into six coordinated motions, and why limits and smooth blending matter as much as the kinematics.
