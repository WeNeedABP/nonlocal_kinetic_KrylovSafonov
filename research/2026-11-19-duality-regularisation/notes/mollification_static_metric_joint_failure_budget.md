# Joint height/flip payment for the static-metric retention gate

Date: 19 November 2026 UTC. Author: `/root/kinetic_mollification`.
Status: small exact sharpening of an already audited conditional gate.
The frozen static-metric v2 is preserved unchanged.

Input read completely:
`mollification_static_metric_one_sided_retention.md`, v2
`a58053936244ec28ab656f8e226518220c6d3d8b`, with independent audits
`600dde34da6cbd76dd0e8e7f96c37d2f62f762f3` and
`ea8697baa49d5d180b975903cc1c95937494e915`.
The possible improvement was identified independently by
`/root/regularisation_challenge` and `/root`.

Use exactly that note's one actual union-envelope law, cap F, native
low-strip separation, full original gap G_w, common terminal component,
and the WHOLE-reserve estimate B17a. No source or law is changed.
Let theta be the first height exit `U>=h` or T, with the literal
post-jump value retained. Write E_H for the height-exit event and N
for the number of low-to-low colour flips at actual jumps up to theta.
There is no continuous colour change while the output stays strictly
inside the separated low strip. A jump whose receiver is high is
already counted by E_H and need not be counted in N.

The one joint source budget is

    E F(theta,Z_theta)+E int_0^theta R(t,Z_t)dt <= B_*.

At a height exit F(theta)>=h, because the cap was chosen above h.
For each actual low-to-low flip the original gap obeys G_w>=gamma.
The predictable compensation formula, the upper row q<=u and the
retained `R_gap>=lambda int G_w nu` therefore imply

    h P(E_H)+(lambda gamma/u)E N <= B_*.

In particular

    P(E_H union {N>=1})
      <= P(E_H)+P(N>=1)
      <= B_* max(1/h,u/(lambda gamma)).             (J1)

This does not spend the reserve twice: the two weighted failures are
bounded by the two different nonnegative summands of the same source
budget before taking their maximum coefficient. Overlap of the two
events is harmless because only an upper bound on their union is used.

Apply J1 separately at the two own zero entrances. If the same union
law has common terminal mass omega and the two terminal low-colour sets
are disjoint, the sufficient contradiction condition improves B19 to

    2 B_* max(1/h,u/(lambda gamma)) < omega,
    omega >= exp(-A_prop) beta_0(T).                (J2)

All original fields, caps, true stopping conventions and native limits
are exactly those of v2. This is only a coefficient improvement of its
conditional gate. The later own-row open-ball gate does not require
colour flips at all, but retains its own unresolved comparison
`ST<h p(T,delta,R)`. Neither comparison is proved strict here.
