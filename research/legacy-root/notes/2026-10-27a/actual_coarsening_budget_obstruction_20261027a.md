# A source-zero actual-law obstruction to an automatic coarsening budget

Date: 2026-10-27. Author: /root.
Status: complete auxiliary construction, author checked; independent
reconstruction requested. The exact target remains unresolved.

This strengthens the analytic oscillation diagnostic in
source_weighted_velocity_coarsening_20261027a.md (SWC). A small source
and a near-zero averaged initial value do not by themselves make the
one-sided residual budget small under the COARSENED law. The example
uses actual bounded classical homogeneous solutions and the full
all-scale lower bound. It does not have CSO's sharp unit-gap geometry.

The non-elementary input is the already audited FT1 in
finite_time_nonconcentration.md, frozen
1adc77b7c3f27f9bce7f4ffe81a709b7b60e4b2d, with its finite-shell
construction and the fixed-old-list two-scale limit in source_checks.md.
The complete FT statement and proof were read for this application.
The small-cutoff repair below is the fixed-finite-list semigroup argument
also used and checked in VPO.

## ACB1. Precise result

Fix d=1, 0<sigma<2, strict physical bounds 0<lambda<Lambda, and one
fixed 0<r<1. There are even-increment kernels

    K_N(v,w)=k_N(v,w)|w|^(-1-sigma),  lambda<=k_N<=Lambda,

and numbers 0<epsilon_N<r, such that k_N=lambda for |w|<epsilon_N,
and k_N is a constant a_N for |w|>=r. Each base multiplier is smooth
and periodic in v, and has only finitely many nonconstant increment
shells. In particular it has a constant full lower stable baseline
plus a finite nonnegative adaptive remainder.

There are smooth bounded classical functions F_N(t,v), independent
of x, on -1<=t<=0, such that

    0<=F_N<=1,       partial_t F_N=L_(K_N) F_N.

They have EXACTLY zero source. For the same fixed initial velocity
density

    rho(v)=(4 pi)^(-1) 1_{ {2 pi<|v|<4 pi} },

write e_N=integral rho(v) F_N(0,v) dv. Then e_N tends to zero.

Coarsen all the adaptive jumps below the FIXED radius r:

    K_N^r(v,w)=lambda |w|^(-1-sigma),     |w|<r,
               a_N |w|^(-1-sigma),       |w|>=r.

This is an admissible additive kernel with a structural finite
remainder rate, independent of the fine cutoff epsilon_N. Set

    R_N(t,v)=(L_(K_N)-L_(K_N^r))F_N(t,v).

For the ACTUAL coarsened process started from rho and run backwards
in physical time,

    liminf_N E_coarse integral_0^1 [R_N(-s,V_s)]^- ds >= 1.
                                                        (ACB1.1)

After killing on exit from one fixed sufficiently large phase box,
the same left side is bounded below by a fixed positive constant.
Here X_0=0, X'=-V, and no source or uncontrolled exit value is hidden.
Replacing F_N by 1-F_N gives the corresponding high-side obstruction.

This concerns one near-extremal population. It does not give two
spatially separated high and low fibres for ONE failure profile.

## ACB2. Concentration at one fixed time with a smooth gate

Choose strict interior bounds lambda_bar,Lambda_bar and a small
delta_time>0 so that multiplication by any
c in [1-delta_time,1+delta_time] keeps those bounds inside
[lambda,Lambda], with a positive margin above lambda.

Apply FT1 at the interior bounds on that compact time interval.
Its finite shells can all be chosen below r: the first frequency
may exceed any prescribed fixed threshold, and every later one is
still larger. Write the unscaled multiplier as

    b_N(v,w)=a_bar + epsilon_bar sum_i cos(n_i v) 1_(shell_i)(w).

All shells are finite, mutually disjoint, and below r. The unchanged
coefficient outside them is a_bar. The process starts from Haar
probability on the circle, which is also the modulo law of rho.

FT's moment construction supplies a smooth empirical cosine statistic
S_N and a structural m>0 such that

    Haar{S_N>m/4} <= C/N,
    average_q P{S_N(V_q)>m/2} >= 1-C/N

on the chosen time interval. The first bound follows from the same
Haar second-moment calculation as FT1. Choose one smooth scalar cutoff
chi_gate, zero at and below m/4 and one at and above m/2, and put

    g_N(v)=1-chi_gate(S_N(v)).

Then 0<=g_N<=1 is smooth and periodic,

    integral g_N dHaar >= 1-C/N,
    average_q E_Haar g_N(V_q) <= C/N.

Select q_N in [1-delta_time,1+delta_time] with expectation at most C/N.
Multiplying b_N by c_N=q_N changes its time-one law to this q_N law.
This keeps the final physical ellipticity bounds fixed. Its coefficient
outside all fine shells is a_N=c_N a_bar.

For this already fixed finite list and smooth g_N, replace the
coefficient c_N a_bar by lambda only below epsilon_N, with epsilon_N
smaller than every selected shell. The removed additive small-jump
process has squared maximal size O(epsilon_N^(2-sigma)).
The corresponding additive semigroups converge strongly on continuous
periodic functions. A bounded-perturbation series for the now-fixed
finite shells transfers that convergence to the full law.

Choose epsilon_N so that the change of the time-one g_N expectation
from the fixed initial rho is at most 1/N. The repaired original
kernel is the one in ACB1, and

    E_(K_N,rho) g_N(V_1) <= C'/N.                 (ACB2.1)

There is no assertion that this repair radius is uniform in N.
The original lower stable baseline is exact, and the remainder above
epsilon_N is finite and nonnegative relative to lambda.

## ACB3. Actual bounded classical source-zero solutions

Let P_(N,t) be the actual velocity semigroup of K_N and define

    F_N(t,v)=P_(N,t+1) g_N(v),       -1<=t<=0.

The Markov property gives 0<=F_N<=1. For each fixed N its coefficient
is smooth periodic in the base velocity and only a finite bounded
shell perturbation of an additive stable generator. Picard iteration
in each finite C^k periodic norm, or differentiation of the bounded
perturbation formula, preserves smoothness of the smooth initial datum.
The generator identity then gives partial_t F_N=L_(K_N)F_N pointwise,
with all classical derivatives required by the saved target interface.
The constants in those derivative estimates may depend on N; no
uniform derivative estimate is claimed.

The function is independent of position, so the same identity is the
kinetic equation with zero source on every spatial region. Every
receiving velocity is defined. Equation (ACB2.1) is exactly e_N<=C'/N.

The coarsened multiplier is translation invariant in v. Its circle
process preserves Haar measure. Since the same initial rho projects
to Haar modulo 2pi,

    E_coarse F_N(-1,V_1)
      =E_coarse g_N(V_1)
      =integral g_N dHaar >=1-C/N.               (ACB3.1)

The initial average of the SAME function is e_N tending to zero.

## ACB4. The signed residual forces the unwanted one-sided budget

Because the removed increment density is even and nonnegative,
supported between epsilon_N and r,

    R_N(t,v)
      =1/2 integral_(|w|<r) delta_w^2 F_N(t,v)
                         [k_N(v,w)-lambda] |w|^(-1-sigma) dw.

This is precisely SWC's coarsening residual, with the same sign
convention. It is finite and bounded for each fixed N.
Along the coarsened backward process, the generator of F_N is

    -partial_t F_N+L_(K_N^r)F_N = -R_N.

Dynkin's formula therefore gives

    E_coarse F_N(-1,V_1)
       =e_N-E_coarse integral_0^1 R_N(-s,V_s) ds.

Combining this with (ACB3.1) yields

    E_coarse integral_0^1 R_N^- ds
      >= -E_coarse integral_0^1 R_N ds
      >=1-C/N-e_N.

This proves (ACB1.1). There is no likelihood comparison, arbitrary
rough limiting process, or switch between original and coarsened laws.
The large budget is measured exactly on the actual coarsened law.

For the stopped version choose one large velocity radius V_* and
spatial radius L_*>V_*+1. The coarsened upper stable bound and the
fixed compact initial velocity support give a uniform exit probability
at most 1/4 before time one. If eta is this exit time, then

    E F_N(-(1 wedge eta),V_(1 wedge eta))
      >= E g_N(V_1)-P{eta<=1} >=3/4-C/N.

More explicitly the terminal physical time is -(1 wedge eta).
On nonexit paths the terminal value is g_N(V_1); on exit paths the
actual F_N value is nonnegative. Stopped Dynkin gives the same signed
residual identity up to 1 wedge eta, and hence a positive lower bound
for the stopped negative-part budget. No large residual is estimated
by the exit probability; only the bounded terminal value is.

## ACB5. What this rules out, and what survives

Small initial averaged deficit, source zero, full stable ellipticity,
bounded classical regularity, a common initial velocity annulus and
one fixed coarsening radius do not force SWC's one-sided actual-law
budget to vanish. The obstruction already occurs in the position-
independent subclass where the target-shaped Holder theorem is known.

The example does NOT meet the complete sharp small-exponent failure
normalization in CSO. Its earlier-time terminal gates contain very
fine full-amplitude velocity oscillations. In particular this argument
does not establish a unit high/low same-time spatial gap with a
structural sharp C^alpha modulus while preserving the small deficit.

A successful coarsening theorem must use that additional two-fibre,
sharp-modulus geometry or another property of the failure-generated
realizing kernels. Treating the small source and a near-extremal
average alone as sufficient would contradict the actual construction
above. No conclusion about the exact all-order target follows.
