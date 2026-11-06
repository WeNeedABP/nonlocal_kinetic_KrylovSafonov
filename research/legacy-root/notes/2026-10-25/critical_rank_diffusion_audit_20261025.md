# Whole review of the logarithmic critical-rank diffusion probe

Date: 2026-10-25. Reviewer: `/root/kinetic_abp`.

Reviewed source: `critical_rank_diffusion_probe_20261025.md`, frozen blob
`261545e62674ce8d77a688c9b4dd83490fad67da`, complete CRD1–CRD4.
Verdict: **NO_GAP_FOUND in the stated auxiliary diffusion calculation.**
This is a separate mathematical reconstruction, not formal verification.
The reviewer has worked on other kinetic contact and transport probes in
this project and received the author's request; the reviewer did not author
the source calculation. The exploratory numerical table was not independently
recomputed and is not needed for the reviewed rigorous conclusion.

## Reconstruction

On D>0, differentiating z=A D^(-1/3) gives

    A F_D=D^(-2/3)[z-z^2 h'/3],
    a F_AA=D^(-2/3) a h''.

On D<0, put R=-D and z=-A R^(-1/3). Then z_D=z/(3R),
A=-zR^(1/3), and the same displayed angular expression follows. At
A>0 the right and left traces are 3log A+C_+ and 3log A+C_-;
at A<0 these constants exchange. Multiplication of the jump by A
therefore gives exactly J|A| delta_0(D), with the sign in CRD1.2.

For N=z^2u/3-z, the equality min_a a u'=N selects u'=N/lambda
when N>=0 and u'=N when N<0. On z>0, the stated integrating-factor
solution has derivative z^2u/3-z. The strict bound u<3/z follows by
writing the integrand t exp(-t^3/9) as (3/t) times the derivative
of -exp(-t^3/9), then using 3/t<3/z in its positive tail integral.
Thus the branch choice is consistent on the entire positive half-line.

For y=-z, v(y)=u(-y), the initial negative-side numerator is positive,
so the first branch is v'=-(y^2v/3+y)/lambda. Its integrating factor
is exactly exp(y^3/(9lambda)). With w=v+3/y, at any zero of w the
ODE part of v' vanishes and w'=-3/y^2<0. A zero is therefore a strict
downcrossing and cannot be followed by an upcrossing. The asymptotic
v=-3/y-9lambda/y^4+O(y^-7) for the continued first branch supplies
existence of the crossing. The subsequent coefficient-one formula has
the stated initial value -3/y_* and solves the stated equation directly.

Under y=lambda^(1/3)t and v=lambda^(-1/3)V, all powers of lambda
cancel from the first-branch differential equation. Its remaining
initial value is lambda^(1/3)u_0. The limit function V+3/t is positive
near zero, negative at a finite point by its large-t expansion, and has
strict negative derivative -3/t^2 at each zero. The first root is thus
unique, finite, positive and stable under the vanishing initial-value
perturbation. In particular y_* is comparable to lambda^(1/3).

Let v_1 be the coefficient-one solution with v_1(0)=0. On y>=y_*,
the difference v-v_1 is C(lambda)exp(-y^3/9), where substitution at
y_* gives exactly the coefficient in CRD3. Its expansion is
C(lambda)=-3/y_*+O(y_*^2). The integral of v over [0,y_*] is bounded
by the scaled formula, while u+v_1 has an integrable O(y^-4) tail.
Consequently its bounded contributions cannot offset

    C(lambda) int_(y_*)^infinity exp(-y^3/9)dy,

which tends to negative infinity. This proves CRD3.1 without the
numerical table or a numerical root location.

Finally the off-interface inequality is equivalent to u'>=G(z,u),
where G is the piecewise-linear right side of CRD2.1. Its slope in u
is at least z^2/3 on both branches. If the difference from the extremal
solution is positive at some z, scalar comparison forces that difference
at every larger right endpoint R to be at least its value at z times
exp(int_z^R t^2/3 dt). The shared u=3/z+O(z^-4) asymptotic forbids
this. Hence u<=u_extremal. Integrating on [-R,R] and passing to the
existing logarithmic tail constants yields J<=J(lambda), as claimed.

## Scope retained

The model is the local diffusion order sigma=2 and is outside the
target. The proof rules out a positive crossing coefficient only within
the explicitly specified scale-homogeneous logarithmic angular barrier
class with the given tail normalization and uniform off-interface sign.
It does not prove failure of a critical trace estimate, make a nonlocal
limiting argument, or refute the target Hölder estimate. No repair to
the frozen source was required.
