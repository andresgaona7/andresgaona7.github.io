---
title: One Motion API for EtherCAT Drives from Many Vendors
subtitle: Taking over a network configuration tool, adding PP and CSP modes to the driver, and connecting it all to the MCCL motion library
date: 2026-01-27T17:24:41+08:00
weight: 10
author: Andrés Gaona
featuredImage: post_11/cover.webp
categories:
  - Motion control
  - Industrial automation
tags:
  - EtherCAT
  - MCCL
  - C++
  - RTX64
  - CiA 402
  - ESI and ENI
facts:
  - label: Role
    value: Took over the network configuration tool and added PP and CSP modes to the EtherCAT driver
  - label: Team
    value: Five people on the MCCL library, two on the configuration tool
  - label: Period
    value: 2021 – 2022
  - label: Stack
    value: C++, EtherCAT, CiA 402, RTX64, EC-Master
  - label: Status
    value: Several internal releases, used in customer device bring-up
  - label: Key result
    value: One motion API across more than 100 devices from many vendors
  - label: Code
    value: cia402-drive-control on GitHub
    url: https://github.com/andresgaona7/cia402-drive-control
    note: Public rewrite (2026). The original code is ITRI-internal.
draft: false
---

Industrial machines often mix servo drives and I/O modules from different brands on one EtherCAT network. I worked on the software that lets them all be configured and moved the same way. I took over a tool that turns each vendor's device file into a network configuration, added profile position (PP) and cyclic synchronous position (CSP) modes to the EtherCAT driver, and connected both to the MCCL motion library. I also helped customers bring up their own devices.

<!--more-->

## Many brands, one cable

EtherCAT is a fieldbus: one Ethernet cable runs from the controller through every drive and I/O module in a machine. A single frame travels down the line like a train, and each device drops off its data and picks up new commands as the frame passes, every millisecond or faster. That speed is what lets several motors move in sync.

The catch is that every device has to be described exactly. Each vendor ships an **ESI** file, an XML datasheet that lists what the device can send and receive. Before the network can start, the controller needs an **ENI** file, a timetable for the whole train: which device sits where, which values travel in each cycle, and how the clocks are synchronized. Vendors provide desktop tools to build the ENI, but they're per-vendor and manual. A customer with drives from three brands would face three sets of differences.

The team's goal was to hide those differences. A customer should plug in their devices, generate the configuration automatically, and command motion through one API.

## How the stack is built

![Seven layers of the motion stack, from customer programs through MCCL, EcDriver, the Preset Tool SDK, EC-Master and the network card down to the drives](post_11/motion-stack-portrait.svg "The layers of the motion stack. Everything in the shaded area runs on the RTX64 real-time core. The driver and the Preset Tool are the parts I worked on most. EC-Master is a commercial product.")

Each layer has one job. Applications only talk to MCCL. MCCL turns paths into positions for each axis, and the driver turns those into commands each drive understands. EC-Master moves the data over the cable every cycle, using the network file the Preset Tool built at startup.

The stack ran on Windows with RTX64, which gives part of the PC a hard real-time core. The driver, EC-Master and the network card driver ran there in C++, so the motion cycle wasn't delayed by whatever else Windows was doing.

## The pipeline from device file to motion

![Six steps from loading vendor device files to commanding PP or CSP motion through MCCL](post_11/preset-to-motion-portrait.svg "The Preset Tool turns device files into a network file. EC-Master and the driver bring the network up, and MCCL gives applications one motion API.")

## Taking over the Preset Tool

The Preset Tool already existed when I joined the project. Its original version supported drives from four brands. A colleague handed it over to me in mid-2021, and I continued its development from version 2.2.

The tool works in a few steps. It loads every ESI file in a folder, scans the bus, and reads each connected device's vendor ID and product code to find its matching ESI. Then it asks which data to exchange and how often, and writes the ENI.

The tool can also be called as a C++ library, so the motion software can generate the ENI on its own at startup. Over time, the project collected ESI files from more than 30 manufacturers to test against.

## Learning the network file byte by byte

To generate an ENI that the master would accept, I had to understand what each section meant, not just copy a working example. I worked through how commands are packed into the EtherCAT frame, how each device's data is mapped to an address, and when a device needs separate read and write commands instead of a combined one.

![Layout of an EtherCAT frame: Ethernet header, EtherCAT header, datagrams and checksum, with one datagram split into header, per-device data slots and working counter](post_11/ethercat-frame-portrait.svg "What travels on the cable. One standard Ethernet frame carries datagrams, and each datagram carries a slot for every device plus a working counter. The ENI decides where every slot sits.")

The hardest case was mixed timing. A real machine may run one group of devices every 1 ms and another every 2 ms. I tested a two-drive setup like that against an ENI made with a commercial configuration tool. My generated file matched 83% of the reference, and most of the difference was in the process image, the section that maps each device's data. On the bus, the network still reached its operational state, but the master reported a working-counter error on one read command, and the drives' clocks drifted apart.

![Timeline of two tasks: task 1 exchanges data with drive 1 every millisecond, task 2 with drive 2 every two milliseconds](post_11/mixed-cycle-times-portrait.svg "The mixed-timing test. Both rhythms have to fit in one network file, each with its own place in the process image.")

From that comparison, I proposed letting the configuration file assign devices to separate tasks, each with its own cycle time.

## A device that is neither a drive nor an I/O module

Customers kept finding devices the tool hadn't seen before. One was an EtherCAT junction, a box that splits the network into branches. The tool decided each device's type by reading its profile number from the ESI file: 402 means a servo drive, anything else an I/O module.

The junction's ESI had no profile section and no data objects, so the tool forced it into one of the two types and produced an ENI that didn't work. My report traced the problem to that assumption and proposed adding a third device type for devices like it.

![Four cards: servo drive with profile 402, I/O module with another profile number, junction with no profile, and the proposed third device type](post_11/device-types-portrait.svg "How the tool sorted devices, and where the junction fell through.")

## Two ways to command a move

Once the network is running, the driver has to tell each drive how to move. Drives that follow the standard CiA 402 profile offer several modes. I added two of them to the driver:

- **Profile position (PP):** the controller sends a target, speed and acceleration, and the drive plans the move itself.
- **Cyclic synchronous position (CSP):** the controller sends a new position every cycle, and the drive follows it. This is how several axes trace a line or an arc together.

Both modes need the drive's state machine handled carefully: switching on, enabling, clearing faults, and changing modes in the right order. A drive that's in the wrong state just ignores commands. I wrote that handling into the driver so the same calls work on drives from different vendors.

## Connecting to MCCL

MCCL is the team's motion library, which I helped maintain but didn't write. It turns high-level commands such as lines, arcs, helixes, blended paths, speed override and homing into the stream of positions each axis needs. I connected it to the new EtherCAT driver, so applications written for MCCL could run on EtherCAT drives. Test programs for the driver and for MCCL checked each layer separately. The integrated stack went through several internal releases between October 2021 and January 2022.

## Supporting customers

Much of the work happened when customers connected their own hardware. I helped customer integration teams and an overseas hardware partner bring up their devices. That usually meant reading their ESI files, finding why a generated ENI didn't match the device, and fixing the tool or the driver. Each new device became another test case.

## Engineering notes

- **Cycle times:** 1 ms and 2 ms, including a mixed-rate network checked against a commercial tool's configuration.
- **Real-time side:** The driver, EC-Master and the network card driver run in C++ on the RTX64 real-time core.
- **Drive modes:** CiA 402 profile position (PP) and cyclic synchronous position (CSP), with the drive state machine handled in the driver.
- **Configuration:** The ENI is generated from vendor ESI files, from the tool or as a C++ library call at startup.
- **Device coverage:** More than 100 devices brought up, with ESI files from over 30 manufacturers to test against.

## What I contributed

I took over the Preset Tool and continued its development, including the ENI comparison work and support for devices that didn't fit its assumptions. I added PP and CSP modes to the EtherCAT driver, connected the driver and the Preset Tool to MCCL, and supported customers and a partner during device bring-up. I also helped maintain MCCL. EC-Master is a commercial EtherCAT master. The first version of the Preset Tool existed before I joined, and MCCL was developed by others in the team.

## What it taught me

The difficult part of multi-vendor motion control isn't the motion math. It's that every device describes itself a little differently, and a small mistake in a configuration file becomes a drive that silently ignores commands. The work was mostly careful comparison: generated file against reference, log against expectation, one vendor's ESI against another's.

The archive doesn't include formal measurements of setup time, so I don't claim numbers for it here. What it does show is the pattern I'd use again: automate the configuration, test against a trusted reference, and treat every unusual device as a test case.
