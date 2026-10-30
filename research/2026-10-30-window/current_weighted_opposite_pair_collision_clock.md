# Strictly positive path weights pay the opposite-pair collision clock

Date: 2026-10-30. Author: /root/sharp_current.
Status: new auxiliary theorem, author reconstructed; independent audit
requested. It proves a weighted CROSS-clock and continuous BV cross-ranks,
not the SELF-clock in PCC and not absolute continuity of a rank path.

Frozen inputs: SCL4, sharp_profile_conditional_logarithmic_separation.md,
Git blob 766c76142ace8a00585203303dc942847864ab49; SFC,
rank_sharp_pair_finite_crossings.md, 139bace0481dccc02c119bf866fb999184969295;
PCT, pair_crossing_rank_trace_budget.md,
4496347fca0cc83cc55134fe1ed5e38ebd7a7ae0; and PCC,
coupling_pathwise_collision_clock_rank_criterion.md,
4af8c18e370aa9efa79149d34116546cb4009f0b. These files were read in full.

## WOC1. The actual pair and the claim

Let Q_0,Q_1 be the two normalized opposite-tag limiting path laws on a
fixed positive-age compact interval J=[a,b], of length T>0. This note uses
the original one-dimensional kinetic coordinates X'=V, without an OU
drift. Each original actual velocity has its even stable predictable
compensator, with fixed upper bound Lambda and order 0<sigma<2. Take
their independent product only when a stochastic estimate is used.
Set p=1+sigma and

    Y=X^0-X^1,                 W=V^0-V^1,
    D=inf_(t rational in [a,b), and t=b)
                    (|W_t|+|Y_t|^(1/p)).

SCL4 supplies, for EVERY coupling pi of Q_0,Q_1,

    pi(D<exp(-R)) <= C_0/R,       R>=R_0.             (WOC1.1)

In particular D>0 under the independent actual pair. This is an extra
sharp-family input, not a property asserted for arbitrary tagged laws.

There exist Borel terminal path weights 0<w_i<=1, strictly positive
Q_i-almost surely, such that

    E_(Q_0 tensor Q_1)[w_0 w_1 sup_(e>0)
                  int_J phi_e(Y_t)dt] <infinity,      (WOC1.2)
    E_(Q_0 tensor Q_1)[w_0 w_1 sup_(e>0)
                  int_J phi_e(Y_t)|W_t|dt] <infinity. (WOC1.3)

Here phi_e is the centered Gaussian density of standard deviation e.
The weights may depend on entire paths. They are used only in ordinary
integration and CDF identities; no changed-law compensator is asserted.

Consequently, for

    H_i^w(t,x)=E_(Q_i)[w_i 1_(X_t^i<=x)],

the opposite cross-rank t -> H_1^w(t,X_t^0) is continuous and BV for
Q_0-almost every actual path, and conversely with the two roles switched.
The weighted expected total variations are finite. Strict positivity of
the weights preserves all original almost-sure statements and spatial
support. None of these conclusions supplies a physical-time density for
the variation measure.

## WOC2. A uniform Gaussian clock on a phase-clearance event

Fix 0<d<=1 and put delta=d/16. Under the actual independent product law,
the relative velocity is a pure-jump martingale in the localized sense,
with even stable upper bound 2Lambda. Split it on J as

    W_t=W_a+M_t^delta+J_t^delta,

where M^delta is the compensated sum of jumps of size <=delta, started
at zero, and J^delta is the uncompensated larger-jump sum. Evenness makes
the annular compensation drift zero. Then

    E <M^delta>_J <= C T delta^(2-sigma),
    E N_J^delta <= C T delta^(-sigma).              (WOC2.1)

Partition M^delta at successive exits from its delta-ball around the
last partition value. SFC3's orthogonality argument gives

    E N_M^delta <= C T delta^(-sigma).              (WOC2.2)

Interlace these exits with the larger-jump times. On each resulting
open interval the range of W has diameter at most 2delta=d/8. The total
number of intervals is at most N_M^delta+N_J^delta+1. Endpoint times do
not affect a dt integral. No full velocity first moment is used.

On {D>=d}, right continuity extends the phase-clearance inequality to
every actual time. Set r=(d/2)^p. If one such open interval meets
{|Y|<r}, then at that point |W|>d/2. Throughout that interval the range
bound implies one fixed velocity sign and |W|>=3d/8. Hence Y is strictly
monotone there and the one-dimensional substitution formula gives

    int_interval phi_e(Y_t)dt <= C/d

for EVERY e>0. If the interval never meets {|Y|<r}, use instead

    sup_(e>0, |y|>=r) phi_e(y) <= C/r.

Adding all intervals proves the pathwise bound on {D>=d}

    sup_e int_J phi_e(Y_t)dt
      <= C d^(-1)(N_M^delta+N_J^delta+1)+C T d^(-p).

Taking expectation, and using p=1+sigma, yields

    E[1_(D>=d) sup_e int_J phi_e(Y_t)dt]
      <= C[d^(-1)+T d^(-1-sigma)].                 (WOC2.3)

All suprema can equivalently be taken over positive rational e, since
the bounded-interval clock is continuous in each fixed e>0. Thus they
are measurable. This estimate is the new direct collision-clock use of
the SFC oscillation partition; it is stronger than counting exact zeros.

## WOC3. The all-coupling tail gives small separate vertex covers

The following elementary measurable matching lemma is useful. Let P,Q
be probabilities on countably generated standard Borel spaces. Suppose
B is a countable union of measurable product rectangles and

    sup_(pi coupling P,Q) pi(B) <= epsilon.

Then there exist measurable E,F with

    P(E)+Q(F)<=2 epsilon,
    B subset (E x Omega_1) union (Omega_0 x F)
                modulo P tensor Q null sets.        (WOC3.1)

Proof. Approximate B increasingly by finite unions B_n of its product
rectangles. The finite partitions generated by these rectangles reduce
maximization of pi(B_n) to a finite bipartite matching problem, with
vertex capacities the cell probabilities. Its finite linear-program
dual gives 0<=a_n,b_n<=1 with

    a_n(omega_0)+b_n(omega_1)>=1_(B_n),
    int a_n dP+int b_n dQ<=epsilon.

The bounds by one follow by truncating a nonnegative dual potential at
one. Pass to a weak-star convergent subsequence in the two L-infinity
unit balls; L1 separability makes the bounded weak-star compact sets
metrizable here. For each fixed m the inequality with 1_(B_m) persists
in L-infinity(P tensor Q): pairing a_n+b_n with an arbitrary L1 product-
space function reduces to its two L1 marginals. Thus a+b>=1_B product-
almost everywhere, with the same integral bound. Set E={a>=1/2} and
F={b>=1/2}. Markov's inequality proves (WOC3.1). No assertion about an
exceptional set under every singular coupling is needed.

For B_R={D<exp(-R)}, the rectangle hypothesis holds. At each of the
countably many evaluation times the strict inequality in the two phase
coordinates is an open subset of a finite-dimensional product, hence a
countable union of product open boxes. Pull these boxes back by the two
Borel evaluation maps and take the countable union over times.

Choose an increasing sequence R_n, n>=1, with R_n>=R_0 and
C_0/R_n<=2^(-n-3); for example R_n=max(R_0,8(C_0+1)2^n) works.
Apply WOC3.1 and obtain E_i^n with

    Q_0(E_0^n)+Q_1(E_1^n)<=2^(-n-2),
    {D<exp(-R_n)} subset
           (E_0^n x Omega_1) union (Omega_0 x E_1^n)
                 modulo Q_0 tensor Q_1 null sets.   (WOC3.2)

By Borel--Cantelli each path belongs to only finitely many E_i^n. Let

    L_i=sup{n>=1: path belongs to E_i^n},

with empty supremum zero. Then L_i<infinity almost surely, and outside
one product null set, for N=max(L_0,L_1),

    D>=exp(-R_(N+1)).                               (WOC3.3)

This step genuinely uses the uniform ALL-coupling tail. Mere finiteness
of D under the independent product would not in general supply such
separate weights: an arbitrary finite kernel on a product can have
nonintegrable diagonal singularities under every positive product weight.

## WOC4. Construction of the strictly positive weights

Fix b_*>1+sigma and define

    u_i=exp(-b_* R_(L_i+1)),
    B_i=sup_(t in J)|V_t^i|,
    w_i=u_i/(1+B_i).                                (WOC4.1)

Cadlag paths on a compact interval give B_i<infinity almost surely.
Thus all these weights are strictly positive. On {max(L_0,L_1)=n},
at least one u_i is at most exp(-b_*R_(n+1)), and WOC3.3 supplies the
corresponding phase clearance. Therefore WOC2.3 gives

    E[u_0u_1 sup_e int_J phi_e(Y_t)dt]
      <= C sum_(n>=0) exp(-b_*R_(n+1))
              [exp(R_(n+1))+T exp((1+sigma)R_(n+1))]
      <infinity.                                    (WOC4.2)

Replacing u_i by the smaller w_i proves WOC1.2. Moreover

    (B_0+B_1)/[(1+B_0)(1+B_1)]<=2.

Since |W_t|<=B_0+B_1, (WOC4.2) also proves WOC1.3. Every stochastic
estimate used the unweighted actual independent product, followed by
pointwise domination. Future-dependent weights were never used as a
new physical law.

## WOC5. Continuous BV opposite ranks, with the exact limit justified

The weighted one-time spatial measures are weakly continuous in t:
the weight is fixed, X is continuous, and bounded convergence applies.
PTC makes each original positive-age spatial marginal nonatomic; a
positive bounded weight preserves this fact. Their weighted CDFs are
therefore jointly continuous in (t,x), by uniform convergence of CDFs
under weak convergence to a nonatomic limit. Their total masses are
constant, so there is no normalization issue.

Let Phi_e'=phi_e be the Gaussian CDF and set

    H_(1,e)^w(t,x)=E_(Q_1)[w_1 Phi_e(x-X_t^1)].

Because E[w_1 B_1]<=1, differentiating smooth tests is justified. Along
an observed path with finite B_0,

    d/dt H_(1,e)^w(t,X_t^0)
       =E_(Q_1)[w_1 phi_e(Y_t)(V_t^0-V_t^1)]

for almost every t. WOC1.3 bounds the w_0-weighted expected total
variation uniformly in e. Joint CDF continuity and compactness imply
that H_(1,e)^w(t,X_t^0) converges UNIFORMLY on J to H_1^w(t,X_t^0)
for each continuous bounded observed path. Lower semicontinuity of
one-dimensional total variation and Fatou give

    E_(Q_0)[w_0 TV_J(H_1^w(t,X_t^0))]<infinity.

Strict positivity of w_0 makes the rank BV under the original law as
claimed. The reverse direction is identical. These statements do not
differentiate a nonsmooth CDF along an occupation-singular path.

## WOC6. Why this is not PCC and does not yet exclude a tag

PCC3 requires the SELF-clock of one untagged occupation, so that the
Gaussian convolution identity yields an L2 density for a strictly
positively weighted version of that SAME occupation. WOC only pays the
opposite-color cross term. The two self terms are not bounded by it.

The inherited PCT4 diagnostic makes this distinction exact. Let nu be
a nonatomic singular probability with full support and finite moments;
take X^0_t=A, V^0=0 and X^1_t=B+t, V^1=1, with independent A,B~nu.
Opposite phase clearance is at least one under EVERY coupling, and

    sup_e int_J phi_e(A-B-t)dt <=1

pathwise. The Rice clock is the same. Both currents are finite Radon
normal currents satisfying their exact free transport equations, the
spatial occupations are mutually singular, and the opposite conditional
crossing-time law is a translate of the singular nu. The cross-ranks
are continuous singular BV. Every strictly positive separate path
weight preserves this conditional singularity. Thus even the strongest
possible version of WOC's cross-clock bound does not imply time AC.

This is the already audited K=0 PCT4 diagnostic, not a new stable-class
counterexample. It lacks the positive stable jump production. WOC's
positive theorem, in contrast, retains actual independent stable laws
and uses the sharp all-coupling separation. What remains is a genuinely
stronger consequence of that stable production: either conditional
absolute continuity/uniform integrability of the crossing variation,
or a SELF-clock estimate, or another valid rank/transport chain rule.
The original full Holder target remains open at this interface.
