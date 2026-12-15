---
title: Teaching a Robot Where to Grab Objects It Has Never Seen
subtitle: A neural network and a particle swarm that find a safe two-finger grasp in about two seconds
date: 2026-01-27T16:54:19+08:00
weight: 60
author: Andrés Gaona
featuredImage: post_05/cover-authentic.webp
categories:
  - Robotics
  - Artificial Intelligence
tags:
  - Grasping
  - Deep learning
  - Computer vision
  - PSO
  - Stereo vision
facts:
  - label: Role
    value: "Designed and built the whole system and ran all experiments"
  - label: Team
    value: "Solo master's research, under an advisor"
  - label: Period
    value: "2016 – 2018"
  - label: Stack
    value: "Python, CNN, particle swarm optimization, stereo vision, Stäubli TX-40"
  - label: Status
    value: "Tested on a real industrial arm"
  - label: Key result
    value: "94% grasp success on 30 unseen objects, with a grasp found in about 2 s"
draft: false
---

For my master's research, I built a system that looks at an unfamiliar object and decides where a robot gripper should grab it. It finds a grasp in about two seconds, roughly ten times faster than the deep-learning methods I compared it with, at similar accuracy. It also knows when to say no: if no grasp looks safe, it doesn't try. On a real industrial arm, it picked up 30 everyday objects successfully in 94% of trials.

<!--more-->

## The problem in plain language

Picking something up is easy for a person and hard for a robot. A two-finger gripper has to land in the right place, at the right angle, opened to the right width. Grab a mug by its rim instead of its handle, or a pair of glasses across the gap in the middle, and the grasp fails or breaks something.

When I did this work, the best deep-learning methods could find good grasps on objects they had never seen, but they were slow. They checked thousands of possible grasps one by one and took more than 20 seconds per object. Faster methods existed, but they gave up accuracy. My goal was a method that was both quick and reliable, and that could run on a real robot.

## The idea: search smarter, not harder

Instead of checking every possible grasp, I let a swarm of guesses search for the best one.

### What is particle swarm optimization?

Picture a group of people looking for the highest point in a foggy field. Each person can only feel the ground under their feet, but everyone shares what they find. People drift toward whoever is standing highest, while still exploring a little around them. After a while, the whole group gathers on the peak. Particle swarm optimization works the same way: each "particle" is a candidate answer, and the group shares information until it settles on a good one.

Here, each particle is a possible grasp, drawn as a rectangle on the image. Its position and angle say where the fingers go, and its size says how wide the gripper opens.

### What decides which grasp is best?

A small convolutional neural network (CNN) acts as the judge. It looks at the small patch of image under each rectangle and rates how likely the gripper is to hold the object there. I trained it to recognize good grasps, such as a handle with space on both sides for the fingers, and bad ones, such as a patch where the fingers would close on nothing or jam against a wide surface.

I kept the network deliberately small, so it scores a patch in about one millisecond. That speed is what makes the swarm practical: it can afford to evaluate many candidates while it searches.

## How it works

![Workflow from camera image to object segmentation, swarm proposals, CNN scoring, convergence, confidence check, stereo depth, and robot grasp](post_05/grasp-pipeline-portrait.svg "The swarm and the network work in a loop. About 25 rounds are enough for the candidates to agree on one grasp, and the confidence check decides whether the robot should try it at all.")

## The main technical challenge: the same answer every time

A swarm search has some randomness, so on its own it can return a different grasp each time it looks at the same object. A good score isn't enough. A robot needs a grasp that is also repeatable.

I solved this by giving the swarm two goals at once. The first is the network's score. The second pulls candidates toward the center of the object, measured from its outline in the image. Balancing the two took tuning. Weighting the score too heavily made the result jump around between runs. Weighting the center too heavily picked central grasps even when the network disliked them. With the right balance, the swarm settles on a grasp that is both likely to work and consistent from run to run.

The second design decision was the confidence check. The swarm always returns its best guess, even when that guess is poor, for example when an object is too big for the gripper. So the system only accepts the final grasp if the network rates it at 90% or higher. Otherwise it reports that there is no safe grasp. For a real robot, an honest "no" is much better than a confident mistake.

## Teaching the network

I photographed about 200 objects in different positions, around 3,000 images in total, and labeled good and bad grasp locations by hand. Each image produced many training patches, because the same object offers different grasps at different angles and positions. I then expanded the set with mirroring, brightness and contrast changes, and added noise, reaching about 1.5 million training patches.

On 6,000 patches the network had never seen, it classified 91.5% correctly as graspable or not.

![Grasp rectangles found by the system on objects from two datasets](post_05/img3.webp "Grasps found by the system on a public grasping dataset (top) and on my own dataset (bottom). Each yellow-and-blue rectangle shows where the two fingers would close.")

## From a picture to the real world

The swarm finds a grasp in the flat camera image, but the robot needs to know how high the object is, too. I used a stereo camera pair, which judges depth the way two eyes do: an object closer to the cameras shifts more between the two views. The system reads the depth around the chosen rectangle, filters out pixels confused by glare or reflections, and turns the grasp into a full 3D position and angle for the robot.

The robot was a Stäubli TX-40 six-axis industrial arm with a Hiwin two-finger gripper and 3D-printed fingertips. A striped pattern on the table helped the stereo cameras match the two images. For each trial, the arm moved to 10 cm in front of the grasp, turned the gripper to the right angle, closed on the object, and lifted it 30 cm. A grasp counted as successful if the object stayed up for at least a second.

{{< project-video src="post_05/robot-grasping.mp4" poster="post_05/video-poster.webp" caption="Robot trials. The large window shows the arm; the small windows show the grasp rectangle the system chose on the segmented object and the stereo depth map used to find its height." >}}

## What the tests showed

- **Speed:** the full search took 2.0 seconds per object on average, settling in about 25 rounds. The methods I compared it with took 21 to 25 seconds.
- **Accuracy on a public benchmark:** on a widely used grasping dataset, the system matched the reference grasps 74.3% of the time, close to the best compared method at 75.6%.
- **Knowing when to refuse:** when objects that can't be grasped in some positions were included, the system made the right call, a good grasp or a correct "no", 90% of the time.
- **Repeatability:** given the same image several times, it returned nearly the same grasp each time, with the center moving about 9 pixels on average.
- **On the real robot:** across 30 objects in five groups (basic shapes, kitchen items, lab tools, office supplies, and personal items), the arm succeeded in 82% of trials without the confidence check and 94% with it.

![The robot arm grasping a variety of everyday objects](post_05/img4.webp "Some of the 30 objects in the robot trials, from pliers and a toothbrush to a fork, a water bottle, glasses, and an umbrella.")

## Where it struggled

The tests also showed clear limits:

- **White parts:** the training photos had a white background, so the network sometimes confused white areas of an object with empty space. More varied backgrounds in the training set would help.
- **Glass and shiny metal:** clear glass wasn't in the training set, and reflections confused the stereo depth. Metal worked better than glass, but less reliably than matte objects.
- **Awkward shapes:** on a guitar capo, the system sometimes chose a grasp across two parallel arms, and on glasses it sometimes picked the fragile gap between the lenses. It could also find good grasps on those objects, but not every time.

## How I built it

The research took about a year. I wrote the system in Python, from the image processing and the network to the swarm search, the stereo depth step, and the connection to the robot. I collected and labeled the dataset myself, then tested the estimator on two datasets and on the physical robot.

## My contribution

This was my master's research at the Assistive Robotics Laboratory of National Taipei University of Technology, under my advisor's supervision. I designed and built the entire system: the dataset, the neural network, the particle swarm estimator with its confidence check, the stereo depth step, and the integration with the robot arm. I also designed and ran all the experiments.

## Why it matters

Robots in homes, labs, and warehouses meet objects nobody programmed them for. This project showed that a small network and a smart search can find good grasps on unfamiliar objects quickly enough to use on a real arm. It also taught me a lesson I've carried into later work: a system that knows when it is unsure, and stops, is often more valuable than one that is slightly more accurate but always acts.
