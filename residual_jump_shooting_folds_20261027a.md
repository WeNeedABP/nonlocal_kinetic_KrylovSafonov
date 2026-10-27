# Shooting through residual jumps: an exact conditional criterion and a fold

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: checked finite-proposal identities and one admissible geometric
diagnostic. No averaged-overlap theorem or counterexample to CSO is claimed.

This continues BCR's ballistic reset coupling while retaining finite
adaptive jumps. The important restriction is that each initial velocity
must retain its prescribed law independently of its complete marginal
clock/noise, even when the JOINT coupling is anticipative.

## RSF1. The exact shooting criterion for fixed common noise

Fix a reset time s and one common realization omega of the additive
baseline and all finite residual proposal times, marks and acceptance
uniforms before s. For each initial spatial position x_i and initial
velocity v, let

\[
 F_i(s,\omega,v)=X_s^{i,v}
\]

be the resulting actual pre-reset spatial position. Let B_i(s,omega)
be the Borel set of initial velocities whose paths satisfy the desired
pre-reset survival and velocity gates. Define subprobability measures

\[
 \mu_i^{s,\omega}
  =(F_i(s,\omega,\cdot))_\#
                [\rho(v)\mathbf1_{B_i(s,\omega)}\,dv].        \tag{RSF1.1}
\]

Among couplings of the two initial velocities with marginals rho for
EVERY `(s,omega)`, the largest possible probability of a surviving
spatial match at s is exactly

\[
                  m(s,\omega)=\|\mu_0^{s,\omega}
                                      \wedge\mu_1^{s,\omega}\|.            \tag{RSF1.2}
\]

The upper bound is the elementary coupling bound. For attainment, first
match the common submeasure of the two images, disintegrate each initial
velocity law over its image, and sample its preimage conditional on the
matched spatial point. Couple the remaining initial mass arbitrarily.
This procedure leaves the FULL initial marginals equal to rho, including
the paths that fail the gates. For the finite-proposal construction the
maps are jointly Borel; regular conditional kernels can be chosen in the
standard Borel parameter space. The explicit finite-branch density below
also gives this construction without an inverse-map selection.

Indeed, on every fixed accepted/rejected-mark branch b,

\[
 F_i(s,\omega,v)=x_i-sv+c_{i,b}(s,\omega),
\]

where the branch domain A_{i,b} is Borel. The additive baseline
contribution is included in c. There are finitely many branches for
every individual omega, and the gated image density is

\[
 p_i^{s,\omega}(x)=s^{-d}\sum_b
 \rho\!\left({x_i+c_{i,b}-x\over s}\right)
 \mathbf1_{A_{i,b}\cap B_i}
            \!\left({x_i+c_{i,b}-x\over s}\right).             \tag{RSF1.3}
\]

Repeated preimages are counted with their correct weights. Thus
`m=int min(p_0,p_1) dx`. Matching those densities and choosing among
their finitely many weighted preimages is an explicit measurable lift.
Because both initial marginals are rho for every full `(s,omega)`, each
individual initial velocity remains independent of its complete noise,
not merely of the reset time. This is the correct marginal constraint.

A structural lower bound on the expectation of this GATED conditional
overlap would extend BCR with no no-proposal event. It is stronger than
CSO's unconditioned occupation-overlap premise: conditioning on common
noise can reveal distinctions that disappear after averaging the noise.

## RSF2. An actual even-kernel fold defeats a pathwise degree shortcut

Here is a one-dimensional diagnostic within the full all-scale class.
Fix a deterministic terminal clock T>0 and distinct starting positions
x_0,x_1. Start both populations with any common bounded full-dimensional
velocity density supported in a compact set. Take a constant additive
stable baseline of strength lambda, and a finite adaptive proposal
channel in a small annulus `a<|h|<2a`, with strength `Lambda-lambda`.
There is strict contrast in this example. Outside one short deterministic
time window I contained in `(0,T)`, set the adaptive channel to zero.

For elapsed time r, define the two phase coordinates

\[
       Z=x+rv,\qquad Y=x-(T-r)v.
\]

Before the first adaptive proposal, common additive noise gives
`Z^i_r=x_i+C_r(omega)`, independently of the initial velocity. Choose
disjoint spatial label neighborhoods U_i of x_i. On an event where
`C_r` stays sufficiently small, these coordinates identify the two
populations, for every initial velocity at once. This small-noise event
has positive probability; a sufficiently short fixed horizon or a
sufficiently large fixed label separation can also give an elementary
positive lower probability by the stable maximal estimate.

At a proposed mark h and time r, put

\[
        d(r,h)=(T-r)|h|>0,
 \qquad \pi_{r,h}(Y)=\lfloor Y/d(r,h)\rfloor\pmod2.
\]

When Z lies in U_i, accept the adaptive jump precisely when
`pi_{r,h}(Y) != i`, where the target parities are i=0,1.
Elsewhere use any fixed rejection rule. The physical kernel is

\[
 K(r,x,v,h)=\bigl[\lambda+(\Lambda-\lambda)
    \mathbf1_I(r)\mathbf1_{a<|h|<2a}
    \mathbf1_{\{Z\in U_i,\ \pi_{r,h}(Y)\ne i\}}
                  \bigr]|h|^{-1-\sigma}.                    \tag{RSF2.1}
\]

The final indicator is the union over the two disjoint U_i.
This is ONE measurable kernel for both populations. It is even in h,
because its decision depends on `|h|`, and it obeys exactly the full
stable lower and upper bounds. It is the constant baseline below a;
its finite adaptive process is explicitly constructed by thinning.

Condition on common noise with exactly one adaptive proposal in I,
at `(r,h)`, and with the label coordinates in their respective U_i
before that proposal. If the jump is accepted, it changes Y by
`-(T-r)h`, exactly one cell of length d in either direction; both signs
flip the parity. If rejected, the parity already has its target value.
Consequently EVERY initial velocity in population i has post-proposal
Y in the parity-i cells. Cell-boundary exceptions are harmless and can
be assigned a consistent convention; their initial-velocity measure is
zero because the pre-proposal map has slope `-T`.

After this sole adaptive proposal, the remaining common additive noise
adds the SAME terminal spatial translation to both populations. Since
`Y_T=X_T`, the two conditional image laws at T are supported on disjoint
translated alternating cells. Therefore

\[
                         m(T,\omega)=0.                     \tag{RSF2.2}
\]

This event has positive probability for every fixed annulus and window.
The adaptive displacement can be made arbitrarily small by taking a
small, yet the conditional image overlap still vanishes on this event.
On each accepted-mark branch the spatial shooting map has the exact
slope `-T`; the failure comes from folds and gaps between the branches,
not a small or singular branch Jacobian. Thus neither a branchwise
Jacobian bound nor a uniform closeness-to-free-flight estimate supplies
a pathwise overlap bound.

## RSF3. What this does and does not settle

Equation (RSF2.2) concerns overlap AFTER conditioning on the common noise,
at one specified terminal clock. Different noise realizations have
different cell widths and common translations. Averaging them can
restore large overlap. The example does not show vanishing overlap of
the actual unconditioned terminal laws, and supplies no counterexample
to time-integrated CSO overlap.

Nor does it rule out an averaged version of (RSF1.2) at an independent
reset clock. The coefficient in RSF2 knows the deterministic T; it cannot
be silently allowed to know the future independent reset time. A proof
using random shooting would have to exploit precisely this causal
distinction, or use a coupling of residual noises that avoids the
strong conditioning inherent in (RSF1.1). No such uniform estimate is
established here.
