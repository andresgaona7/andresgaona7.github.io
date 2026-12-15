---
title: Building Indoor Mobile Robots, From a Student Prototype to an Industrial AMR
subtitle: A low-cost teleoperated robot built from scratch, and the motion software for a professional autonomous mobile robot years later
date: 2026-01-27T17:08:08+08:00
weight: 40
author: Andrés Gaona
featuredImage: post_08/cover-authentic.webp
categories:
  - Mobile robotics
tags:
  - Mobile robotics
  - AMR
  - ROS
  - Odometry
  - Teleoperation
  - EtherCAT
facts:
  - label: Role
    value: "Co-built the student robot; built the industrial AMR's motion-control software"
  - label: Team
    value: "Student robot with a classmate; AMR with a hardware team"
  - label: Duration
    value: "AMR about a year"
  - label: Stack
    value: "ROS, Arduino, sonar and gyroscope; EtherCAT drives on the AMR"
  - label: Status
    value: "Student robot tested and mapping; AMR shown in demonstrations"
  - label: Key result
    value: "Student robot climbed 20° slopes and mapped rooms; AMR driven on industrial drives"
draft: false
---

Mobile robots run through my career. As an undergraduate, I co-built a low-cost indoor robot from scratch, with its mechanics, electronics, and ROS control software. It could be driven by joystick without hitting obstacles, tracked its own position, and later drew maps of the rooms it explored. Years later, I led the motion-control software for an industrial autonomous mobile robot (AMR): the teleoperation, the odometry, and the interface to its EtherCAT motor drives.

<!--more-->

## The problem in plain language

A mobile robot has to answer two questions all the time: how do I move, and where am I? Moving means turning commands into precise wheel motion. Knowing where you are, without GPS indoors, usually starts with odometry: counting how far each wheel has turned and adding up the motion, the way you might estimate your position by counting steps with your eyes closed.

Both robots in this post are built around those two questions. The first answered them on a student budget. The second answered them for a robot meant to work in real buildings.

## Part 1: a low-cost robot built from scratch

In Ecuador, commercial research robots were expensive and hard to get. For our bachelor's project, a classmate and I designed and built our own platform so students and researchers could test algorithms on real hardware. Our advisors guided the work.

The finished robot was an octagon about 50 cm across and 30 cm tall, weighing about 10 kg. It had a top speed of 0.5 m/s. Two driven wheels steered it by turning at different speeds, a layout called differential drive, and two free-turning wheels kept it stable.

### Sizing the motors for the worst case

The hardest moment for a robot's motors is starting from a standstill on a slope. We worked out the torque needed to get the robot moving on a 15° incline, with a safety factor of two, and chose stepper motors with some margin to spare. In testing, the robot climbed slopes of up to 20° without losing traction.

### Sensing obstacles on a budget

To avoid collisions, we placed a ring of eight ultrasonic sensors around the robot. They work like a bat's sonar: send a sound pulse and time the echo. We chose eight after trying different layouts. We also set the ring's height so it could see both low and high obstacles. Sonar leaves blind spots between the beams, so front and rear bumpers stopped the robot instantly if it touched something.

### A control system split across three boards

![Workflow from joystick and sonar input through reactive navigation and the control node to the Arduino boards, motors, encoders and gyroscope, and the odometry node](post_08/student-robot-control-portrait.svg "The high-level decisions run as ROS nodes on a laptop. Three Arduino boards handle the time-critical work of reading sensors and pulsing the motors.")

Reading eight sonars, two encoders, and a gyroscope while also pulsing two stepper motors was too much for one microcontroller. We split the work across three Arduino boards. One read the sonar ring and bumpers. One read the encoders and gyroscope, talked to the laptop, and set motor direction and timing. A third generated the step pulses that turn the motors.

On the laptop, the logic ran as ROS nodes, small programs that pass messages to each other. A joystick node turned the operator's commands into wheel speeds. A reactive navigation node, built on the sonar readings, acted as a safety filter. It only let commands through in directions that were free, so the operator couldn't drive the robot into a wall. When the path ahead was blocked, the robot tried turning right, then left, then turning around.

### Measuring how well the robot knew where it was

The odometry node combined the wheel encoders with a gyroscope, which measures turning directly and corrects the heading when the wheels slip. To test it, we drove the robot along a straight line and around a closed square, three times each, and measured how far it ended from where it thought it was.

![The robot driving around a square taped on the floor during the odometry test](post_08/student-robot-odometry-test.webp "The closed-trajectory test. The robot drives around the taped square, and the gap between where it stops and where it thinks it is shows how much error has built up.")

On the straight line, the robot drifted about 14 cm sideways and 3 cm forward on average, an error of about 8% and 2%. Around the square, the errors added up at every corner, reaching about 48 cm and 54 cm, or 27% and 30%. That is typical for odometry alone, and it showed why a robot needs another way to correct itself, such as a camera or a map.

### Adding a map

That was the next step. In the final round of tests, the robot built maps of the rooms it drove through, combining its position estimate with what its sensors saw.

{{< project-video src="post_08/student-robot-mapping.mp4" poster="post_08/student-robot-mapping-poster.webp" caption="Map building on the student robot. On the left, the map fills in as the robot moves through the lab; on the right is the robot's own camera view." >}}

Other results: the robot responded to the joystick with no noticeable delay, and it ran for about seven hours on a charge without a load.

## Part 2: the motion software for an industrial AMR

Years later, at work, I joined a team developing an AMR for indoor use. My role was the control software that makes the robot move. The rest of the team built the mechanical and electrical hardware. I worked on the project for about a year.

### Driving the wheels over EtherCAT

The AMR's wheel motors were driven by industrial motor drives connected over EtherCAT, a fast industrial network that sends commands to every drive and reads their feedback in a fixed, repeating cycle. I wrote the interface between the robot's software and those drives. It turns a requested speed and turning rate into wheel commands, and reads back each wheel's actual motion.

### Teleoperation and odometry

On top of that interface, I built joystick teleoperation for driving the robot during development and demos. I also built the odometry that estimates the robot's position from the wheel feedback. These were the same two building blocks as on my student robot, now on industrial drives.

{{< project-video src="post_08/amr-prototype-teleop.mp4" poster="post_08/amr-prototype-teleop-poster.webp" caption="An early AMR prototype on the lab floor, driven by joystick." >}}

### Testing on slopes and in a demo space

We tested the prototypes on a ramp to check that the drives and control software handled climbing and descending smoothly. The finished robot, in its white enclosure, was then shown in demonstrations. We didn't take formal measurements of the AMR's performance; the testing was through these demonstrations.

{{< project-video src="post_08/amr-ramp-test.mp4" poster="post_08/amr-ramp-test-poster.webp" caption="Prototypes from the AMR project driving up a test ramp in the lab." >}}

{{< project-video src="post_08/amr-demo-space.mp4" poster="post_08/amr-demo-space-poster.webp" caption="The finished AMR, in its white enclosure, during a demonstration with a hospital bed." >}}

## My contribution

On the student robot, a classmate and I did the design and build together: motor sizing, the sonar ring and bumpers, the three-board electronics, and the ROS nodes for teleoperation, reactive navigation, and odometry. We also ran the tests together.

On the industrial AMR, I built the motion-control software: the EtherCAT drive interface, the joystick teleoperation, and the odometry. The mechanical and electrical design was the rest of the team's work.

## Why it matters

The two robots, years apart, show the same foundations at two scales. Building the first one from nothing taught me how mechanics, electronics, and software depend on each other, and how quickly odometry errors grow without correction. On the industrial robot, I applied those lessons with professional tools: industrial drives, a real-time network, and a machine built to work in real buildings.
