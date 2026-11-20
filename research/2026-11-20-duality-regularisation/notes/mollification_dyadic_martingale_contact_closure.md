# One-sided source contacts and the exact dyadic martingale closure

Date: 20 November 2026. Author: `/root/kinetic_mollification`.
Identifier: **DMC34**.
Status: exact static contact diagnostic, finite-tree closure criterion,
and finite-classical fast-control realization with its literal source
price. The receiving/time/current interface for the actual optimized
law is not proved.

Context: the new large-upper-row experiments retain a one-sided
residual at actual source states, rather than a small absolute residual.
This note addresses precisely what such a contact says. It uses the
literal native full receiving convention and the fixed-classical
interlacing setting of ODP/FHK. The original theorem remains open.

## 1. A smooth coercive one-centre midpoint contact is not affine contact

Fix 0<r<min(1,sigma) and in one velocity dimension put

    P(v)=(1+v^2)^(r/2)-1,
    H(v)=C+P(v)-A sin v,                            (D1)

where A>0 and C>=A. This is smooth, nonnegative, coercive and has
subcritical stable growth. Its full original stable absolute second
difference is finite at every source. At v=0,

    delta_w^2H(0)=2P(w)>=0      for EVERY w.         (D2)

Nevertheless H'(0)=-A, so H(a)<H(0) for a sufficiently small positive
a. Because H(v)=o(|v|), every global affine minorant has zero slope.
The greatest convex minorant is therefore the constant inf H, and
v=0 is not one of its contact points.

Thus even `delta^2 phi-tau delta^2H<=0` at every mark, with phi=0,
does not supply an affine lower support for H or an affine upper
support for -H. Coercivity and smoothness do not repair this fact.
One may also take an opposite field `L+C+P+A sin v`; the two fields
then have an arbitrarily large global sum while both remain
nonnegative. This is a functional diagnostic only. It is not an
actual native law or a counterexample to the authoritative target.

## 2. An explicit fair binary tree reaches an arbitrary receiver

Fix a starting velocity v and a nonzero target increment a in R^d.
Define the one unfinished node at depth n by

    v_n=v-(2^n-1)a,          n=0,...,N.

At v_n, n<N, make the fair jump plus or minus 2^n a. The plus branch
lands exactly at the common target v+a and then stops. The minus
branch reaches v_(n+1). Hence the terminal velocity V_N has law

    (1-2^(-N)) delta_(v+a)+2^(-N) delta_(v-(2^N-1)a),
    E V_N=v.                                           (D3)

For any function psi finite on these finitely many points, the exact
telescoping identity is

    E psi(V_N)-psi(v)
       =sum_(n=0)^(N-1) 2^(-n-1)
                           delta_(2^n a)^2 psi(v_n).   (D4)

This identity is simply conditional expectation along the fair tree;
the current depth is visited with probability 2^(-n). It does not
replace a physical jump law or a source occupation by this tree.

Suppose psi has sublinear growth, for example
`|psi(u)|<=C(1+|u|^r)` with r<1. Then the far terminal contribution
in D3 tends to zero, and D4 yields the quantitative closure criterion

    psi(v)-psi(v+a)
       <=sum_(n>=0)2^(-n-1)
                      [delta_(2^n a)^2 psi(v_n)]_-.    (D5)

In particular nonnegative midpoint curvature at all nodes of these
trees, for every receiver a, makes v a GLOBAL minimum of psi. One
does not need midpoint convexity at every unrelated velocity centre;
the explicit countable receiving chains suffice. D1--2 show exactly
why testing only the root does not suffice. If the right side of D5
is small, the global-minimum conclusion is stable with that SAME
weighted receiving defect. It is not a bound by a root defect.

## 3. Fast finite classical realizations and kinetic displacement

For fixed N, a, and a fixed smooth classical field, the atomic fair
tree can be approximated by admissible even bump channels. Around
the two increments plus/minus 2^n a take symmetric balls of relative
radius delta. On the corresponding disjoint source-node
neighbourhoods, choose the excess row near its allowed upper value U;
elsewhere retain a fixed constant stable baseline ell. Stop the tree
after its success or final failure node. The two bump rates are equal
by increment evenness.

For the ideal finite chain with these rates, up to structural bump
constants,

    rate_n >=c U delta^d |2^n a|^(-sigma),
    E duration <=C |a|^sigma/(U delta^d)
                         sum_(n<N)2^(n(sigma-1)),       (D6)
    E int |V_s-v|ds <=C |a|^(sigma+1)/(U delta^d)
                         sum_(n<N)2^(n sigma).          (D7)

The second estimate controls the extra kinetic spatial displacement.
For fixed N and delta, both tend to zero as U grows. For sigma<1
the sum in D6 stays bounded as N grows; at sigma=1 it is N; for
sigma>1 it grows geometrically. D7 is a separate, stronger spatial
cost, so a bounded expected clock alone must not be mistaken for
negligible kinetic motion.

The bump approximation is first made at fixed finite N and fixed
classical field, and only then is U increased. Narrow enough bumps
make all intended node and terminal values close. The constant
baseline over a duration tending to zero is small in probability;
for subcritical growth r<sigma its receiving r-moment tail also
tends to zero. One can first stop on a large baseline jump, use the
bounded-jump second moment, and then retain the actual tail error.
More explicitly, impose a deterministic timeout h_U tending to zero
with U h_U tending to infinity. D6 makes the incomplete-tree
probability tend to zero; before that timeout there are at most N
controlled jumps of bounded size and a constant stable baseline
over time h_U. Its subcritical moment bound gives uniform
integrability of the terminal field. This avoids inferring a moment
estimate from convergence in probability of a random duration alone.
Thus at this finite stage the expected terminal values converge to
D3 and the physical position/time changes vanish. No uniform
classical derivative bound or general phase density is being used.

For a single fixed starting source, the finite disjoint node
neighbourhoods encode the unfinished stage in the phase state, giving
a state-only construction up to its declared stopping/bad-node errors.
For a whole incoming population, or two overlapping tagged parents,
one must separately supply a common physical row or a justified
Markovization. The single-source realization does not provide that
common-row assertion automatically.

The finite control upper bound also cannot be silently exchanged with
the classical/native limits. At each fixed field it may be chosen
after the field's modulus on the finite tree. This is an honest
finite-stage statement, not a uniform U-versus-j diagonal.

## 4. The source cost is a real terminal difference for a literal height

Let H(t,x,v) be one fixed classical literal height and let k be its
original source row. For the finite fast comparison above, stopped at
its tree completion, Dynkin gives EXACTLY

    E int_0^tau (L_q-L_k)H(t+s,Z_s)ds
       =E H(t+tau,Z_tau)-H(t,z)
                   -E int_0^tau (Y+L_k)H(t+s,Z_s)ds.    (D8)

At the fixed classical stage the original source is bounded on the
finite tree region, and the displayed small-duration/tail errors are
retained. Hence the source price tends to `E H(t,x,V_N)-H(t,x,v)`.
For a smooth physical weight chi it tends to chi(t) times that same
difference; the derivative of chi contributes its actual vanishing
finite-tree occupation term. A terminal lower-height redistribution
can therefore be source-favorable in this comparison. It is not
source-free for an arbitrary receiver.

This statement does not hold in the same form for the full birth
constraint. Let S=sum_i G(H_i), and denote by B_tree the sum of its
actual height Bregman births along the tree. Then the short-time
limit of its unweighted controlled source is

    -E int sum_i G'(H_i)(L_q-L_k)H_i ds
          ->S(start)-E S(terminal)+E B_tree.            (D9)

The original-source and time-weight terms vanish only by the fixed
finite-stage short-time passage already stated. The positive
B_tree term remains. It must not be erased by a terminal-height
telescope. Multiplication by a source multiplier of order 1/p can
make an O(p) tree birth have order-one cost.

## 5. The precise one-sided residual differs for the two source choices

For a frozen actual posterior test Phi and a literal-height source,

    R=delta^2 Phi-tau chi delta^2H
       =-delta^2[ tau chi H-Phi ].                     (D10)

D5 would turn receiving control of R_+ on the dyadic chains into a
global contact for the frozen potential. Root-only occupation control
does not meet that premise.

For a full birth source, the coefficient is instead

    b=-chi sum_i G'(H_i(source))delta^2H_i,
    R=delta^2 Phi-tau b.

The exact convex-chain-rule relation is

    delta^2[Phi+tau chi S]
       =R+tau chi sum_(i,sign)D_G(H_i(source+sign w),H_i(source)). (D11)

Thus R<=0 does not itself give concavity of Phi+tau chi S. The
additional curvature is the same real birth as in D9, on its
original source. A contact argument for the birth-only experiment
must retain it explicitly.

## 6. The unresolved actual receiving/time interface

The new large-U bounds concern R_+ integrated at the ACTUAL sources.
D5 needs its weighted values at iterated receivers. A recent-cohort
cap over physical duration delta_t would change an O(1/U) source
bound to O(1/(U delta_t)); choosing delta_t large enough to make
that small does not keep a process with upper row U close to its
birth velocity. The fast process may instead undergo a nontrivial
mean-preserving redistribution. That redistribution, its true exits,
and its resulting source carrier must be identified, not discarded.

There is a second independent issue: Phi is an actual posterior
functional of the same evolving populations. It may vary during the
fast tree. D4--11 freeze one physical time and cannot replace that
variation by a field-regularity constant independent of U. A valid
application needs either a same-functional finite-population entropy
comparison paying the whole tree, or a quantitative temporal/source
estimate for those actual tests. The finite static control above
does not manufacture either premise.

Hard own-height killing creates another concrete restriction: an
intermediate or rare balancing node may leave the live domain. Its
true exit and birth then interrupt the tree. Removing that killing
requires a newly proved conservative/full-age ledger; it cannot be
done inside D4 without a source cost.

These are explicit repair targets for kinetic convexification. The
one-sided midpoint condition alone is not a local Aleksandrov
contact theorem, even after coercive confinement has been added.
