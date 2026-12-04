---
title: "科研计算 GPU 选型"
description: "从算法精度、加速支持、数据与环境复现约束选择科研 GPU。"
date: 2026-12-04
tags: [gpu]
---

科研计算先确认程序中哪些步骤支持 GPU，以及算法对计算精度的要求。消费级 GPU 不应被默认视为适合所有双精度任务。

建议先保存可复现输入，固定软件和依赖版本，再记录运行时间、数值结果、显存与费用。速度比较必须基于相同输入和可接受的数值误差。没有实测时，不宣称某实例更快或更稳定。

- [GROMACS](../entities/gromacs.md)
- [LAMMPS](../entities/lammps.md)
- [nnU-Net](../entities/nnunet.md)
- [GPU 选型方法](gpu-selection.md)

