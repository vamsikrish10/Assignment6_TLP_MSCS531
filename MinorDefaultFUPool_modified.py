from m5.objects import *
# Modified FU pool for Assignment 6
FloatSimdFU_variants = [
    FUDesc(OpClass.FP, opLat=1, issueLat=6, count=2),
    FUDesc(OpClass.FP, opLat=2, issueLat=5, count=2),
    FUDesc(OpClass.FP, opLat=3, issueLat=4, count=2),
    FUDesc(OpClass.FP, opLat=4, issueLat=3, count=2),
    FUDesc(OpClass.FP, opLat=5, issueLat=2, count=2),
    FUDesc(OpClass.FP, opLat=6, issueLat=1, count=2),
]
