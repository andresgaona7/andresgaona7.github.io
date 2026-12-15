---
title: A Robot That Sorts Plastic Waste on a Moving Conveyor
subtitle: Real-time detection with YOLO and a fast-picking delta robot, from the lab to a recycling plant
date: 2026-01-27T17:00:12+08:00
weight: 50
author: Andrés Gaona
featuredImage: post_06/cover-authentic.webp
categories:
  - Robotics
  - Artificial intelligence
tags:
  - Deep learning
  - Computer vision
  - YOLO
  - Delta robot
  - Modbus
  - Waste sorting
facts:
  - label: Role
    value: "Built the vision module and designed the fast-picking algorithm"
  - label: Team
    value: "A mechanical team built the delta robot, conveyor, suction and low-level motion control"
  - label: Duration
    value: "About a year"
  - label: Stack
    value: "Python, OpenCV, YOLO on GPU, Intel RealSense, Modbus TCP"
  - label: Status
    value: "Deployed in a recycling plant"
  - label: Key result
    value: "97% recognition and 60 picks a minute in the lab; about 83% vision accuracy in the plant"
  - label: Code
    value: waste-sorter-vision on GitHub
    url: https://github.com/andresgaona7/waste-sorter-vision
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

I built the vision system and the picking logic for a robot that pulls plastic waste off a moving conveyor and sorts it. A camera finds and classifies each item, and a delta robot picks it up with suction and drops it in the right bin. In controlled tests it recognized items correctly 97% of the time and made about 60 picks a minute. It then went into production at a recycling plant, where real, messy waste brought vision accuracy down to about 83%.

<!--more-->

## The problem in plain language

Recycling plants sort plastic by type, because different plastics are melted and reused separately. Machines do most of the sorting, but they aren't fully reliable. Workers stand along the line and pick out by hand any item made of the wrong material. It's repetitive work, and errors slip through.

The goal was a robot that could do that quality-control job: watch a fast, cluttered conveyor, recognize which items don't belong, and pick them off before they move past.

## How it works

The system has three parts: a delta robot with a suction gripper, a 3D camera above the conveyor, and an industrial PC that runs both vision and motion.

A delta robot is the fast, spider-like robot often seen in packaging lines. Three light arms meet at a small platform underneath, so it can dart down, grab something, and come back up very quickly. That speed suits a conveyor that never stops.

![Workflow from capturing color and depth through detection, 3D location, conveyor tracking, pick planning, and the delta robot's pick and drop](post_06/sorter-pipeline-portrait.svg "Vision and motion run in separate threads, so the camera keeps detecting new items while the robot is busy picking. Vision passes each item's position, type, and confidence to motion over Modbus.")

### Seeing the waste

For detection I used YOLO, a neural network that finds and labels many objects in a single pass over an image. That makes it fast enough for video. The network marks each item with a box, a plastic type, and a confidence score. A depth map from the same camera gives the item's height, so the robot knows how far down to reach.

![YOLO detections on bottles and containers on the conveyor, each marked with a colored box](post_06/img2.webp "Detection on the conveyor. Each box is one item the network found, colored by its type.")

### Picking from a moving belt

The vision side sends each detected item's position, type, and confidence to the motion side over Modbus, a simple industrial protocol. The motion side keeps a list of items and updates where each one should be as the conveyor carries it along. For each pick, it checks whether the robot can still reach the item in time and plans a trajectory only if it can. Items it can't reach are skipped instead of chased.

{{< project-video src="post_06/lab-picking.mp4" poster="post_06/lab-picking-poster.webp" caption="Lab test with a controlled feed: bottles and drink cartons arrive on the conveyor, and the delta robot picks them off one by one." >}}

## The main technical challenge: keeping vision and motion in step

Everything is moving, so every step adds delay, and delay turns into missed picks. Early on, YOLO running on the processor managed less than one frame per second, far too slow for a conveyor. I rebuilt the vision stack so the network ran on the GPU, which brought the full pipeline to about 21 frames per second.

Speed alone wasn't enough. The camera, the depth sensor, and the robot all run on different clocks: the color camera at 30 frames per second, the depth sensor at 20, and the robot on its own cycle. I timestamped each image when it was captured and when processing finished, so the motion side could work out where each item had moved by the time the robot reached it. Running vision and motion in separate threads kept the camera detecting new items while the robot was mid-pick.

There were detection problems to solve, too. The same item sometimes produced several overlapping boxes, or only part of it was recognized. I tuned the confidence and overlap filters, and added a minimum distance between detections, so each item reached the robot once.

## From the lab to a recycling plant

We first tested the system in the lab under controlled conditions: a fixed feed rate, items placed in similar positions, similar shapes, and a single picking motion. In those tests:

- **Recognition:** detection, classification, and location were correct 97% of the time.
- **Vision speed:** the camera pipeline ran at 21 frames per second.
- **Robot speed:** the delta robot completed 60 picking cycles per minute.
- **Picking:** 87% of items were picked and dropped correctly.

The system then went into production at a recycling plant. Real waste is much harder than a lab feed: bottles pile on top of each other, labels are torn, and items are crushed, dirty, or half-hidden. On the plant's line, vision accuracy dropped to about 83%. That figure is an estimate from operation rather than a logged test, and we didn't formally measure the other figures there.

![The sorting machine installed on a recycling plant's line, with its frame over the conveyor and the control screen beside it](post_06/img3.webp "The machine on the recycling plant's line, with the delta robot inside the white frame and the operator screen on the right.")

{{< project-video src="post_06/plant-picking.mp4" poster="post_06/plant-picking-poster.webp" caption="The delta robot picking from a crowded belt of mixed plastic waste at the recycling plant." >}}

## How I built it

The project took about a year, from the first lab tests to the plant installation.

**Vision in Python.** I built the vision module in Python with OpenCV, compiled with GPU support so YOLO ran on an NVIDIA GTX 1080. The module read color and depth from an Intel RealSense camera, applied the detection filters, calculated each item's height, and saved detection images for later review. I also built an operator view with sliders to adjust the confidence and overlap thresholds while the line was running.

**Communication over Modbus.** I chose Modbus TCP for the link to the motion side. Each update carries the item's position, type, confidence, and timestamps, with spare registers left free for extra data later.

**Fast-picking logic.** On the motion side, I designed the picking algorithm: tracking items on the conveyor, checking whether each pick was still feasible, and planning the robot's trajectory to reach it.

## My contribution

I built the vision module, from training and tuning the detection model to depth measurement and the Modbus link. I also designed the fast-picking algorithm on the motion side. A mechanical team designed and built the delta robot, the conveyor, the pneumatic suction system, and the low-level motion control.

## Why it matters

The project showed that a vision-guided robot can take over a repetitive quality-control job on a real recycling line. It also showed how much harder real conditions are than a lab: the same system that scored 97% on a tidy feed reached about 83% on real waste. Closing that gap would take more training data from the plant itself, and that lesson about building datasets from real operating conditions has shaped how I approach vision projects since.
