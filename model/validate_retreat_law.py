"""R7 validation (not calibration): does the new, physically-derived knickpoint retreat law
(model/phase2_knickpoint.py) reproduce Canyon Lake Gorge's OWN retreat rate, when evaluated at
Canyon Lake Gorge's own conditions? It was not fit to this number, only to the vertical-incision
K (model/breach.py's calibrate_K, itself fit to Canyon Lake Gorge's INCISION rate). If the two
independently-derived numbers land in the same ballpark, that is real, if modest, support for
reusing one calibration for both processes.

Canyon Lake Gorge, 2002 (Lamb and Fonstad, 2010, as reported): retreated about 1,600 m in 3 days
at a peak discharge of about 2,000 m3/s, cutting a gorge with a headwall/plunge drop on the order
of the ~21 m of incision reported for the event.
"""
import numpy as np
import model.breach as b

RHO, G = 1000.0, 9.81
K_rate, cal = b.calibrate_K()
Q_REAL, W_REAL, FACE_HEIGHT_REAL = 2000.0, 50.0, 21.0     # [M], as used elsewhere in this project
R_REAL_M_PER_DAY = 1600.0 / 3.0

q_face = Q_REAL / W_REAL
h_weir_face = b.critical_depth(q_face)
h_face = min(h_weir_face, FACE_HEIGHT_REAL)
tau_face = RHO * G * h_face * 1.0
R_predicted = K_rate * max(tau_face - 50.0, 0.0) * 86400.0

print(f"K_rate (from vertical-incision calibration): {K_rate:.3e} m/(Pa.s)")
print(f"At Canyon Lake Gorge conditions: q_face={q_face:.2f} m2/s, h_weir={h_weir_face:.2f} m, "
      f"h_face(capped at {FACE_HEIGHT_REAL} m)={h_face:.2f} m, tau_face={tau_face:.1f} Pa")
print(f"Predicted retreat rate: {R_predicted:.1f} m/day")
print("NOTE (Section 11S): the 533 m/day below is flood length / duration (1,600 m / 3 d), NOT a measured headwall retreat;\n"
      "Lamb & Fonstad 2010 report no undercut, retreating waterfall. Against Niagara (~1 m/yr, a real one) this law is ~10,000x too fast.")
print(f"Length / duration rate: {R_REAL_M_PER_DAY:.1f} m/day")
print(f"Ratio (predicted/real): {R_predicted/R_REAL_M_PER_DAY:.2f}")
