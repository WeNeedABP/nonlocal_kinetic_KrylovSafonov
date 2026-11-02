# Coupled velocity envelopes and a controlled terminal concentration test

Date: 2026-11-02. Author: `/root/direct_route/audit_ock`.
Status: exact consequence of CBH followed by an exact countertest to a
larger controlled-model overlap claim. This is not an actual stable-row
counterexample and not a counterexample to kinetic Holder regularity.

## CBO1. A genuine coupled envelope inequality

Take finitely many disjoint compact velocity bumps phi_i, all supported
inside the equation's source velocity domain. Assume 0<=phi_i<=1,
L_K phi_i>=-C_0 phi_i uniformly, and their supports lie in disjoint balls
V_i=B(c_i,r). Set

    m_i(t,x)=inf_(v in V_i) U(t,x,v)/phi_i(v),   U=u+delta>=delta.

At its minimizing velocity, the nonnegative residual U-m_i phi_i equals
U on every other bump support. The stable lower row bound and the
bounded distances among these supports give, after reducing a common
constant kappa>0 if necessary,

    partial_t m_i + max_(v in closure V_i) v.D_x m_i + C_delta m_i
          >= kappa sum_(j != i) m_j.                         (CBO1)

Indeed integral_(supp phi_j) U >= m_j integral phi_j; division by the
source phi_i<=1 only increases this nonnegative receiving contribution.
The viscosity lower-test and H/delta steps are exactly those audited
in `direct_compact_bump_receiving_source_audit.md`.

Increase C_delta, if needed, so C_delta>=kappa(n-1). The corresponding
equality is the infimum control equation for a finite-state velocity
refresh chain, a nonnegative killing rate C_delta-kappa(n-1), and a
spatial velocity which can be chosen anywhere in the active ball.
The backward physical-time paths have gamma' in B(c_i,r); reversing
their parameter changes the centers to -c_i and leaves the radius r
unchanged. Thus the associated forward control process has drift
c_i+b, |b|<=r, after this harmless renaming of centers.

The important distinction is exact: the center is the refreshed state,
whereas the transport velocity is center plus a freely selected error.
An ordinary constant-coefficient kinetic process has no such error.

## CBO2. Any positive drift uncertainty permits almost complete focusing

Consider in one dimension any finite-rate velocity-center process C_s,
with total refresh intensity at most lambda. Its new center values may
have a discrete or continuous law. Let

    X'_s=C_s+b_s,  |b_s|<=r,  r>0,

and fix a deterministic terminal time T and a target lattice a+ell Z.
The control below is adapted, uses no future refresh information, and
can be selected as a Borel state-and-time feedback.

On each interval without a refresh, put

    Y_s=X_s-(s-T)C_s-a.

Choose a nearest point k ell to the current Y at the beginning of that
interval, with a fixed Borel tie rule, and set

    b_s=-r sign(Y_s-k ell)

until that point is reached; set b_s=0 thereafter until the next
refresh. Between refreshes Y'=b, so explicitly

    Y_s=k ell+sign(Y_u-k ell)(|Y_u-k ell|-r(s-u))_+.

Its distance from the selected lattice point starts at most ell/2.
Hence it reaches that point within

    Delta_ell=ell/(2r).

At every refresh repeat the same rule with the new center. If no
refresh occurs during [T-Delta_ell,T], then Y_T belongs to ell Z and
therefore X_T belongs to a+ell Z. For Delta_ell<=T,

    P(X_T in a+ell Z) >= exp(-lambda Delta_ell).              (CBO2)

This bound is uniform in the initial state and in all previous refresh
history. The construction is valid pathwise for a finite jump count.
Equivalently the feedback always selects the nearest point to the
current Y, since its deterministic motion never leaves that Voronoi
cell. The midpoint tie choice causes no ambiguity in the explicit
construction.

Two admissible controls targeting respectively ell Z and ell/2+ell Z
therefore produce terminal spatial laws with common-mass overlap at
most

    2[1-exp(-lambda ell/(2r))] -> 0 as ell -> 0.              (CBO3)

For example, if mu concentrates on the first lattice and nu on the
second, the overlap is at most mu(outside its lattice)+nu(outside its
lattice). Constant killing simply multiplies both unnormalized laws
by the same survival factor and does not repair this failure. A bounded
source patch can be respected by taking an interior starting point
and T shorter than its spatial buffer divided by the maximum speed.

Thus arbitrarily small but fixed transport uncertainty is not a small
perturbation in the terminal total-variation overlap needed by CTO.

## CBO3. The countertest can use the same smooth complementary data

Set

    f_ell(x)=cos(2 pi x/ell),
    U_0(x,c)=1-f_ell(x)+delta,
    U_1(x,c)=1+f_ell(x)+delta.

These are smooth shared-data complements with U_0+U_1=2+2delta.
Let V_i(T,x,c) be their separate infimum control expectations for the
same refresh dynamics and the same control constraint |b|<=r. Use the
first target lattice for U_0 and its half-period translate for U_1.
The exact lattice values are delta, and the values elsewhere are at
most 2+delta. Consequently, at every common initial state,

    V_i(T,x,c) <= delta+2[1-exp(-lambda ell/(2r))], i=0,1.    (CBO4)

The right side tends to delta as ell tends to zero. With constant
killing the right side is multiplied by its deterministic survival
factor. This is a countertest to obtaining a positive shared-data gap
from the two relaxed inf-control comparisons alone, not merely a
countertest involving unrelated terminal data.

## CBO4. Exact limitation

The actual envelopes m_i arise from one common U and can obey more
constraints than CBO1. The controlled examples are not asserted to be
realizable by those envelopes or by the original stable-comparable
kinetic equation. In particular, the relaxed model has transport
center+b rather than transport equal to its velocity state, and its
refresh activity is finite. Both differences are explicit.

What fails is a specific proposed implication: CBO1, a small fixed
velocity-ball radius, and complementary initial data do not justify
inserting the constant kinetic reference overlap into a terminal
comparison. One must preserve additional common-solution structure,
remove this drift relaxation with a quantitative error, or use a
different receiving mechanism. Choosing r smaller after the spatial
data scale is known changes both the bump generator cost and the
control estimate; no scale-uniform conclusion follows here.
