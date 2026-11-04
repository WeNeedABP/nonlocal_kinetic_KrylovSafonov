# Natural-scale paired contacts and the paid far-barrier cancellation

Date: 2026-11-04. Author: `/root/core_challenge`, following a natural-scale
center suggestion by `/root`.
Status: exact derivative calculation and obstruction to one specific
far-confinement repair. This is not an obstruction to all contact proofs.

The native positivity construction is in
`challenge_native_positive_log_reduction.md` (NPL). Earlier fixed-center
receiving calculations are in LVR and CLO under `../2026-11-01-window/`.
The present note neither changes their source signs nor drops their
kinetic inflow face.

## 1. Exact natural-scale radial derivative

Write p=1+sigma and a=1/p. For two spatial points set

`Y=x0-x1`, `R=|Y|>0`, `e=Y/R`, `u_i=v_i/R^a`.

Choose a signed constant A and put

`q0=u0-A e`, `q1=u1+A e`, `Q=q0-q1`,

`E=|q0|^2+|q1|^2`, `W=u0-u1=2A e+Q`.

Positive A gives outward centers; negative A gives inward centers.
Under the paired transport operator with velocities held fixed,

`T_pair R=R^a W_parallel`,

`T_pair e=R^(a-1) W_perp`,

`T_pair u_i=-a R^(a-1) W_parallel u_i`.

Taking the derivative of E gives the exact identity

`T_pair E=-2 R^(a-1)
    [a W_parallel(E+A Q_parallel)+A |W_perp|^2]`.       (NSC1)

In particular, for the penalty

`P=B E+C log R`,

`T_pair P=R^(-sigma/p)
    [C W_parallel
     -2B{W_parallel(E+A Q_parallel)/p+A|W_perp|^2}]`.  (NSC2)

The velocity Hessian of B E is a constant multiple of
`B R^(-2/p)`. The ordinary logarithmic receiving estimate consequently
has velocity cost of order

`B^(sigma/2) R^(-sigma/p)`.                          (NSC3)

Thus the natural center scale removes the previous mismatch between
an inverse-distance transport term and a scale-independent receiving
cost. All displayed terms have the same radial homogeneity. This is
an algebraic improvement, not a guarantee that a global admissible
interior contact exists.

For outward A>0 and C>0, the leading term at q0=q1=0 is
`2AC R^(-sigma/p)`, with the sign useful in the forward logarithmic
upper collision inequality. But `C log R` tends to minus infinity at
the meeting face R=0. The score F0+F1-P is then unconfined there. A
truncation restores a meeting face whose transport orientation still
has to be paid.

For inward centers write A=-A0 and C=-C0 with A0,C0>0. The leading
transport term is again positive, `2A0 C0 R^(-sigma/p)`, and the
penalty tends to plus infinity at the meeting face. Its negative
logarithm at large R now requires far confinement.

## 2. Spatial powers have no velocity integrability ceiling

It is legitimate to try

`Phi_M(x,v)=(1+|x|^2)^(M/2)+(1+|v|^2)^(beta/2)`,

where M is arbitrarily large and `0<beta<min(1,sigma)`. The velocity
generator annihilates the first term; its stable integrability only
restricts beta. This avoids falsely imposing M<sigma.

It does not make the transport of this barrier free. Consider the
far paired geometry

`x0=(R/2)e`, `x1=-(R/2)e`,

`v0=-A0 R^a e`, `v1=+A0 R^a e`, `R -> infinity`.

Assume `M>a beta`. Then the spatial term dominates Phi_M, and on each
branch

`T log Phi_M=-2M A0 R^(-sigma/p)+o(R^(-sigma/p))`.     (NSC4)

The velocity generator is lower order relative to this scale. Indeed
the absolute paired stable integral of the velocity power is bounded
by `C(1+|v|)^(beta-sigma)`: split its marks at |v|/2, use its decaying
Hessian below that scale and its beta growth above it. Division by
Phi_M shows

`|L_k Phi_M|/Phi_M
     <=C R^(a(beta-sigma)-M)=o(R^(-sigma/p))`.        (NSC5)

These statements hold uniformly over increment-even comparable rows.

## 3. Coercivity and source domination require opposite inequalities

Use the ordinary forward convention

`T u-L_k u=h`, `F=-log u`.

Its exact logarithmic identity contains the source as `-h/u`. Where
the added positive barrier dominates u, NSC4--5 therefore contribute
the adverse source

`-h/u=2M A0 R^(-sigma/p)+o(R^(-sigma/p))`

on EACH branch. The pair pays
`4M A0 R^(-sigma/p)+o(R^(-sigma/p))`.

Suppose both positive fields at infinity are dominated by a positive
multiple of this same Phi_M, as happens when such a barrier is added
to lower-growth native profiles. Their two logarithms have asymptotic
sum `-2M log R+O(1)`. At the inward centers the velocity penalty
vanishes, so the score for `P=B E-C0 log R` behaves as

`F0+F1-P=(C0-2M)log R+O(1)`.                         (NSC6)

Strict far coercivity by these powers requires

`C0<2M`.                                             (NSC7)

On the other hand, the good leading penalty transport is
`2A0 C0 R^(-sigma/p)`. To dominate even the leading barrier source,
before paying the nonnegative receiving allowance NSC3, one would
need

`2A0 C0>4M A0`, that is `C0>2M`.                      (NSC8)

The equality case cancels exactly at leading order and supplies no
strict far confinement. Thus increasing the spatial growth M cannot
repair the inward logarithmic ansatz while treating its source as
harmless. The two necessary parameter inequalities point in opposite
directions. An additional global time-exponential source bound does
not remove this conflict; it adds another cost.

## 4. Precise continuation point

The natural-scale identity is valid and may be useful in a localized
or multiscale contact argument with a separately paid boundary. The
specific combination of an inward negative logarithm and a positive
polynomial spatial confinement does not furnish that payment. Reusing
it requires a new source cancellation or a different contact geometry,
not another free choice of the same constants.

No exact target counterexample, native signed-core bound, or complete
contact-set theorem follows from this calculation.
