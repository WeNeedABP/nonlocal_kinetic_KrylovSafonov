# The scalar coalescing proof permits a common time-dependent base

Date: 3 November 2026. Author: `/root`.
Status: complete companion to OSP; independent reconstruction requested.
Abbreviation: TSB.
Exact OSP source: `root_one_sided_weak_scaling_parabolic_holder.md`,
Git blob `f5ea4f2955ae9186970bf4deb3f6071b56526c0d`.

## TSB1. Statement and the common-base requirement

In OSP replace nu(z) by a jointly Borel density nu_t(z), nonincreasing
in z for each physical time t. Put N_t(r)=integral_r^infinity nu_t(z)dz.
Assume the SAME exponents 0<a0<=a1<1 satisfy

    b^(-a1)<=N_t(br)/N_t(r)<=b^(-a0),
                         r>0, b>=1, every t,          (TSB1)

and that fixed 0<n0<=n1<infinity bound N_t(1) from below and above.
The scalar row is k(t,y,z)nu_t(z), with lambda<=k<=Lambda and
arbitrary Borel state dependence. Every conclusion of OSP holds,
with exactly its exponent OSP5 and constants additionally depending
on n0,n1 in place of N(1). No time modulus of the base is required.

The base may vary with the COMMON physical time. It may not be
replaced by two unrelated state-dependent bases when applying the
same proof. The instantaneous reset and unfavorable-cost estimates
must use the same N_t(delta) for both coordinates.

## TSB2. One deterministic finite proposal measure exists

Monotonicity implies, for every z>0,

    (z/2)nu_t(z)<=integral_(z/2)^z nu_t(u)du<=N_t(z/2).

TSB1 and N_t(1)<=n1 consequently give a deterministic bound

    nu_t(z)<=bar_nu(z)
      :=C n1 [z^(-1-a1)1_(0,1](z)
                            +z^(-1-a0)1_(1,infinity)(z)].       (TSB2)

Its mass above every positive cutoff epsilon is finite. For the
common reset proposal in OSP3, propose from lambda bar_nu(z)
1_(z>=epsilon), and at elapsed time s and current gap delta accept
with probability

    1_[delta,2delta](z) nu_(t-s)(z+delta)/bar_nu(z).

The ratio is at most one: nu_(t-s)(z+delta)<=nu_(t-s)(z)<=bar_nu(z).
For the two residual proposals use Lambda bar_nu(z) above the
cutoff and the corresponding residual density divided by this
proposal density. All acceptance rules are jointly Borel and
nonnegative. The original cutoff marginal generators are exact in
the joint filtration. The same explicit finite recursive construction
therefore works with no time-continuity or process-selection premise.

## TSB3. Every structural estimate is uniform in the physical time

OSP6--7 apply separately to N_t with the identical C0,c0. Hence at
every pre-stop elapsed time,

    A_epsilon |Y_1-Y_0|^beta
       <=-k0 |Y_1-Y_0|^beta N_(t-s)(|Y_1-Y_0|).        (TSB3)

On gaps delta<=B, the right-side magnitude is bounded below by a
fixed positive constant, using N_t(1)>=n0 and TSB1. The bounded
cost argument and the true ambient-exit potential therefore give
exactly the same expected stopping-time and exit bounds.

The individual generator truncation error is bounded by

    Lambda ||partial_y g||_compact
                                   integral_0^epsilon z bar_nu(z)dz,

which tends to zero because a1<1. This bound is uniform in t and
uses only the fixed profile's derivative. The order epsilon->0,
then gap threshold eta->0, is unchanged. Thus the complete spatial
estimate follows without passing to any rough process limit.

For the time estimate, the sum of accepted positive increments is
dominated by the finite positive proposal sum with density
Lambda bar_nu above epsilon. Its small-jump tail has order a1 and
large-jump tail order a0. The exact large/small split in OSP18--19
therefore proves E S_h^beta<=C h^(beta/a1), uniformly in epsilon
and the common initial time. The same source and true-exit ledger
proves the scalar time modulus. This completes the companion proof.

## TSB4. The actual radial family satisfies these premises uniformly

Fix q=1+sigma, 0<sigma<2, and let 0<=r(t)<=r_max<infinity be a
measurable deterministic function. The velocity-mark image

    J_r(w)=(r^2+|w|^2)^q-r^(2q)

has the scalar density and tail

    nu_r(z)=|S^(d-1)|/(2q) (r^(2q)+z)^(1/q-1)
                        [(r^(2q)+z)^(1/q)-r^2]^(-(sigma+2)/2),
    N_r(z)=|S^(d-1)|/sigma
                        [(r^(2q)+z)^(1/q)-r^2]^(-sigma/2).

At r=0 use their literal limiting formulas. The density is decreasing.
For v_r(z)=(r^(2q)+z)^(1/q)-r^2, concavity gives

    b^(1/q)<=v_r(bz)/v_r(z)<=b.

It follows that TSB1 holds with a0=sigma/(2q), a1=sigma/2.
Moreover N_r(1) has positive finite upper and lower bounds on
the fixed compact parameter interval [0,r_max]. Thus nu_(r(t))
meets every TSB hypothesis, irrespective of the speed of change
of r(t).

For a kinetic profile f(t,x,v)=G(t,Y_(r(t))(x,v)),

    Y_r(x,v)=|x|^2+J_r(v),

one has Y_(r(t))(x,0)=|x|^2 and its time derivative there is zero
whenever the composed profile is classical. Sampling the original
equation at v=0 therefore gives the scalar G_t equation with this
common time-dependent base, after retaining the actual exterior
and essential-source interfaces in the application.

TSB's scalar time modulus does NOT bound the time variation of
f by itself, because Y_(r(t)) may change rapidly at v!=0. What is
immediate is a uniform SAME-TIME phase modulus: Y_r is uniformly
Lipschitz on a fixed phase box as r ranges in a compact interval.
Any full kinetic time estimate must additionally use the actual
kinetic equation and its stopped original-law comparison. No bound
on r'(t) is silently inserted into that final step.
