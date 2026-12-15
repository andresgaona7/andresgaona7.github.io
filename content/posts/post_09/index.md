---
title: Teaching an In-House Quadruped Robot to Walk
subtitle: Motor communication, a real-time control loop, and gait switching for a four-legged robot, and where a robot panda began
date: 2026-01-27T17:18:00+08:00
weight: 20
author: Andrés Gaona
featuredImage: post_09/cover-authentic.webp
categories:
  - Robotics
  - Control systems
tags:
  - Legged robots
  - Real-time Linux
  - EtherCAT
  - Motor control
  - Gait control
facts:
  - label: Role
    value: "Led the control software: motor communication, the real-time loop and the gait state machine"
  - label: Team
    value: "Led a team of four; teammates built the hardware, MPC and WBC"
  - label: Duration
    value: "About a year"
  - label: Stack
    value: "EtherCAT, RS485, LCM, PREEMPT-RT Linux, Gazebo"
  - label: Status
    value: "Walking on hardware, indoors and outdoors"
  - label: Key result
    value: "Took the robot from simulation to walking outdoors on asphalt, curbs and paving stones"
draft: false
---

I led the control software for a four-legged robot built in-house by a small team. I wrote the layer that talks to all twelve leg motors, set up the real-time loop that commands them on a fixed beat, and built the state machine that decides when the robot stands, walks, or trots. The robot went from simulation, to stepping in a safety harness, to walking outdoors with its finished shell. The same quadruped work was also the starting point for a robot panda, which later became a project of its own.

<!--more-->

## The problem in plain language

A walking robot is always falling, and always catching itself. Every few milliseconds, it has to read where each leg is, decide where it should be, and send twelve motors new commands. If one of those commands arrives late, the robot doesn't just slow down. It stumbles.

That makes the software underneath the walking as important as the walking itself. The controllers that plan each step only work if the plumbing below them is fast and predictable. That plumbing was my main responsibility.

## How the control software is layered

![Control stack from the gait state machine through locomotion controllers, the real-time control loop, and motor communication down to the twelve leg motors](post_09/quadruped-control-stack-portrait.svg "Solid boxes are the layers I built. The MPC and WBC controllers and the hardware were built by teammates.")

At the top, a gait state machine decides what the robot should be doing. Below it, two controllers built by teammates decide how to do it. Model predictive control (MPC) looks a short time ahead, like a driver watching the road rather than the bonnet, and plans the forces each foot should push with. Whole-body control (WBC) turns that plan into a torque for each of the twelve joints, while keeping the whole body balanced. My layers carry those decisions to the motors: a real-time loop that runs on a fixed beat, and the communication that delivers each command and reads back what the joint did.

## Talking to twelve motors on time

The leg motors and supporting electronics used more than one communication standard. I wrote interfaces for three of them: EtherCAT, a fast industrial network; RS485, a simpler serial bus; and LCM, a lightweight messaging library common in legged robotics. Each interface hides its protocol's details behind the same small set of operations, so the controllers above don't need to know which kind of link a motor is on.

Fast links aren't enough on their own. An ordinary operating system can pause any program for a moment to do something else, and for a walking robot that moment can mean a missed step. I set up and tuned real-time Linux (PREEMPT-RT) so the control loop runs on a steady, predictable schedule, like a drummer who never rushes or drags.

## Deciding how to move: stand, walk, trot

On top of the motor layer, I built the state machine that manages the robot's behaviors: standing up, standing still, walking, and trotting. The tricky part is the moments in between. Switching from standing to trotting means moving every leg from one pattern to another without jolting the body. The state machine only allows safe transitions and hands each behavior a clean starting point.

## From simulation to the harness to the street

The team tested new behaviors in a Gazebo simulation first. That way a bad parameter crashed a virtual robot, not a real one.

{{< project-video src="post_09/quadruped-simulation.mp4" poster="post_09/quadruped-simulation-poster.webp" caption="The quadruped walking in the team's Gazebo simulation, where new gaits were tried before running on hardware." >}}

On the real robot, the first steps happened in a gantry harness. The harness holds the body so the legs can move freely, but it catches the robot if something goes wrong.

{{< project-video src="post_09/quadruped-harness-test.mp4" poster="post_09/quadruped-harness-test-poster.webp" caption="An early hardware test. The robot is hung from a gantry while its legs step, so a fall can't damage it." >}}

Once it was stable, the robot walked freely in the lab. During demonstrations, people nudged it with a foot to show it could keep its footing.

{{< project-video src="post_09/quadruped-lab-walking.mp4" poster="post_09/quadruped-lab-walking-poster.webp" caption="The prototype walking freely in the lab, staying on its feet when a person nudges it." >}}

Later, with its finished blue shell, the robot walked outdoors on asphalt, curbs, and paving stones, alongside an earlier prototype.

{{< project-video src="post_09/quadruped-outdoor-walk.mp4" poster="post_09/quadruped-outdoor-walk-poster.webp" caption="The finished robot, in its blue shell, walking outdoors next to an earlier bare prototype." >}}

## Where the robot panda began

The team was also asked to explore a robot that moves like a panda, including climbing. We started with what we already had: quadruped control.

To test the idea quickly, we dressed a commercial robot dog in a panda costume to try panda-like walking. We also built small climbing limbs from servo motors and tested how well they could grip a palm trunk. I worked on both, the behaviors on the costumed robot dog and the climbing-limb prototypes.

{{< project-video src="post_09/panda-concept-tests.mp4" poster="post_09/panda-concept-tests-poster.webp" caption="Early panda concept tests. Left: a commercial robot dog walking in a panda costume. Right: a plush panda with prototype climbing limbs gripping a palm trunk, with a safety strap attached." >}}

![A prototype climbing limb made of small servo motors wrapped around a palm trunk, held by a red safety strap](post_09/panda-climbing-limb-prototype.webp "One of the servo-based climbing limbs, testing its grip on a palm trunk.")

These tests showed that a panda's body and its climbing needed their own design rather than a costume over a robot dog. The panda then became a separate project with a custom-built robot, described in [the bionic panda project]({{< relref "posts/post_10" >}}).

## Engineering notes

- **Control loop:** 500 Hz, written in C++ and running on PREEMPT-RT Linux.
- **EtherCAT cycle:** 1 ms.
- **Motor links:** EtherCAT, RS485 and LCM behind one shared interface, so the controllers above never see the protocol.
- **Gait states:** Stand up, stand, walk and trot, with only safe transitions allowed between them.
- **Timing:** Loop jitter on PREEMPT-RT was not formally measured.

## My contribution

Over about a year, I led the quadruped's control software and a team of four engineers. I built the motor communication interfaces for EtherCAT, RS485, and LCM. I set up and tuned real-time Linux for a deterministic control loop. I built the state machine for standing, walking, and trotting. Teammates built the robot's hardware, the MPC and WBC locomotion controllers, and the Gazebo simulation. My layers are what those controllers ran on when the robot walked on hardware. In the panda's concept phase, I worked on the robot-dog behaviors and the climbing-limb prototypes.

## Why it matters

Legged robots get attention for their walking, but walking depends on unglamorous foundations: every motor command arriving on time, and every change of gait being safe. This project gave me hands-on experience building those foundations on a real robot. It took the work from a simulator to the outdoors, and it gave a new robot, the panda, a place to start.
