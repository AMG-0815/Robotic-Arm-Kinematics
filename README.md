# Robotic Arm Kinematics

Simulation of a robotic arm implementing Forward Kinematics (FK) 
and Inverse Kinematics (IK) from scratch in Python.

## What is FK?
Given joint angles → compute where the tip ends up.
Formula: 
x = L1·cos(θ1) + L2·cos(θ1+θ2)
y = L1·sin(θ1) + L2·sin(θ1+θ2)

## What is IK?
Given a target position → compute the joint angles needed to reach it.

## Tech stack
- Python 3.9
- numpy
- matplotlib

## Progress
- [x] Day 1: Math foundation
- [x] Day 2: FK implementation + visualization
- [ ] Day 3: 3D FK
- [ ] Day 4: Analytical IK
- [ ] Day 5: Jacobian IK
- [ ] Day 6: Interactive demo
