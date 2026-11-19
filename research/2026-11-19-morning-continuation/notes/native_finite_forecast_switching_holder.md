# Exact Holder estimate with finitely many temporal forecast switches

Date: 19 November 2026 UTC. Author: `/root/native_law`.
Identifier: **FSW32**, version 1. Status: proper-class corollary of
AFC32; independent audit requested. The unrestricted target is open.

## 1. Precise extra class and conclusion

Keep the COMPLETE target and conventions of `docs/research/TARGET.md`.
Fix an integer N>=0. In addition to the target hypotheses, suppose
there is a deterministic partition of the original time interval into
at most N+1 intervals, and on each interval I_l there are real scalars
(b_l,c_l)!=(0,0) and one Borel increment-even multiplier a_l such that

    K(t,x,v,v+w)
      =a_l(t,b_l x+(c_l-b_l t)v,w)|w|^(-d-sigma),
    lambda<=a_l<=Lambda,                  t in I_l.       (FSW1)

The partition, all its lengths and all pairs may depend on the kernel.
There is no positive lower bound on a segment length and no restriction
on its focus. Values at the finitely many switching times are irrelevant
to the almost-everywhere equation and compensator.

Then the exact Euclidean Holder estimate requested in the target holds
with one positive exponent and finite constant depending only on

    d,s,lambda,Lambda,N.                                 (FSW2)

This is a temporal switching statement. It does NOT allow state-dependent
choice of the segment, nor simultaneous arbitrary dependence on several
independent forecasts. Two distinct nonparallel scalar forecasts already
recover the independent variables (x,v), so that latter interpretation
would return the unresolved general problem.

## 2. Exact supporting sources

The complete AFC32 source was written and rechecked here:
`native_affine_forecast_exact_holder_corollary.md`, frozen
`ee68b97e9921d109508a817ad60aea49af8d21ed`. Its original-source/domain
interface has independent audit
`receiving_audit_affine_forecast_original_source_interface.md`,
`e243b04851b800921dc5c5979ddaf5aa50c3210c`; its full independent audit
is pending at the time of this note.

The full uniform chart lemma UFC32 is
`root_uniform_affine_forecast_chart_selection.md`,
`0824c99fb2cdc2892cfbbfee2130ed18bfbd4368`, with independent audit
`receiving_audit_uniform_affine_forecast_chart.md`,
`6361ed992a332e785748f3d7547740cf85124b93`.

The inherited NDF/XIH sources and their matching audits were read
completely at the exact versions listed in AFC32 Section 2. FSW adds
only the finite temporal pigeonhole step and checks that every source,
law, residual-channel and limiting interface still has the same scope.
No entropy estimate for a new coefficient class is imported here.

For comparison, the separately audited square-Dini/Hilbert corollary
EDH, `../../2026-10-28-window/entropy_approximation_square_dini_holder.md`,
`33be1fbd4882c82c9ad125709b199092016940f8`, and its audit
`39b7866e652343bc1d27840535a18167bd8e59c7`, were also read. Its extra
assumptions are a bounded Hilbert factor plus an increment square-Dini
remainder. FSW does not assert that a general forecast factor possesses
such a decomposition, and does not substitute the EDH phase entropy
conclusion for the actual NDF spatial Fourier mechanism.

## 3. Preserve the finite complexity under the original reduction

Suppose FSW2 failed at one fixed structural tuple and fixed N. Apply
the SAME original sharp-failure STF/STE/DSC reduction used by XIH and
AFC32. A Galilean kinetic rescaling is affine and strictly increasing
in physical time. Consequently the number of switching times cannot
increase. On every rescaled segment its forecast pair transforms
exactly by AFC3 and remains of the same class.

Realize the original classical laws using AFC32 Section 4: extend and
repair each coefficient only in (t,its forecast,w), and use the same
small-core additive replacement. The coefficient may be merely Borel
at a time switch; the interlaced strong Markov phase construction does
not require temporal continuity. Its fixed-stage phase occupation
pays the original equation/source exceptional sets. Original native
profiles, literal exits, complete receiving values and the classical
cutoff-generator errors are the same as in AFC32/XIH.

Separate and remove the same fixed finite marked channel J BEFORE
either native limit. Its subtraction retains each segment's forecast
form and bounds lambda/2,Lambda. The count-augmented limiting argument
therefore again identifies the exact residual law required by LSP.
There is no row recomputation after conditioning on the immutable tag.

## 4. A uniformly long interval with one forecast pair

Set H_N=6(N+1). Consider the N+1 disjoint open elapsed-time blocks

    (6k,6k+6),                         k=0,...,N.        (FSW3)

There are at most N switching times. Hence at least one block contains
no switch. If a switching time equals one of the endpoints, it lies
outside the open block and causes no problem. Let a=6k be the left
endpoint of a switch-free block. The residual backward-research law
there has X'=-V and one row

    q(t,Y,w),      Y=b X+(c+b t)V.

Normalize this pair at the BLOCK START, not at time zero:

    L=|b|+|c+b a|>0,
    b_hat=b/L,        c_hat=(c+b a)/L,
    theta=t-a,        |b_hat|+|c_hat|=1.

Absorb the nonzero factor L into the arbitrary forecast argument of q.
Then the same row is a function of

    Y_hat=b_hat X+(c_hat+b_hat theta)V.                (FSW4)

UFC32 applies to theta and gives one of the two CLOSED intervals

    [a+1,a+2] or [a+4,a+5]                            (FSW5)

on which 1/8<=|c_hat+b_hat theta|<=5. Both lie strictly inside the
switch-free six-unit block. All resulting NDF ellipticity and positive
elapsed-time constants are exactly those of AFC32, independent of the
particular pair, the partition and the duration of any other segment.

There are only 2(N+1) possibilities for FSW5. At the inner classical
limit choose a subsequence with one fixed possibility; at the outer
native limit choose one again from that same finite list. No limiting
partition or convergence of its forecast parameters is required.

## 5. Original spatial smoothing and the same tag contradiction

On the chosen interval set A=X/tau_hat and dr/dtheta=tau_hat^(-2),
where tau_hat=c_hat+b_hat theta. The full transformed generator is

    -Y_hat.grad_A
       +(1/2) int |tau_hat|^(sigma+2)
          q_hat(t,Y_hat,eta/tau_hat) delta_eta^2 nu(deta).

It is independent of A. Conditional on the actual state and full past
at the interval's left endpoint, its velocity continuation is the
single common Markov family supplied by the already constructed law.
All arbitrary earlier switches have affected only that entrance law.

NDF supplies the uniform integrable original-position Fourier majorant
on the latter half of FSW5. As in AFC32 it passes through both limits
without asserting Markovness or a deterministic row for the limiting
law. Both tagged limiting original-position marginals are continuous
densities there.

The upper stable moment bound up to H_N gives, for each tag, uniformly
positive entrance mass in a compact phase set, with constants allowed
to depend on N. NDF's actual finite-reset tube construction then gives
uniform positive probability for every desired original-position ball
at any fixed later time in the half-block. Pass using a continuous bump
and a smaller target ball, exactly as in AFC32 Section 7. Thus each
tagged limiting spatial marginal has full support there.

LSP nevertheless gives the same nontrivial immutable original spatial
tag at ordinary times throughout the fixed strip [0,H_N]. At one good
time in the chosen half-block the two marginals must be mutually
singular. Two continuous nonnegative densities with full support cannot
have this property: positivity of one on a ball and full support plus
continuity of the other yield a common smaller positive ball.

This contradiction eliminates the sharp-failure family for each fixed
N. The original STF/STE return, with the same whole-velocity tail and
local-domain conventions, proves FSW2. Although H_N grows with N, it
is fixed before either native limit; the original ancient-strip
reduction supplies every such fixed elapsed horizon. No continuation
past the original equation's terminal edge is used.

## 6. Scope of the improvement

The zero-switch case is AFC32. Arbitrarily fast switching is not
covered by this proof: the finite list in FSW3 and the structural
entrance/support constants depend on N. Neither a finite set of labels
with infinitely many temporal switches, nor a bounded finite mixture
of phase-dependent forecast generators, is identified with FSW1.

The proof uses the original row and exact marked-channel residual law.
It does not require the forecast feedback defect FCF18 to vanish, and
does not estimate that defect for an arbitrary original kernel.
