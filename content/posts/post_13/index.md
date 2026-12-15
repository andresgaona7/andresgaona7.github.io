---
title: Turning G-code into Motion on an EtherCAT Controller
subtitle: A G-code interpreter, 3D path preview, and machine HMI built from scratch
date: 2026-12-14T12:00:00+08:00
weight: 75
author: Andrés Gaona
featuredImage: post_13/cover-authentic.webp
categories:
  - Motion control
  - Software
tags:
  - G-code
  - CNC
  - EtherCAT
  - HMI
  - C#
  - Motion control
facts:
  - label: Role
    value: "Built the interpreter, 3D preview, motion connection and operator screen"
  - label: Team
    value: "Solo"
  - label: Duration
    value: "About nine months"
  - label: Stack
    value: "C#, EtherCAT motion library"
  - label: Status
    value: "Working prototype on a three-axis stage"
  - label: Key result
    value: "Runs standard G-code, including tool radius compensation, on an EtherCAT controller"
  - label: Code
    value: gcode-interpreter on GitHub
    url: https://github.com/andresgaona7/gcode-interpreter
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

I built a G-code interpreter and operator interface that let an EtherCAT motion controller run standard CNC programs. It reads a program, checks it, draws the toolpath in 3D, and then drives a three-axis stage while showing position, speed, and alarms. I built all of it myself over about nine months, as a working prototype for an in-house motion-control product line.

<!--more-->

## The problem in plain language

A motion controller can move motors very precisely, but someone has to tell it where to go. On CNC machines, that instruction comes as G-code, a plain-text language that has been the standard for decades. A line such as `G01 X30` means "move in a straight line to X = 30".

The motion controller I worked with had a programming library, but no way to run G-code. Anyone who wanted to use it for a CNC-style machine had to write their own software first. The goal was to show that the controller could take an ordinary G-code program and run it, with the kind of screen an operator expects.

## What is a G-code interpreter?

An interpreter is a translator between the program and the machine. It reads the program line by line and works out what each line actually means for the motors.

That is harder than it sounds, because G-code has memory. A line like `G01 X25` doesn't say whether 25 is in millimetres or inches, whether it's an absolute position or a distance from the current one, or which plane an arc lies in. Earlier lines set those modes, and they stay active until another line changes them. The interpreter has to track all of that, so each move means what the programmer intended.

## How it works

![Workflow from reading a G-code file to parsing, state tracking, geometry, 3D preview, and motion over EtherCAT](post_13/gcode-pipeline-portrait.svg "Every program goes through the same steps. The 3D preview comes before any motion, so a wrong program shows up on screen instead of on the machine.")

The interpreter handles the commands a basic three-axis machine needs:

- **Motion:** rapid moves, straight lines, clockwise and counter-clockwise arcs, and pauses (G00 to G04).
- **Modes:** working plane, millimetres or inches, absolute or relative coordinates, feed rate mode, and work offsets.
- **Tool handling:** tool changes, tool length offsets, and tool radius compensation.
- **Machine functions:** spindle direction and stop, coolant, and program stop and end (M codes).

### The main technical challenge

The hardest part was tool radius compensation (G41 and G42). A program usually describes the shape of the finished part. The cutting tool has a real width, though, so its center has to run offset to one side of that shape by exactly its radius. Otherwise the part comes out too small or too large.

Offsetting one line is easy. The difficulty is where segments meet. When two offset lines, or a line and an arc, are shifted outward, they no longer touch: they either overlap or leave a gap. The interpreter has to calculate where the offset segments intersect and trim them there, so the tool follows one continuous path. I wrote the geometry for line-to-line and line-to-arc intersections, and checked the results by drawing the original and compensated paths together in a 3D viewer.

## The operator interface

![The HMI showing the G-code program, a 3D toolpath preview, machine coordinates, spindle and feed controls, and status indicators](post_13/hmi.webp "The HMI during a run. The program is on the left, with the active line highlighted, and the 3D toolpath on the right. Below them are position, spindle and feed overrides, a message log, and machine status lights.")

The interface brings together what an operator needs to run a job:

- **Program panel:** open a file, see the active line highlighted as it runs, or type a single command in the MDI box.
- **3D preview:** the full toolpath before the machine moves, with the current position marked.
- **Controls:** run, pause, and stop, plus homing and setting a zero point on each axis.
- **Overrides:** feed rate and spindle speed adjustments during a run.
- **Status:** emergency stop, soft and hard limits, run and idle states, and a log of events.

## Running a real program

For the demonstration, I ran a short program that traces the outline of an "S" with straight lines and arcs. The screen and the stage were recorded side by side.

{{< project-video src="post_13/gcode-run.mp4" poster="post_13/video-poster.webp" caption="The same program on screen and on the machine. As the HMI steps through the G-code and updates the coordinates, the three-axis stage follows the path." >}}

This was a working prototype, not a released product. I tested it with programs like this one on a three-axis stage, but did not formally benchmark path accuracy against a commercial CNC controller.

## How I built it

The work took about nine months, from the first interpreter code to the finished demonstration.

**Interpreter and path viewer first.** I wrote the interpreter in C#, along with a simple 3D viewer that drew each parsed program. Building the viewer early meant I could see whether arcs, offsets, and compensation came out right before connecting any hardware.

**Motion through EtherCAT.** The interpreter's lines and arcs were sent to the company's EtherCAT motion library, which drove the three axes in real time. That kept the interpreter independent of the motor timing.

**HMI last.** With the interpreter and motion connection working, I built the operator interface around them. I added the controls, overrides, alarms, and status indicators an operator would expect from a CNC machine.

## My contribution

I built the whole project on my own: the G-code interpreter, including state tracking and tool compensation, the 3D path preview, the connection to the EtherCAT motion library, and the operator interface. The motion controller and its library already existed. My work was what let them run G-code.

## Why it matters

G-code is how most machine shops already describe their work. Giving the motion controller a G-code interpreter meant someone could run existing CNC programs on it without writing new software. Building it also taught me how much of a machine's behavior hides in small modes and offsets. The interpreter is only trustworthy if it gets every one of them right.
