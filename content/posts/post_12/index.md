---
title: Planning a Panda Robot's Bamboo Grasp with MoveIt 2
subtitle: Robot model, motion planning, a staged grasp pipeline, and a map of where the full task succeeds
date: 2026-09-23T12:00:00+08:00
weight: 35
author: Andrés Gaona
featuredImage: post_12/cover.webp
categories:
  - Robotics
  - Motion planning
tags:
  - ROS 2
  - MoveIt 2
  - MoveIt Task Constructor
  - Manipulation
  - Inverse kinematics
  - Collision checking
  - C++
facts:
  - label: Role
    value: "Built the grasping software: MoveIt setup, trajectory executor, pick-and-place pipeline and reachability test"
  - label: Team
    value: "Solo"
  - label: Duration
    value: "About two months"
  - label: Stack
    value: "ROS 2, MoveIt 2, MoveIt Task Constructor, C++"
  - label: Status
    value: "Simulation; the real arm ran simple single-arm motions"
  - label: Key result
    value: "A task-level map of where the full pick-and-place plans successfully"
  - label: Code
    value: moveit-bamboo-grasp on GitHub
    url: https://github.com/andresgaona7/moveit-bamboo-grasp
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

The panda robot needed hands as well as legs. I built its grasping software with MoveIt 2: a robot model MoveIt could plan with, a bridge from planned motions to the robot's controller, a staged pick-and-place task for a piece of bamboo, and a collision model of the whole upper body. Then I tested where in front of the robot the complete task could succeed. This work was done in simulation, with the real arm following only simple single-arm motions.

<!--more-->

## The other half of the panda

The [panda robot post]({{< relref "posts/post_10" >}}) covers how the robot climbs and walks. This post is about its arms. The goal sounds simple: see a piece of bamboo, plan how to reach it, pick it up, and put it somewhere else.

Doing that reliably takes more than moving an arm between two positions. The software has to know the robot's exact shape, know where the bamboo is, avoid hitting anything (including the robot itself), and hand a safe motion to the controller. I used MoveIt 2, the standard motion-planning framework for ROS 2, to do it.

## Describing the robot so MoveIt can plan

A planner can only be as good as its description of the robot. The robot model (URDF) lists every link and joint, its limits, and its shape. Each moving link has a detailed shape for display and a simpler one for collision checking. A fixed point at the end of the arm marks exactly where the gripper should go.

With the MoveIt Setup Assistant, I defined the arm's planning groups, the inverse-kinematics solver, a default planner, useful named poses, joint speed and acceleration limits, and the link to the trajectory controller.

{{< image-pair
  left="post_12/img1_1.webp"
  left_alt="MoveIt Setup Assistant self-collision configuration for the panda arm"
  right="post_12/img1_2.webp"
  right_alt="MoveIt Setup Assistant planning group for the panda arm"
>}}

Two small mistakes showed how sensitive the chain is. Without acceleration limits, MoveIt couldn't produce a usable trajectory. Without the controller's action name, it found a plan but had no one to send it to.

## A plan is not a movement

Seeing a smooth animation in RViz only means MoveIt found a path. It doesn't mean the controller received it, or that the arm followed it. So I treated planning, sending, execution, and feedback as separate steps to check.

The panda already had its own low-level control system, so I wrote a C++ executor to connect the two. It smooths the planned points, applies speed limits, and passes the commands on. Then it keeps reading the joints, and moves on to the next target only when the arm has actually arrived. If the arm doesn't arrive in time, it reports a timeout instead of carrying on.

{{< project-video src="post_12/arm-trajectory-execution.mp4" poster="post_12/arm-trajectory-execution-poster.webp" caption="A single panda arm on the lab bench following simple motions, next to the plan shown in MoveIt." >}}

## Picking up bamboo in stages

With the arm following MoveIt's trajectories, I built the full pick-and-place task with the MoveIt Task Constructor (MTC). MTC splits a task into stages and plans them together.

![Seven stages of the pick-and-place task, from receiving the object pose to releasing the bamboo](post_12/pick-and-place-stages-portrait.svg "The pick-and-place task as a chain of stages. When planning fails, the failing stage shows where the problem is.")

The main benefit is in debugging. Instead of a bare "planning failed," each stage reports separately, so it's clear whether the problem is the object's position, the grasp angle, a joint limit, or a collision.

## Giving the planner better choices

The first version often gave up while searching for a grasp, even when the bamboo was within reach. It tried too few arm configurations, and it approached with only one palm orientation. That's like trying to pick up a cup with your hand only ever turned one way.

I changed the task to try up to 32 inverse-kinematics solutions and 32 grasp angles around the bamboo, to drop near-duplicate solutions, and to try a second grasp with the palm flipped. I also used simpler collision shapes where detailed meshes weren't needed. A grasp that failed one way could now succeed the other way.

{{< image-pair
  left="post_12/img4_1.webp"
  left_alt="Grasp candidate around the bamboo with the palm in one orientation"
  right="post_12/img4_2.webp"
  right_alt="Grasp candidate around the bamboo with the palm flipped"
>}}

An inverse-kinematics failure doesn't always mean the target is too far away. The requested hand angle may be awkward, a joint may hit its limit, part of the arm may collide, or the solver may start from a poor position. The improvements came from better grasp choices, more candidates, and more accurate collision settings, not from replacing MoveIt's solver.

## Contact the planner should allow

The panda's gripper was designed so that part of the last arm link touches the bamboo during a grasp. MoveIt saw that as a collision and rejected almost every valid grasp. I told MoveIt which hand and arm links were allowed to touch the bamboo. Once picked up, the bamboo is attached to the robot model, so MoveIt keeps accounting for its size while carrying it.

{{< image-pair
  left="post_12/img5_1.webp"
  left_alt="Collision shapes of the gripper and final arm link"
  right="post_12/img5_2.webp"
  right_alt="Simplified collision geometry of the gripper"
>}}

That setting only tells the planner the contact is expected. It doesn't measure force or make the arm soft. Handling unexpected contact on a real robot would need a separate safety layer with sensing and a defined stop.

## Planning with the whole upper body

The first tests used one arm alone, which ignored the rest of the robot. I extended the model to the left and right arms and hands, the torso, and the panda head. Now a target could look reachable for the hand while the elbow hit the body, or the arm crossed in front of the head, and the planner would catch it.

{{< image-pair
  left="post_12/img6_1.webp"
  left_alt="Upper-body collision model with both arms, torso and head"
  right="post_12/img6_2.webp"
  right_alt="Upper-body collision model seen from above"
>}}

## Mapping where the full task works

To find where the robot could work reliably, I wrote a test that moved a virtual bamboo through a 3D grid. At every point, it ran the same complete pick-and-place planner as the application: approach, grasp, lift, carry, and place. Green means the whole task planned successfully; red means it didn't.

The grid covered x = 0.20–0.40 m, y = −0.30–0.20 m, and z = 0.10–0.50 m, in 0.05 m steps. Successful tasks clustered in a smaller region, roughly x = 0.20–0.35 m, y = −0.30–0.15 m, and z = 0.15–0.40 m.

{{< project-video src="post_12/reachability-map.mp4" poster="post_12/reachability-map-poster.webp" caption="The task-level reachability map. Each green cell is a bamboo position where the full pick-and-place planned successfully; red cells failed." >}}

This is more useful than asking whether the hand can touch each point, because it tests the whole task. It's still a planning result, not a hardware success rate. On a real robot, camera accuracy, calibration, motor tracking, and contact all matter too.

## Engineering notes

- **Planner:** OMPL RRTConnect through MoveIt 2.
- **Grasp search:** Up to 32 inverse-kinematics solutions and 32 grasp angles per target, near-duplicates removed, plus a flipped-palm alternative.
- **Executor:** A C++ node that smooths and speed-limits the plan, waits for the arm to arrive at each point, and reports a timeout if it doesn't.
- **Collision model:** Both arms and hands, the torso and the head, with the gripper links allowed to touch the bamboo.
- **Reachability test:** A 5 cm grid over x = 0.20–0.40 m, y = −0.30–0.20 m and z = 0.10–0.50 m, running the full pick-and-place at every point.

## What I contributed

I did the grasping work described here: preparing the robot model and MoveIt configuration, writing the trajectory executor with its arrival and timeout checks, building the MTC pick-and-place pipeline and its grasp improvements, extending collision checking to the full upper body, and writing the reachability test. The work was validated in simulation. The real arm was used only for simple single-arm motions.

## What planning can and can't do

The most useful result wasn't one successful pick. It was a system split into parts that could each be checked: robot model, object pose, grasp, collision scene, planner, trajectory, feedback, and control. When something failed, I could find where.

The work also showed the limits of planning. Every new object, grasp, or contact needs to be modeled by hand. Trying more grasp options improves success but costs planning time. A planner assumes the world matches its model, and on a real robot it often doesn't. That's the same wall the walking work hit, and it's why the next stage of the panda project moved to reinforcement learning: training a controller in simulation to learn behavior from experience instead of planning every motion. That approach is the subject of [the reinforcement learning post]({{< relref "posts/post_15" >}}).
