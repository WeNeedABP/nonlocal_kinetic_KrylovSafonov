# Two physical jumps force a natural-clock cost for affine-hyperplane returns

Date: 22 November 2026. Author: `/root/original_communication`.
Identifier: **THC35**.
Status: **proved auxiliary all-dimensional clock test;
independent audit requested**.

In every dimension, two separated physical jump times give a full-rank
map from their two velocity marks to the terminal position and velocity.
The resulting product rectangle cannot fit an arbitrary affine velocity
hyperplane chosen as a Borel function of the NEW position. A full stable
auxiliary excursion that returns close to that hyperplane must pay a
quantitative natural clock. At the physical stable width the lower cost
has the same diverging scale factor as GRC35's one-dimensional graph test.

Away from that width there is an essential additional factor h/ell^sigma.
It is retained below. No arbitrary-width hyperplane exclusion, native
hyperplane concentration, or solution of the target is claimed.

## 1. Inputs, antecedents, and exact statement

Use the full point-well potential of GRC35,
`challenge_arbitrary_velocity_graph_returns_require_natural_clock.md`,
exact **c56ef78f530b83fc46c6ff0e57475fa60139713b**, independently audited
at **0052a43da680709c51b63d2578f39c96c1581e1f**. Its inputs are FGC35,
**cc170f7583048cdc4f324f43def46a08bae7d861**, and PFS35,
**e6e7d7e7ba2016e4ef3cd54a944e960fb71bff12**. The new part here is the
all-dimensional two-jump rectangle and its hyperplane consequence.

Fix d>=1, 0<sigma<2, and the constant isotropic symmetric reference
velocity process J with Levy measure c_ref |w|^(-d-sigma)dw, c_ref>0.
Every auxiliary below has predictable increment-even full row between
fixed positive multiples lambda_*,Lambda_* of that same stable measure,
zero symmetric-truncation drift, and no continuous martingale component.
It may otherwise depend arbitrarily on its actual past.

There are structural p in (0,sigma), A,c,C>0, with sigma-p<1, such
that the following statement holds. Take N>=1, physical duration h>0,
T=Nh, tube halfwidth eta>0, and R>0. Put

    ell=max(10^5 eta,A h^(1/sigma)),       ell<=R/10^5. (TH1)

Each actual cycle starts live, runs the exact reference kinetic process
for h calendar units unless the whole experiment truly terminates,
then runs a pure velocity auxiliary excursion with calendar and X frozen.
At the beginning of physical cycle j, specify Borel functions

    n_j:R^d->S^(d-1),       b_j:R^d->R,              (TH2)

using the past but not that interval's future noise. On every successful
auxiliary return at the newly observed position X_j, suppose

    |n_j(X_j).V_out,j-b_j(X_j)|<=eta.                (TH3)

All other endings are true terminations at actual receivers. Let C_N be
completion of all N cycles, F_N its complement, and U_aux the actual
total auxiliary time. Then

    E U_aux
      >=c T (h/ell^sigma)(R/ell)^(sigma-p) P(C_N)
                                      -C R^sigma P(F_N). (TH4)

The normals and offsets need not be continuous, bounded in offset, or
predictable as a single velocity target before X_j is observed. The
entire Borel fields in TH2 must be specified before the physical noise.
The same statement covers returns to any lower-dimensional affine set
for which one such Borel unit normal and offset have been specified.

## 2. A full-rank two-jump rectangle

There is a structural delta0>0 (one may take 10^(-3)) such that the
uninterrupted reference law from any (x,v) dominates Lebesgue measure
with density at least

    c h^(2-d) ell^(-2d-2sigma)                       (TH5)

on the product of balls

    X in B_(delta0 h ell)(x+hv+h ell e1),
    V in B_(delta0 ell)(v+2ell e1).                 (TH6)

Only this local product minorant is asserted. No rough-row terminal
density theorem is imported.

Split J at the mark cutoff ell/100 into an independent symmetric
small-mark martingale M and a finite large-mark Poisson process.
The truncated second moment gives

    E sup_(s<=h)|M_s|^2<=C h ell^(2-sigma).

After enlarging A in TH1, the event

    sup_(s<=h)|M_s|<=delta0 ell                       (TH7)

has probability at least 1/2. Its integrated position perturbation has
norm at most delta0 h ell. Also the probability factor for no unwanted
large mark is bounded below, because h ell^(-sigma)<=A^(-sigma).

Condition on any small-mark path in TH7. Require exactly one large
jump in each of the separated time windows

    s1/h in [0.20,0.21],       s2/h in [0.79,0.80],

and no other large mark. The ordered (s1,s2,w1,w2) subdensity is

    exp[-h nu{|w|>ell/100}]
       c_ref^2 |w1|^(-d-sigma)|w2|^(-d-sigma)
                                      ds1 ds2 dw1 dw2. (TH8)

For fixed s1,s2 the terminal map is

    V_h=v+M_h+w1+w2,
    X_h=x+hv+int_0^h M_r dr+(h-s1)w1+(h-s2)w2.

Its absolute 2d-dimensional mark Jacobian is

    |s2-s1|^d,                                      (TH9)

between structural multiples of h^d. To check that all points of TH6
are covered uniformly, set a_k=1-s_k/h and subtract the small path.
The two inverse marks solve

    w1+w2=B,       a1 w1+a2 w2=A,
    w1=(A-a2 B)/(a1-a2),       w2=B-w1.

Here A is within 2delta0 ell of ell e1, B is within 2delta0 ell of
2ell e1, a1 in [0.79,0.80], a2 in [0.20,0.21], and
a1-a2 in [0.58,0.60]. At the center the two marks are between
0.96ell e1 and 1.04ell e1; their perturbations are bounded by a fixed
multiple of delta0 ell. In particular both have norms in [0.9ell,1.1ell]
when delta0=10^(-3), and both exceed the cutoff.

Divide TH8 by TH9 and integrate over the two time windows, each of
length 0.01h. This gives TH5 conditional on every TH7 path. Averaging
over TH7 retains a structural factor. The rectangle's total mass is
at least c h^2 ell^(-2sigma), as its phase volume is a structural
multiple of h^d ell^(2d).

In d>=2 a single jump would not suffice for arbitrary hyperplanes:
after fixing its receiving X, its remaining possible V lie on a ray.
A normal depending on X can be perpendicular to that ray. The two
independent marks in TH9 remove precisely that rank defect.

## 3. One-dimensional gap tests remain legal in every velocity dimension

For the auxiliary row bounds, GRC/PFS supply a smooth nonnegative
point-well function g_(R,eta):R->R with

    0<=g<=C R^sigma,       g=0 on [-eta,eta],
    g(z)>=c R^(sigma-p)min(|z|,R)^p for |z|>=4eta,
    L_a^(1) g>=-C                                    (TH10)

for every even one-dimensional row in the required fixed stable bounds.
Constants depend on the structural bounds but not on R,eta or a
translation of the well. Its flat tail retains the full outer generator.

For any fixed unit n and offset b, the d-dimensional test

    v -> g_(R,eta)(n.v-b)                            (TH11)

has full generator at least -C for every allowed auxiliary row. Indeed,
integrating the d-dimensional stable measure over n-perpendicular
coordinates projects it onto a constant multiple of |s|^(-1-sigma)ds.
For a general bounded even row, the resulting one-dimensional coefficient
lies between the corresponding multiples of lambda_* and Lambda_*.
The change w->-w preserves its increment evenness. One can apply even
pairing directly, so no projection-induced truncation drift is inserted.
The constants are uniform in n and b.

At the auxiliary start, its new X_j is known and frozen. Therefore
TH11 with n=n_j(X_j), b=b_j(X_j) is a legitimate fixed test throughout
that actual excursion, even though these values were not known before
the physical noise.

## 4. No new-position hyperplane can capture the physical rectangle

For ANY Borel n:R^d->S^(d-1), b:R^d->R, TH5--TH10 imply

    E g_(R,eta)(n(X_h).V_h-b(X_h))
                    >=c h^2 R^(sigma-p)ell^(p-2sigma). (TH12)

For each fixed X in the first ball of TH6, consider its V ball of
radius r=delta0 ell centered at v+2ell e1. Of the two centers obtained
by adding +/-rn(X)/2, at least one has distance at least r/2 from the
hyperplane. The ball of radius r/8 around that center lies inside the
original V ball and has distance at least 3r/8 from the hyperplane.
Its volume is a fixed positive fraction of the V-ball volume.

TH1 ensures that this distance exceeds 4eta and that ell is below
the cap scale R. TH10 therefore gives a payoff at least
c R^(sigma-p)ell^p on that subset. If the hyperplane is much farther
away, the positive plateau of g gives the same lower bound. Integrate
the uniform density TH5 over these V subsets and the full X ball.
This proves TH12 without a conditional density assumption on a rough
law or any regularity of n,b.

The numerical constants 10^5 in TH1 can be enlarged if needed for the
fixed delta0 and point-well constants. Only structural constants change.

## 5. Auxiliary clock, soft returns, and the single true-failure debit

The smooth bounded test TH11 has generator at least -C, so stopped
Dynkin on an actual auxiliary excursion gives

    E G_start<=E G_end+C E(duration).                (TH13)

If expected duration is infinite, the clock lower bound is automatic.
Otherwise localization and bounded convergence give TH13 at its true
return or exit, preserving its actual terminal value. A successful
return satisfying TH3 has G_end=0.

At every live physical birth, condition on its past and its already
specified Borel fields. TH12 applies to the fresh uninterrupted physical
endpoint. If the law exits physically before that endpoint, charge its
entire bounded virtual payoff to that ONE physical failure. If the
following auxiliary fails, its terminal payoff is bounded by C R^sigma.
These are disjoint first-failure alternatives for the whole experiment.
Thus

    c h^2 R^(sigma-p)ell^(p-2sigma)
                        sum_j P(live physical birth j)
           <=C E U_aux+C R^sigma P(F_N).

On C_N all N births are live. Substitution T=Nh proves TH4. There is
no N-fold terminal debit and no conditioning on completion in the
choice of a row, graph field, or future reference increment.

Without hard TH3, retain the literal successful-return violation count

    Q_bad=E sum_(successful returns j)
                    1_(|n_j(X_j).V_out,j-b_j(X_j)|>eta).

The same proof gives

    E U_aux
      >=c T(h/ell^sigma)(R/ell)^(sigma-p)P(C_N)
                         -C R^sigma Q_bad-C R^sigma P(F_N). (TH14)

No arbitrary endpoint trace is assumed in this statement.

## 6. Literal operational-Poisson corollary at the intrinsic width

Use an OPR35 or IPB35 experiment with physical mean h and fixed
calendar horizon T. Its physical intervals are exact reference pieces
until a true exit, and its auxiliaries freeze t,X. Fix deterministic
Borel fields n(t,x) in S^(d-1) and b(t,x) in R before the experiment,
and define the actual operational error

    E_plane(eta)=E int_0^U
                    1_(|n(t_u,X_u).V_u-b(t_u,X_u)|>eta)du. (TH15)

Use only full physical lengths in [h,2h]. For each such interval,
expose its length s only for the calculation. Its endpoint fields
are the fixed functions n(t+s,x),b(t+s,x), known before that interval's
noise under this conditioning. The policy does not inspect future s.
The rectangle and payoff estimates hold uniformly for s in [h,2h]
after enlarging A in TH1.

Operational Campbell pays every actual noninitial physical-return
observable with its exact factor h. The same count argument as OPR
(a fixed positive fraction of the first floor(T/(8h)) independent
physical lengths are in [h,2h], and their sum is below T except with
probability C exp(-cT/h)) gives

    E U_aux
      >=c T(h/ell^sigma)(R/ell)^(sigma-p)
                    [P(calendar completion)-C exp(-cT/h)]
           -C(R^sigma/h)E_plane(eta)-C R^sigma P(true failure). (TH16)

The clipped last physical interval is omitted from the positive credit;
its complete original terminal height is still retained in its own
source ledger. Auxiliary durations may be independent, matched, or
stopped as long as the stated phase-return Campbell bound and row
premises are actually available; this corollary invokes that bound
only for OPR/IPB, not automatically for matched-duration BPC.

If eta<=c0 h^(1/sigma) for a fixed sufficiently small c0, then
ell=A0 h^(1/sigma) with a structural A0. Taking R=Q h^(1/sigma) gives

    E U_aux
      >=c T Q^(sigma-p)
                    [P(completion)-C exp(-cT/h)]
                  -C Q^sigma E_plane(eta)-C Q^sigma h P(failure), (TH17)

for sufficiently large Q. A family with bounded auxiliary clock,
positive completion probability, h->0 and E_plane(c0 h^(1/sigma))->0
is therefore impossible: choose Q->infinity sufficiently slowly that
Q^sigma[E_plane+h]->0. The constants are uniform in the Borel plane
fields and all admissible auxiliary feedback.

## 7. Exact native interface still missing

Normal-current singular-part arguments can produce affine velocity
hyperplanes in a LIMITING occupation disintegration. They do not give
TH15 tending to zero at the ACTUAL physical width h^(1/sigma), nor a
rate that pays the debit in TH16. This note does not supply that missing
matched-scale concentration. It extends the existing clock test to the
right all-dimensional geometry if that premise is obtained separately.

For a larger width ell>>h^(1/sigma), the extra h/ell^sigma in TH4,
TH14 and TH16 can tend to zero. Removing it would falsely treat a
two-jump event as a one-jump event. In particular the stronger arbitrary-
width one-dimensional graph conclusion of GRC is not asserted for
arbitrary position-dependent hyperplanes in higher dimension.

