# Finite-annulus scalarization: paid law change and the missing uniform tag rate

Date: 2026-10-30. Author: `/root/coupling`.
Status: complete reduction and failed diagonal identified; no closure
of the unrestricted target is claimed.

Exact sources: TSC, `binary_two_sided_sign_curvature_reduction.md`,
`1e1aabb824239c92006303a1ae982093520012d7`, with independent audit
`coupling_audit_two_sided_sign_curvature.md`,
`622666d763282c2a0ae34e09a65b200db2a9bc56`; OLU,
`binary_original_law_spatial_tag_upgrade.md`,
`dff516979027fa63cb85d0d789f7e5fd17514f06`.
The exact TSC3--6 and OLU1--2 proofs were reread for this note.
The alpha-rate obstruction was identified independently by
`/root/binary_current`; the fixed-delta classifier-transfer variant
below was proposed by `/root` and reconstructed here.

## FAS1. A genuine scalar-large-mark change of law

On a fixed horizon let Q_alpha be TSC's actual controlled law. Write
k^Q for its even predictable row, taking values in fixed bounds
[lambda_*,Lambda_*], and let A be its continuous increasing compensator.
The paid premises are

    E_Q A_T<=C alpha,       E_Q A_T^2<=C alpha,
    dA >=c int |D_w U_alpha|nu(dw)dt,
    U_alpha+e_I A is a true square-integrable martingale,
    e_I=1-2I.

Fix a scalar c_* in the same ellipticity interval and 0<delta<=1.
Change only marks |w|>delta by the likelihood ratio

    gamma(t,w)=c_*/k^Q_t(w) for |w|>delta, and 1 otherwise.

The ratios are bounded above and away from zero. Their changed mark
region has deterministic rate at most C delta^(-sigma). The stochastic
exponential Z is therefore a true positive L2 martingale, with

    E_Q Z_T^2<=exp(C T delta^(-sigma)).                (FAS1.1)

Its log has finitely many actual jump terms and a finite compensator.
It is strictly positive, and its conditional initial expectation is
one. Thus P_(alpha,delta)=Z_T Q_alpha has the SAME initial tagged law.
Its actual row is

    k^P_t(w)=k^Q_t(w) 1_(|w|<=delta)
                              +c_* 1_(|w|>delta).     (FAS1.2)

Evenness makes the symmetric-truncation drift correction zero.
The phase path is unchanged, X'=V still holds, and the stable bounds
remain fixed. Both finite-horizon path entropy directions are bounded
by C T delta^(-sigma), by the bounded-ratio entropy integrals. None of
these comparison constants is uniform as delta decreases to zero.

## FAS2. The one-field drift transfers, but its alpha rate degrades

Under P the martingale part of U acquires the finite-annulus drift

    dJ_t=int_(|w|>delta) Delta_w U_alpha
                                  (c_*-k^Q_t(w))nu(dw)dt.

Pairing w and -w gives one half of the corresponding centered second
difference integral. TSC's intervalwise pathwise domination therefore
gives TV(J)<=C A_T. This identity follows first after bounded
localization from the likelihood product rule, then by the absolutely
integrable full curvature clock. It is not a forward-generator
comparison on arbitrary tests.

Consequently under P,

    U_alpha=U_alpha(0)+N^P+B^P,
    TV(B^P)<=C A_T,
    E_P A_T<=C exp(C T delta^(-sigma)) sqrt(alpha)
                                      =:eta_(alpha,delta). (FAS2.1)

N^P is initially a local martingale. The uniform sharp range estimate
and the actual stable upper bound still give an O(alpha) L2 norm of
the maximal overshoot under P, independently of delta. Together with
E_P TV(B^P)<infinity, this makes N^P a class-D true martingale: its
path supremum is bounded by an integrable variable formed from the
field supremum and the finite-variation supremum.

The initial deficit is unchanged. Taking expectations of
Y=I+e_I U, and comparing it with the clipped nonnegative deficit,
gives

    sup_(t<=T) E_P |clip(U_alpha(t,Z_t))-I|
                              <=C[alpha+eta_(alpha,delta)]. (FAS2.2)

This conclusion does not require an unproved L2 transfer of the
martingale bracket. A slowly shrinking cutoff can make the new error
vanish. For example delta^(-sigma) a sufficiently small multiple of
log(1/alpha) makes the right side tend to zero.

The corresponding actual laws have scalar weak limits along that
diagonal: for every compact C2 phase test, the generator discrepancy
from c_* is at most C||D_v^2 phi|| delta^(2-sigma). Stable controlled
compactness and this uniform test error identify the limiting velocity
generator with the scalar stable generator, in the retained tagged
filtration. This is a statement about fixed smooth tests.

## FAS3. Why these vanishing errors do not identify a tag in that limit

OLU's spatial classifier uses the two levels

    epsilon=alpha s/(16(1+sigma)),       h=exp(-s).

Its fixed-s receiver-to-classifier payment divides the receiver
deficit by alpha s. With an approximate martingale whose expected
variation is eta, the capped optional-sampling identity has an
additional cost at most n eta. Indeed compare its value at each
of the first n recorded times with the terminal value and bound
each intervening drift by its total variation. The terminal
overshoot and receiver-overshoot payments remain O(alpha), by the
uniform stable bounds. Thus the analogue of OLU2.2 contains

    C(1+R)^(d+sigma)(n+1)
                          [alpha+eta]/(alpha s),      (FAS3.1)

in addition to the same velocity, count, and Gaussian tails.

The available estimate FAS2.1 does NOT bound eta/alpha uniformly.
It is only of square-root-alpha order even at fixed delta. Therefore
an o(1) deficit and scalar smooth-test generator convergence do not
justify the fixed-s tag limit. This is a failure of the proved bound,
not a lower bound on the actual error or a claim that no sharper
transfer could hold.

Choosing s=s_alpha tending to infinity so fast that FAS3.1 is small
does not repair the argument. It gives a moving Gaussian observation
scale h_alpha tending to zero. Weak convergence of the phase laws
does not identify classifiers oscillating below that moving scale.
OLU's valid order is alpha to zero at FIXED s, followed by s to
infinity. Its Gaussian smoothing continuity is a fixed-scale result.
No uniform total-variation overlap at the moving scale is available.

The path entropy bounds in FAS1 by themselves do not restore the
required alpha rate: the known A bounds are first and second moments,
not a suitable uniform exponential moment giving E_P A=O(alpha).
No such entropy improvement is asserted here.

## FAS4. A different, valid fixed-delta tag transfer

For EACH FIXED delta, a stronger use of the existing Q classifier
avoids substituting the degraded source into FAS3. TSC's Q source
has expected variation O(alpha). The capped optional-sampling
argument just given therefore supplies OLU's Q fixed-scale
classification estimate with unchanged structural constants:

    Q-classifier error at h=exp(-s) <=C eta_s,
    eta_s=[ell(s)/s]^theta0 ->0,

for s sufficiently large and alpha s<=1+sigma. This is the exact
classifier built from the common sharp field and its initial bit;
it need not be the optimal classifier under P.

Add independent observation time and Gaussian noise to both laws.
The likelihood is still Z_T. Cauchy--Schwarz and FAS1.1 give

    P-error of that same classifier <= C_delta sqrt(eta_s),
    C_delta= C exp(C T delta^(-sigma)).                (FAS4.1)

The optimal P Bayes risk is no larger. Its initial tag masses are
unchanged. For fixed delta, first take the tagged alpha weak limit
at each fixed Gaussian scale, using OLU's fixed-scale smoothing
continuity; then let s tend to infinity. This produces a nontrivial
immutable spatial tag for a limiting actual law whose marks above
delta have the constant scalar multiplier c_* and whose smaller
marks retain an arbitrary bounded even predictable multiplier.

The constant C_delta is finite for each fixed delta, so this statement
is stronger than merely obtaining a vanishing moving-scale deficit.
It still supplies no delta-uniform classifier modulus. Sending delta
to zero AFTER obtaining these tagged laws does not automatically
retain their tag in the scalar weak limit. That is the same missing
uniformity at a different stage, not a completed diagonal argument.

## FAS5. Exact continuation obligation

A useful next action would be to prove a tag-exclusion or communication
theorem for actual laws with a constant scalar row on |w|>delta and
arbitrary uniformly stable even control below delta, at one fixed
delta. FAS4 would then contradict the sharp-family construction.
Alternatively one could prove a delta-uniform fixed-scale classifier
estimate, a genuinely adequate strong overlap estimate, or an
alpha-preserving source transfer in FAS2.

No such theorem is proved here. Constant large marks alone are not
treated as phase density or communication. For classical bounded
solutions, replacing arbitrary marks above a fixed delta changes the
equation by a bounded source of size C delta^(-sigma)||f||infinity;
thus a regularity theorem for this small-mark class would itself
address the principal unrestricted difficulty. The full target
remains open.
