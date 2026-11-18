#!/bin/bash
import platform
import sys
import serial

print("GROUND STATION SYSTEM CHECK")
print("_____________________________")

print("python version:",sys.version.split()[0])
print("operating system:",platform.system())
print("machine architecture:",platform.machine())
print("pyserial version:",serial.__version__)

print("______________________________")
print("system check complete")
