# Cantor flight measures: non-atomic slices and all-cone emission

Date: 2026-10-26. Author: `/root/entropy_flux`; the parent proposed
adding a Cantor offset to the curved-network diagnostic. This note
checks a correlated position/velocity Cantor parameter, which preserves
monokineticity and non-atomic velocity slices. Status: self-checked
auxiliary measure construction, not an original-law counterexample.

Read inputs: AP, MF, MI, RCO, and the complete TVB source at
46ebd30b42b974c06cb65a1b933ec09c62d2e3bf. The construction below satisfies
ANALOGUES of their listed measure conclusions, but does not realize
the full original-law assumptions or the original renewal identity.
In particular the separately constructed child kernel is not the
free-transport law generating the displayed phase measure. This
distinction is essential and is not suppressed.

## CMD1. A singular free-flight phase measure

Fix 0<kappa<1 and a compact Cantor probability zeta on C subset [0,1]
with zeta((a-r,a+r))<=C_kappa r^kappa for 0<r<=1. One elementary choice
uses the two end intervals of contraction 2^(-1/kappa)<1/2 at every
generation, each with half the mass; the usual cylinder count proves
the interval estimate.

Enumerate rational pairs (q_j,b_j) in [-3,3] x [-4,4], and take positive
weights w_j summing to one. For 1<=t<=2 define

    mu_t = sum_j w_j int zeta(dz)
       delta_(x=t(z+q_j)+b_j, v=z+q_j),
    nu(dt,dx)=dt int mu_t(dx,dv).

Each component is a free-transport solution, and so is their sum on
1<t<2. Both x and v remain in a fixed bounded box. The spatial-time
measure is carried by the null set

    E=union_j {(t,t(z+q_j)+b_j):1<=t<=2,z in C}.

Indeed each time slice is a countable union of translated/scaled null
Cantor sets, so Fubini gives planar Lebesgue measure zero.

For every deterministic Borel gamma(t) and a(t),

    int_1^2 mu_t{|x-gamma(t)|<r}dt <=C_kappa r^kappa,
    sup_(1<=t<=2) mu_t{|v-a(t)|<r} <=C_kappa r^kappa. (CMD1.1)

The second notation means the bound holds at every t with its chosen
center. Both follow immediately from the Cantor interval estimate and
t>=1. Thus no countable trajectory network or atomic velocity slice is
being used. These are local positive-age measure bounds, not TVB's full
conditional estimate from every deterministic starting phase.

## CMD2. The singular projected measure is still monokinetic

On component j its velocity is

    v=x/t-b_j/t.

If two components have the same b_j, these velocities agree wherever
their spatial measures overlap. If b_j differs from b_k, their spatial
slice measures are translates/scales of zeta with translation parameter

    (q_j-q_k)+(b_j-b_k)/t,

which is a strictly monotone C1 function on [1,2]. A singular finite
measure is mutually singular with Lebesgue-almost every translate:
if C carries zeta and |C|=0, Tonelli gives
int zeta(C+h)dh=|C| zeta(total)=0. Hence the two component slice laws
are mutually singular for almost every t. Countably many pairs allow
one common full-measure time set. Disintegration then shows that,
nu-almost everywhere, the conditional velocity is unique. This proves
the claimed monokinetic property without assuming that all Cantor
translates are disjoint.

## CMD3. Fourier decay also follows from time integration

Uniformly over j,

    |int_1^2 int exp(i[omega t+xi(t(z+q_j)+b_j)])zeta(dz)dt|
       <= C_kappa(1+|omega|+|xi|)^(-kappa).            (CMD3.1)

If |omega| dominates |xi| times the fixed velocity bound, integrate
the nonresonant linear time phase to get C/|omega|. Otherwise |xi| is
comparable to the frequency size. Integrating first in time bounds the
absolute value by

    int min{1,2/[|xi||z-a|]} zeta(dz)

for a real a. The interval |z-a|<=|xi|^(-1) contributes C|xi|^(-kappa).
On the dyadic annulus 2^m/|xi|<|z-a|<=2^(m+1)/|xi|, the bound is
C 2^(-m)(2^m/|xi|)^kappa. Its geometric sum converges because kappa<1.
Sum over j to obtain the same decay for nu. No Salem property of zeta
is required.

## CMD4. A separate cone-child kernel whose occupations are dominated

Let a birth (t_0,x_0) lie in [5/4,3/2] x [-1,1], let its prescribed
initial velocity u lie in [-1,1], and fix a cone tolerance a>0. Choose
a small uniform ell>0 with t_0+ell<2. Sample one independent z from
zeta. Choose rational times tau_n in

    (t_0+ell 2^(-n), t_0+(9/8)ell 2^(-n)), n>=1.

At tau_n choose a rational y_n with

    |[z tau_n+y_n]-[x_0+u(tau_n-t_0)]|
                                  <a ell 2^(-2n)/100.

Use the first admissible rational in a fixed enumeration, so all choices
are Borel. Join consecutive vertices (tau_n,z tau_n+y_n) by straight
segments, and extend the outermost segment through t_0+ell. Every
segment has the form x=t(z+q_n)+b_n, with q_n,b_n rational because the
times and y_n are rational. The same gap calculation as CNO gives

    |z+q_n-u|<=C a 2^(-n)/100.

All parameters fit the enumerated boxes after choosing ell small. The
velocity is cadlag, tends to u at the birth, stays in its prescribed
cone, and has finite total jump variation. The whole positive-time
curve lies in E.

Unlike the countable-parabola example, an individual fixed-z curve
need not have occupation dominated by nu. The RANDOM child occupation
does. For each of the countably many pieces and parameter pairs,
conditioning on (q_n,b_n) restricts the original zeta law to a Borel
subset. Its distribution is therefore absolutely continuous with
respect to zeta. Fubini in z and time, followed by the countable sum,
shows that every nu-null set receives zero expected child occupation.
The same holds after integrating over any birth distribution, and after
sampling u from any bounded cone density. This is all-cone emission
with one-way domination by a common singular measure.

## Exact limitation

The displayed phase measure evolves by free transport, while the
separate child kernel uses planned velocity jumps at rational times.
They are NOT a single common original process. In particular this note
does not establish RCO's pathwise W-count identity, any original stable
jump compensator, positive lower quadratic-variation production, or
near-extremal PDE color budgets. TVB's conditional transition bounds
from every initial point are also stronger than CMD1's slice statements.

What the example excludes is a deduction from ONLY the enumerated
measure facts: singular-monokinetic reduction, non-atomic velocity
slices, arbitrary deterministic moving spatial tube bounds, Fourier
decay, and existence of a dominated all-cone child occupation kernel.
The missing dynamical compatibility is exactly where the original
increment-even stable mechanism must enter. No target counterexample
or obstruction to that stronger mechanism is claimed.
