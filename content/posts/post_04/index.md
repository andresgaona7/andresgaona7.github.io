---
title: Teaching a SCARA to Follow What Its Camera Sees
subtitle: Connecting pattern matching, camera calibration, and EtherCAT motion control in one application
date: 2026-01-27T16:49:02+08:00
weight: 70
author: Andrés Gaona
featuredImage: post_04/cover-authentic.webp
categories:
  - Motion control
  - Robotics control
tags:
  - Computer vision
  - Motion control
  - EtherCAT
  - Camera calibration
facts:
  - label: Role
    value: "Camera-to-robot calibration and the robot motion side"
  - label: Team
    value: "Two engineers, work split roughly evenly"
  - label: Duration
    value: "About a year"
  - label: Stack
    value: "C#, EtherCAT, checkerboard calibration, Epson SCARA"
  - label: Status
    value: "Demonstration"
  - label: Key result
    value: "A SCARA that finds a target with its camera and follows it when moved"
draft: false
---

This project connected a camera, vision software, and an industrial SCARA robot so the robot could find a target on the table and move to it on its own. When someone moved the target, the robot found it again and followed. A colleague and I built it together over about a year. My part was turning what the camera saw into positions the robot could reach, and the robot motion itself.

<!--more-->

## The problem in plain language

An industrial robot is very good at going to positions it has been taught. It does not know when a part shows up somewhere new. If the part moves, someone has to teach the robot the new position.

Adding a camera changes that. The camera finds the part, and the robot goes wherever the part actually is. To make that work, the vision software and the motion controller have to agree on where things are, and they have to work together fast enough to keep up.

## What is pattern matching?

Pattern matching works like spotting a friend's face in a crowd. You show the software one example of what to look for, here a small printed marker card. It then searches each new camera image for the best match. It reports where the card is, how it is rotated, and a score for how confident it is.

![The vision tool matching a pen in a camera image and chaining a second measurement step](post_04/vision-tool.webp "The vision tool on a test image. It found the pen with a match score of 0.99, and a second step measures along it. The menu on the left also holds the motion settings, because vision and motion lived in the same application.")

The vision tool could chain steps like this. Pattern matching found the object first, and measurement tools for lines, edges, and circles could then work relative to it.

## How the system works

![Workflow from one-time calibration through capture, target finding, coordinate mapping, and robot motion](post_04/vision-pipeline-portrait.svg "Calibration happens once. After that, every new image goes through the same four steps, which is what lets the robot follow a moving target.")

The robot was an Epson SCARA, a four-axis arm that moves quickly in a horizontal plane, which suits pick-and-place work. It was driven from a Windows PC with a real-time extension and an EtherCAT motion controller. An industrial camera looked down at the table. The vision software and the motion library ran in the same application, so a detected target could become a robot command without passing through a separate system.

### The main technical challenge

The hard part was not finding the card in the image. It was making a position in the image mean the right place for the robot.

The camera measures in pixels, from the corner of its image. The robot measures in millimetres, from its own base. The camera may also sit at a slight angle, and its lens bends straight lines a little. If those differences are ignored, the robot lands near the target but not on it, and the error grows toward the edges of the image.

I handled this with a checkerboard calibration. A checkerboard has corners at known spacing, so photographing it tells the software how the lens distorts the image and how pixels relate to real distances on the table. Relating the same board to the robot's coordinates then links the camera frame to the robot base. After that, any detected position could be converted into an X and Y target for the SCARA.

## Following a moving target

The demonstration repeated the loop continuously. The robot moved to the card and touched it. When someone slid the card to a new spot, the next images showed it somewhere else, so the robot moved to the new position.

{{< project-video src="post_04/scara-follow-target.mp4" poster="post_04/video-poster.webp" caption="Part of the recorded demonstration. Each time the card is moved to a new spot on the table, the camera finds it again and the SCARA moves to it." >}}

![Close-up of the SCARA tool reaching the marker card on the table](post_04/img3.webp "The SCARA's tool reaching the marker card after the vision system located it.")

## What the prototype demonstrated

- **Vision and motion in one application.** The same software found the target and commanded the robot, instead of passing data between separate systems.
- **Camera-to-robot calibration.** A checkerboard calibration turned image positions into robot coordinates.
- **Closed-loop behavior.** The robot kept finding and following the target as it was moved.

This was a demonstration, not a production cell. We did not formally measure how accurately the tool landed on the card or how long the system took from capturing an image to moving. The target was a high-contrast marker card on a plain table, which is easier than real parts under changing light.

## How we built it

The work took about a year, from the first SCARA demonstration to a packaged version of the software.

**Real-time foundation.** The application ran on Windows 10 with a real-time extension and an EtherCAT master. That gave the motion side predictable timing while the vision side ran as a normal Windows program.

**Vision software.** We built the vision tool in C#, with a camera layer that could work with different industrial cameras. It included pattern matching, measurement tools, and a way to save and reload a sequence of steps for a job.

**Robot integration.** On the robot side, the motion library handled homing, speed settings, and the move commands sent over EtherCAT. The calibration fed it targets in robot coordinates.

## My contribution

My colleague and I split the work roughly evenly. My colleague built most of the vision algorithms and the user interface of the vision tool. I built the connection between camera and robot: the checkerboard calibration that turned image positions into robot coordinates, and the robot motion side that moved the SCARA to those targets.

## Why it matters

The useful result is a robot that responds to where things actually are, rather than where they were taught to be. It also showed me how much of vision-guided robotics happens between the two systems. A perfect detection is useless if the robot does not agree on where that detection is, so the calibration is what makes the camera and the robot work as one machine.
