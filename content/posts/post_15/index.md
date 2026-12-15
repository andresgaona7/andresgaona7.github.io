---
title: Teaching the Panda Robot to Walk with Reinforcement Learning
subtitle: Training a walking controller in simulation to imitate an animal, and getting it ready for the real robot
date: 2026-12-14T18:00:00+08:00
weight: 31
author: Andrés Gaona
featuredImage: post_15/cover-authentic.webp
categories:
  - Robotics
  - Four-legged robotics
tags:
  - Reinforcement learning
  - Legged robots
  - MuJoCo
  - Gazebo
  - ROS 2
  - Motion imitation
facts:
  - label: Role
    value: "Led the reinforcement learning work and built the robot's ROS 2 stack"
  - label: Team
    value: "Led a team of four; the mechanical team designed the body"
  - label: Duration
    value: "About a month of training, building on earlier prototypes; testing ongoing"
  - label: Stack
    value: "Reinforcement learning, MuJoCo, ROS 2, Gazebo, CAN"
  - label: Status
    value: "Simulation; all motors and the IMU bench-tested, floor tests next"
  - label: Key result
    value: "Walks at 5–22 cm/s, turns and stops on command, and carries a 1.7 kg costume"
  - label: Code
    value: panda-rl-walking on GitHub
    url: https://github.com/andresgaona7/panda-rl-walking
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

The panda robot's hand-planned gait was safe but slow, stiff, and hard to change. For its fourth version, I replaced it with a walking controller trained by reinforcement learning. The controller learned in simulation to imitate an animal's walk. In simulation, it walks at any speed from 5 to 22 cm/s, turns, stops, and starts again on command, and a separate behavior selector chooses when to walk, sit, rest, or stretch. The policy runs in Gazebo through the same ROS 2 software the real robot will use, and moving it onto the hardware is the next step.

<!--more-->

## Why the robot had to learn

In [the previous version]({{< relref "posts/post_10" >}}), every step was planned by hand. The robot shifted its weight, lifted one paw, placed it, and shifted again. It worked, but it moved forward at about a centimeter per second. It looked like a careful machine rather than an animal, and every change of stride meant new paths and new checks. [The grasping work]({{< relref "posts/post_12" >}}) hit the same wall: every motion had to be modeled in advance.

Reinforcement learning (RL) turns this around. Instead of writing the motion, you describe what good walking looks like and let the controller practice millions of times in simulation, improving whenever it does better. It's closer to how an animal learns to walk than to how an engineer draws a path.

## How the robot learns

![Six steps from animal motion to a walking policy ready for the robot](post_15/rl-pipeline-portrait.svg "The training pipeline. Every step except the last runs in simulation.")

## Starting from an animal

A learning robot needs an example of what good walking looks like. I used a pretrained animation model of a dog's movement to generate clips of a dog walking, turning, starting, and stopping. These are generated animation, not recordings of a real animal, but they give a natural target for the robot to copy.

{{< project-video src="post_15/dog-motion-reference.mp4" poster="post_15/dog-motion-reference-poster.webp" caption="Generated dog motion used as the reference: a dog skeleton walking, shown as a 3D plot." >}}

A dog and the panda robot have different proportions, so the clips are fitted onto the robot's 20 joints in MuJoCo, a physics simulator built for this kind of training. The fitted walk keeps three feet on the ground at all times, which suits the robot's weight and wide stance.

## Learning one skill at a time

The controller, called a policy, is a small neural network. Every 20 ms it looks at the robot's state and the next part of the reference walk, then adjusts each joint's target angle by a small amount. A position controller turns those targets into motor torque 500 times per second, capped at each motor's limit.

I trained it in stages, each starting from the one before: stand, walk straight, change speed, turn, and finally stop and start. Teaching everything at once is like learning to drive in traffic on your first day. One skill at a time is far easier to learn and to debug.

An early run showed why the rewards needed care. With the original scoring, an untrained robot earned more by falling over at once than by walking badly, and it learned exactly that: its episodes shrank from 10 seconds to 1.3. Adding a reward for staying upright fixed it.

{{< project-video src="post_15/policy-straight-walk.mp4" poster="post_15/policy-straight-walk-poster.webp" caption="The trained policy walking straight in MuJoCo at 0.20 m/s, with a panda-like sway of the body." >}}

## Walking like a panda, not a dog

The first policy walked with a level, steady body. I then trained a second version that adds a panda's side-to-side sway, roll, and twist of the body while keeping every motor within its rated torque. The dog's own fast pacing walk, where both legs on one side move together, didn't work at all. The panda robot's stance is too wide to balance on one side's two feet.

Speed is controlled by the rhythm of the steps, not their length. The same stride is played faster or slower, from 0.05 to 0.22 m/s. At the top speed, the hock and wrist motors reach nearly their full rated torque, which marks the robot's practical limit.

## Turning, stopping, and following commands

Next the policy learned to turn, on circles as tight as 0.7 m across, and to stop on command: the steps shorten until it stands square, then grow again when it's told to go. Stopping from 0.20 m/s takes about 3 seconds and 0.6 m.

{{< project-video src="post_15/policy-turning.mp4" poster="post_15/policy-turning-poster.webp" caption="Walking a 0.7 m circle to the left at 0.20 m/s. The circle wasn't part of training." >}}

The real test is unpredictable commands. With random speed changes, turns, stops, and starts every few seconds, the panda-style policy didn't fall in any of its test runs.

{{< project-video src="post_15/policy-live-commands.mp4" poster="post_15/policy-live-commands-poster.webp" caption="Random live commands: stopping, starting, turning, and changing speed, with the policy reacting each time." >}}

## Preparing for a robot that isn't perfect

A policy that only works on a perfect simulated robot will fail on a real one. The panda will wear a fabric costume, its masses are estimates, and no two builds are identical. So during training, every episode changed the robot slightly: link masses and inertias, the position of its center of mass, and a fabric cover of up to 1.7 kg. In tests with a fixed cover, the policy kept walking with the full 1.7 kg, and even with 2.3 kg, beyond what it was trained on.

## More than walking: a behavior selector

An animal doesn't walk all the time. It sits, lies down, and stretches. I added a behavior selector on top of the separately trained skills. It either follows a command, or in automatic mode chooses for itself when the robot should walk, sit, rest, or stretch.

{{< project-video src="post_15/behavior-selector.mp4" poster="post_15/behavior-selector-poster.webp" caption="The behavior selector in MuJoCo: a commanded stretch, then sitting, lying down to rest, and walking, chosen automatically. Shown at 2× speed." >}}

## From simulation to the robot's own software

A trained policy is only useful if the robot can run it. I built the robot's ROS 2 software in layers: motor and IMU drivers, a state estimator that works out the body's height, speed, and foot loads from the sensors, the walking node that runs the policy every 20 ms, and a Gazebo simulation that stands in for the hardware with exactly the same interfaces. When a policy is exported, a check confirms the walking node produces the same output as the training environment.

In Gazebo, the policy walks, turns, and stops from standard speed commands, using the estimated state rather than the simulator's perfect knowledge. The startup sequence (enable, stand up, walk, stop, release) and getting up from lying on its belly are also checked there.

On the hardware side, the Panda V4 has 20 motors on a single CAN bus and an IMU. All 20 motors and the IMU have passed bench tests, and a step-by-step test plan for the whole robot is ready, from checks on a support stand to first steps on the floor.

## Engineering notes

- **Algorithm:** PPO from Stable-Baselines3, trained directly in MuJoCo.
- **Policy network:** A small network with two hidden layers of 128 units, trained alongside a critic of the same size.
- **Training time:** About 2 hours on the CPU, with several MuJoCo simulations running in parallel.
- **Rates:** The policy runs every 20 ms (50 Hz); a position controller turns its targets into torque at 500 Hz.
- **Observation:** The robot's state plus the next part of the panda-style reference walk.
- **Action:** An offset added to each of the 20 joints' target angles.
- **Randomization:** Link masses and inertias, center of mass position, and a fabric cover of up to 1.7 kg.
- **Deployment check:** On export, the ROS 2 walking node's output is compared with the training environment's.

## What I contributed

Leading a team of four, I ran the reinforcement learning work: generating the dog motion references, building the MuJoCo model and fitting the motions to it, designing the staged training and its rewards, adding the robot randomization and the behavior selector, and building the ROS 2 stack that runs the policy in Gazebo and on the robot. The mechanical team designed the robot's body. Because the earlier prototypes had already taught us the robot's model, motors and software, the training phase took about a month. Testing is still ongoing.

## Where it stands

Everything shown here runs in simulation. Each result comes from a small number of runs without pushes or changes of floor friction, so it isn't yet a measure of robustness. The robot's model is also still partly estimated. The next step is the real robot: running the bench-tested hardware through the test plan, then letting the policy take its first steps on the floor.

Compared with the hand-planned gait, the difference is already clear. The robot walks many times faster, turns and stops on command, and moves more like an animal. Adding a new behavior now means training a skill rather than designing every motion by hand.
