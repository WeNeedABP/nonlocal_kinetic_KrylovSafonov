# Exact Holder regularity under a fixed finite number of temporal pastings

Date: 2026-10-28. Author: /root/late_target_audit.
Status: complete proper-class candidate; independent interface audit requested.
The unrestricted target remains open.

## FTP1. Precise statement

Fix the authoritative target parameters d,s,lambda,Lambda and an integer
N>=0. Write sigma=2s. Suppose there are at most N deterministic time cuts

    0<tau_1<...<tau_m<1,        m<=N,

and on each complementary time interval the original increment kernel has
one affine spacetime argument:

    K(t,x,v,v+w)=kappa_j(a_j t+b_j.x, v, w),
    a_j in R, b_j in R^d.                              (FTP1.1)

Each kappa_j is arbitrary Borel in its displayed arguments, is even in w,
and has the original stable bounds. Its parameters and function may differ
completely across pieces. No matching condition at a cut is imposed, and
there is no minimum piece length. Values at the finitely many cut times
may be arbitrary admissible rows. The solution itself still satisfies the
EXACT original classical hypotheses; no piecewise-classical relaxation
of f or distributional source atom is introduced.

Then the complete authoritative interior Euclidean Holder estimate holds
with alpha,C depending only on d,s,lambda,Lambda,N. In particular, in d=1
this covers every kernel which is autonomous in time on at most N+1
pieces, with completely arbitrary measurable dependence on x,v,w there.
The constants do not depend on the locations of the cuts.

This is an extension of the audited ASC theorem, not a new proof of its
finite-jump Fourier mechanism. For N=0 it is exactly ASC. The hypothesis
that N is fixed uniformly across the coefficient class is essential to
the compactness argument below; no estimate uniform in N is asserted.

## FTP2. Class preservation through the exact sharp-failure bridge

Suppose the stated structural estimate fails for one fixed parameter tuple
and fixed N. Apply the same original-classical STF/STE/DSC/ROR/LSP chain
as in affine_scalar_exact_holder.md (ASC). It produces the designated
actual raw residual family and its tagged LSP path limit Q. No freely
chosen weak solution is substituted.

Under a kinetic translation and dilation

    t=t0+r^sigma t',
    x=x0+r^(1+sigma)x'+r^sigma t' v0,
    v=v0+r v',

an old phase a t+b.x becomes a constant plus

    r^sigma (a+b.v0)t'+r^(1+sigma)b.x'.

This is again one affine spacetime argument; all constant shifts and
nonzero scalings can be absorbed into kappa_j, exactly as in ASC. A time
reflection reverses the order of the finitely many cuts but does not
increase their number. The transformed cut locations are deterministic.
Consequently every normalized sharp profile retains at most N cuts.

Extend the represented kappa_j separately on its phase/velocity argument
space on each piece, with the original stable interval and evenness;
extend the first and last pieces beyond the original time interval as
needed. This adds no new time cut. The additive small-increment baseline
replacement and the fixed marked finite channel J retain (FTP1.1) on
each piece. Original equation/source null sets are paid by the same raw
phase-density realization used in ASC/ROR. The finitely many exceptional
time slices have zero Lebesgue time measure and introduce no drift term
in the actual martingale identities.

Thus one obtains residual raw laws Q_n with at most N cuts, converging to
the SAME actual LSP law Q with two positive initial tags and

    I=chi(t,X_t),       dt times Q almost everywhere.     (FTP2.1)

Both tags have the actual stable characteristics and the full phase tube
support used in ASC. No class formula or Markov property is asserted for
Q itself.

## FTP3. A whole buffered interval survives all limiting cuts

Pad each ordered cut list by repeated end cuts if necessary so that it
has a fixed length N. Pass to a subsequence for which every cut converges
in the compactified real line [-infinity,infinity]. There are at most N
finite limiting cuts in the fixed LSP observation interval (0,T).

Choose a nonempty closed physical interval J strictly inside (0,T),
with positive buffers from both the observation endpoints and every
finite limiting cut. Such an interval exists: removing finitely many
points from an open interval leaves a nonempty open interval. One can
choose its length bounded below by a positive function of T,N, although
only a fixed positive length is needed for the contradiction.

For all sufficiently large n, the entire buffered interval J lies in
one time piece of Q_n. By a further finite subsequence, its piece index
can be taken constant. On J the kernel is therefore precisely an ASC
raw kernel, with some parameters a_n,b_n and arbitrary kappa_n. All
switching outside J is irrelevant after a restart at a deterministic
interior time t0 of J: its effect is already contained in the restricted
initial tagged distribution.

The initial tags at t0 need not have densities. Actual stable tube support
gives positive mass for both tags in the same small phase box. Choose
its boundary to have zero limiting mass; restricting there is a
known-time conditioning, preserves future characteristics, and gives
the convergent tagged raw sublaws required by ASC. The physical interval
still has a positive buffer on both sides of the subsequent comparison.

## FTP4. Import the paid per-piece contradiction, with its limits intact

Apply ASC's normalized-covector subsequence argument to a_n,b_n on J.
The alternatives b_n=0, bounded normalized slope, and divergent slope
are exactly the alternatives treated there. The initial phase-box restart
can be chosen after this parameter subsequence, as ASC does. All needed
clock planes and tube paths are taken inside the physical buffer J.

In each alternative ASC supplies uniform killed raw arrival Fourier
estimates, identifies their limit with the specific confined marginal
of Q, and obtains smooth tagged spatial/arrival densities with common
open support. This uses the literal raw Markov family on the selected
piece, not a Markov selection across time switches and not a projected
Markov property of Q. Its generic-radius and arrival-time arguments are
unchanged because no cut is encountered on any retained prefix.

Equation (FTP2.1) separates the two tagged densities for almost every
retained physical time or clock plane. Two continuous nonnegative
densities with full support on the same open ball cannot be mutually
singular. This is the exact ASC contradiction.

Every alleged failure family with at most N cuts has the subsequence and
interval in FTP3, so the contradiction excludes failure of one structural
oscillation improvement. The already audited sharp-failure/time bridge
returns the stated Euclidean alpha,C with permissible dependence on N.
No accumulation of per-piece Holder constants, no minimum holding time,
and no unproved propagation of a Holder norm across a switch is needed.

## FTP5. General finite-pasting principle and the open boundary

The same proof applies to any finite menu of coefficient classes for which
three interfaces have already been paid:

1. original-classical raw realization is preserved under its piecewise
   extension, normalization, small-jump replacement and marked-J removal;
2. every parameter sequence in one class has a buffered raw-to-LSP
   Fourier/overlap contradiction after a known-time restart;
3. all constants and permitted extra budgets are fixed across the family.

For example the audited accelerated-autonomous QPU class can replace
ASC on each piece: finitely many cuts still leave a whole interval for
its bounded/divergent parameter alternatives. This statement does not
silently allow an arbitrary class satisfying only a formal projected
generator identity; its full actual-law interface is required.

If N tends to infinity, the transformed cuts may become dense. There
need then be no physical interval on which a single paid raw clock family
persists. Neither compactness of the cut sets nor a limiting measurable
coefficient supplies a replacement for that interval. This is the exact
unresolved passage from finite temporal complexity to arbitrary time
variation, already encompassing the unrestricted d=1 target.

Load-bearing sources inspected: exact launch target; LSP in full; the
ASC theorem and its established raw/clock interfaces as specified in the
continuation result map. Independent audit must reconstruct FTP2--4 and
confirm that the restricted comparison never crosses a cut. The result
is a proper-class theorem, not a resolution of the unrestricted problem.
