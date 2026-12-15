---
title: Building a Panda Robot That Grips, Climbs, and Walks
subtitle: From servo climbing limbs to a custom four-legged panda with a balance-aware walking gait
date: 2026-01-27T17:21:21+08:00
weight: 30
author: Andrés Gaona
featuredImage: post_10/cover-authentic.webp
categories:
  - Robotics
  - Four-legged robotics
tags:
  - Legged robots
  - Bio-inspired robotics
  - ROS 2
  - Gazebo
  - MoveIt
  - Gait control
facts:
  - label: Role
    value: "Led the software: ROS 2 workspace, motor drivers and the balance-aware gait"
  - label: Team
    value: "Led a team of four; the mechanical team designed the body, paws and costume"
  - label: Duration
    value: "About four months"
  - label: Stack
    value: "ROS 2, Gazebo, MoveIt, CubeMars and Dynamixel motors"
  - label: Status
    value: "Walking on the lab floor under joystick control"
  - label: Key result
    value: "Walking cycle cut from 25 s to 8.3 s; the costumed robot walked across the lab"
  - label: Code
    value: panda-balance-gait on GitHub
    url: https://github.com/andresgaona7/panda-balance-gait
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

The robot panda started as a costume on a robot dog. In its third version, it became a custom four-legged robot with stronger motors and a new body. I led its software, from the motor drivers to a walking gait that keeps the robot balanced by shifting its weight before every step. Over about four months, the robot went from simulation, to stepping on a support stand, to walking across the lab floor in its panda costume under joystick control.

<!--more-->

## Where the panda left off

The panda began inside the quadruped project described in [the in-house quadruped post]({{< relref "posts/post_09" >}}). We tested panda-like walking by dressing a commercial robot dog in a costume, and we built small climbing limbs to see whether a robot could hold onto a tree. Those tests made the goal clear. A panda needs its own body, one that can grip like a climber and walk like a heavy, deliberate animal.

## Testing whether robot limbs could climb

Before designing a new body, we needed to know whether a limb made of small servo motors could do the basic work of climbing: wrap around a trunk, hold on, and pull itself along. We built a climbing rig with two pairs of grasping limbs on a short frame and tested it on two surfaces, first a ridged plastic pipe and then a real log.

{{< project-video src="post_10/climbing-grip-pipe.mp4" poster="post_10/climbing-grip-pipe-poster.webp" caption="The climbing rig gripping a horizontal pipe with two pairs of servo limbs, testing its grip and pull-up motion." >}}

The log was the harder test. Its bark is uneven, its diameter changes along its length, and it can't be gripped the same way at every point.

{{< project-video src="post_10/climbing-grip-log.mp4" poster="post_10/climbing-grip-log-poster.webp" caption="The same rig on a real log, where the limbs have to adapt to bark and a changing diameter." >}}

I worked on these climbing prototypes. They showed that the gripping and pull-up motions could work, and they shaped how the limbs and paws of the next robot were designed.

## What changed in version three

Version three was a new robot, not an upgrade of the old parts. Four things changed:

- **Stronger motors.** The legs moved to CubeMars actuators, with smaller Dynamixel motors where less force was needed. The earlier small servos couldn't carry a full panda-sized body.
- **A new body.** The mechanical team designed a sturdier frame, new paws, and a fitted panda costume.
- **A rebuilt software stack.** I organized the software as a single ROS 2 workspace, the standard framework for connecting robot programs. Drivers, control, sitting, walking, and state estimation each live in their own package, and a supervised startup checks the motors before enabling them and turns them off first when shutting down.
- **A balance-aware gait.** Instead of moving legs on a fixed rhythm, the robot moves its weight before every step, as described below.

## Trying it in simulation first

Every motion was tried on a virtual copy of the robot in Gazebo, a robot simulator, before it reached the hardware. Before each run, the motion planning library MoveIt checked every paw path against the real joints' limits, so impossible or overly fast motions were rejected in software instead of discovered on the robot.

{{< project-video src="post_10/panda-v3-simulation.mp4" poster="post_10/panda-v3-simulation-poster.webp" caption="The version-three panda walking in Gazebo, where each gait was checked before running on hardware." >}}

## Walking with one paw off the ground

A four-legged animal walking slowly always keeps three paws on the ground. Think of a stool with three legs: it stands as long as its weight sits inside the triangle the legs form. Lift one leg of a four-legged stool without moving its weight first, and it tips over.

![Six steps of the balance-aware gait, from shifting the body to repeating for the next paw](post_10/balance-aware-gait-portrait.svg "How the robot takes each step. It moves its weight over three paws before it lifts the fourth.")

The robot does the same. Before lifting a paw, it shifts its body sideways so the center of mass moves inside the triangle formed by the other three paws. A model of the robot checks that the center of mass really is inside the triangle, and by how much. Only then does the paw lift, swing forward, and land. The robot pauses so the paw can take weight, then shifts to the other side for the next paw.

## From the stand to the floor

The first hardware tests kept the robot on a support stand, so its legs could practice the walking motion without the risk of a fall.

{{< project-video src="post_10/panda-v3-support-stand.mp4" poster="post_10/panda-v3-support-stand-poster.webp" caption="The bare robot on a support stand, moving its legs through the walking motion without carrying its own weight." >}}

Next came the floor. The early free-standing tests were slow and careful, one paw at a time.

{{< project-video src="post_10/panda-v3-first-steps.mp4" poster="post_10/panda-v3-first-steps-poster.webp" caption="Early free-standing steps on the lab floor, before the costume was fitted." >}}

The first floor gait took 25 seconds per walking cycle. Tightening the timing brought that down to 8.3 seconds without changing the paw paths. In two recorded floor trials of this faster gait, all four legs lifted and landed as planned, without slipping or dragging that the operator could see, and both runs ended with the motors safely disabled.

The last step was a version of the gait that a person could drive with a joystick instead of replaying a saved sequence. With the costume on, the robot walked across the lab floor.

{{< project-video src="post_10/panda-v3-floor-walk.mp4" poster="post_10/panda-v3-floor-walk-poster.webp" caption="The costumed panda walking across the lab floor, driven with a joystick using the balance-aware gait." >}}

## What the planned gait couldn't do

The balance-aware gait did what it was designed to do. The robot walked without falling. But the same carefulness that kept it upright also showed the limits of planning every motion by hand.

- **It was slow.** Shifting the body before every single step means most of the time goes to moving sideways, not forward. The planned forward pace was only about a centimeter per second.
- **It didn't look like a panda.** Hand-tuned paw paths are safe, but they move like a careful machine, not like an animal.
- **It was hard to change.** A longer stride or a faster pace meant designing new paths and re-checking them against every joint limit. A 150 mm stride, for example, failed those checks at the existing pace and stance.

The joint logs also showed the left-front leg sometimes lagging behind its planned position at the end of a swing. That's a reminder that a plan written in advance can't react to what the real robot is doing.

## What I contributed

I led the software for the panda's third version over about four months, leading a team of four. I built the ROS 2 workspace and its supervised startup and shutdown, integrated the motor and sensor drivers, and developed the balance-aware gait: the body shift, the balance check, the paw paths, the timing, and the joystick-driven version. I ran the simulation and hardware tests. The mechanical team designed the body, paws, and costume. Earlier, I also worked on the climbing-limb prototypes.

## What comes next: letting the robot learn to walk

The planned gait proved that the panda's body and software could walk safely. The next question was how to make it walk faster and more like a real animal, without hand-designing every motion. For the next version, we turned to reinforcement learning: training a walking controller in simulation to imitate an animal's walk, then preparing it to run on the robot. That approach is the subject of [the reinforcement learning post]({{< relref "posts/post_15" >}}).
