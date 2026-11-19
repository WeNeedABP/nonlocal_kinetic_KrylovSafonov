# The compatible velocity-jump gap can vanish across large spatial contact gaps

Date: 2026-11-18 UTC. Author: `/root`.
Identifier: **PZG31**, version 1.
Status: exact auxiliary calibration. The fields fail the original
off-contact source inequality, so this is NOT a native or target
counterexample.

Sources read completely: CML31 v1,
`communication_complementary_maxwell_contact_ledger_obstruction.md`,
blob `4d3f1b3d2852b2e2ba07cfad265f07edfae3f859`; PJL31 v1,
`alternative_compatible_proximal_stable_center_lift.md`, blob
`c7da0f088d80487d78b0c9a22d7ed1aefdfc5998`.

PJL's positive gap pays the discrepancy between a same-penalty
velocity receiver and the new minimum. It is useful to check exactly
whether that gap alone controls GPU's noncontact spatial defect.
The answer is negative, even for complementary smooth fields and a
common actual kinetic center law. The missing off-contact PDE
hypothesis remains essential to any stronger native comparison.

## 1. Eliminate the actual velocity minimization exactly

In dimension one let `F(y)=sin^2(pi y/2)`, `F_0=F`, `F_1=1-F`,
and `h_i(t,y,v)=M F_i(y)`, with M>=1. Fix b,delta>0 and a fixed
focus time T_*. Put s=t-T_* and

    Q_t(x,c;y,v)=[x-y-s(c-v)]^2/(2delta)+b(c-v)^2,
    delta_s=delta+s^2/(2b).

For each y, minimization over the TRUE receiving velocity gives

    v=c-s(x-y)/(2b delta_s),
    min_v Q_t(x,c;y,v)=(x-y)^2/(2delta_s).

Consequently the exact joint envelope is

    U_i(t,x,c)=inf_y [M F_i(y)+(x-y)^2/(2delta_s)].       (PZG1)

It is independent of c. Every genuine spatial minimizer Y_i has

    V_i=c-s(x-Y_i)/(2b delta_s),
    M F_i'(Y_i)=(x-Y_i)/delta_s,
    0<=U_i<=1/(2delta_s),   |x-Y_i|<=1.                 (PZG2)

These formulas hold at every global minimizer, including either
endpoint of a Maxwell tie. On any fixed compact time interval,
delta_s is bounded above and below by positive constants. The CML
stationarity argument therefore gives, uniformly on that interval,

    dist(Y_0,2Z)+dist(Y_1,1+2Z)<=C/M.                  (PZG3)

The two actual spatial contact images remain disjoint for large M.
Their completed monotone images still contain order-one spatial
gaps. On the middle of a gap the original own field is of order M,
whereas its quadratic contact value is bounded independently of M.

## 2. Every full velocity-mark minimization gap is exactly zero

At a center jump c to c+w, the same y remains a global minimizer in
(PZG1); the corresponding actual velocity is V_i+w. Therefore the
PJL same-penalty candidate is itself an actual global minimizer at
the new center. For EVERY real w,

    G_w=h_i(Y_i,V_i+w)+Q_t(x,c;Y_i,V_i)-U_i(t,x,c+w)
       =0.                                            (PZG4)

This does not just give a small full stable integral: the integrand
vanishes pointwise, including all small and large marks. Also
`delta_w^2 U_i=delta_w^2 h_i=0` in the velocity direction. The
original velocity-curvature reserve, a CPB selector margin on the
center envelope, and every positive weighting of these particular
jump gaps all vanish for this calibration.

Thus there is no purely algebraic estimate of the positive
noncontact spatial receiving defect by this velocity-jump gap
reserve, even when the underlying fields are complementary.
An estimate using the original full PDE on noncontacts is not
excluded by this example.

## 3. The actual center law and the exact source limitation

Choose the SAME constant increment-even stable row for both center
populations, with `X'=C`, and any smooth initial velocity law with a
finite p moment for some p<sigma. This is an ordinary genuine
kinetic stable law. No Gaussian fan identities are assigned to it.
On its compact velocity gate, (PZG2) bounds the actual selected
material source uniformly in M:

    H_i=V_i M F_i'(Y_i)
       =[c-s(x-Y_i)/(2b delta_s)](x-Y_i)/delta_s.        (PZG5)

The selected heights are uniformly bounded by `1/(2delta)` and
the full jump-gap ledger is zero. At smooth unique contacts,

    partial_t U_i= -s (partial_x U_i)^2/(2b),
    (partial_t+c partial_x)U_i=H_i,                    (PZG6)

which directly checks the PJL material identity. These are ordinary
branch identities; no source is assigned to an intermediate point
of a completed spatial contact gap.

The fixed-parameter constants in these contact bounds depend on
delta,b and the compact center gate. In particular they are NOT a
uniform source bound as delta tends to zero. Globally (PZG5) grows
linearly with |c|. No unbounded-velocity absolute moment beyond its
stated finite range is inferred.

Most decisively, at a generic physical phase the ORIGINAL field has

    (T+L_k)h_i(t,y,v)=M v F_i'(y).                     (PZG7)

It violates a fixed full-phase upper source bound on any compact
containing a point with v F_i'(y)>0. The common center law, the
contact bounds, and the vanishing gap do not repair this defect.
STP31 quantifies why an o(M) uniform value-amplitude correction
cannot repair it over a fixed time strip.

## 4. Exact consequence for the continuation

PJL supplies genuine full-row source inheritance when the original
source premise holds, and its gap may pay actual receiving records.
PZG only rules out treating that gap as an algebraic substitute for
the true noncontact spatial receiving height. Even common center
noise does not make the two actual minimizing-position images
intersect in this auxiliary calibration.

The next useful comparison must exploit the original off-contact
equation, or propagate genuine receiving records with their actual
time lag and source costs. It cannot conclude solely from a common
center law, bounded fixed-parameter contact height/work, and the
PJL velocity-gap reserve. The unrestricted target remains open.
