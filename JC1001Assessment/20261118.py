import math

def areaParallelogram(b,h):
    area=b*h
    return area


def areaTrapezium(b1,b2,a):
    area=(b1+b2)/2*a
    return area


def areaTriangle(b,h):
    area=b*h/2
    return area


def areaCircleD(diameter):
    area=(math.pi/4)*diameter**2
    return area


def volCuboid(l,w,h):
    volume=l*w*h
    return volume


def sAreaCuboid(w,h,l):
    sArea=(w*l+w*h+h*l)*2
    return sArea


def sAreaTriPyr(ba,p,sl):
    sArea=ba+p*sl/2
    return sArea


def volSphere(r):
    volume=4/3*math.pi*r**3
    return volume