# Entropy-controlled many-copy log-spread production

Date: 2026-10-25. Author: `/root/fresh_projected_mechanism`, with the
many-copy logarithmic proposal of `/root` and the MLS proof by
`/root/uniform_switching`. `/root/backward_coupling` independently supplied
the same Fenchel remainder calculation before the requested whole review.
Status: complete auxiliary lemma, author checked; whole review requested.
No projected occupation or rank-selection estimate is claimed.

## CLE1. Precise generator statement

Use MLS1 notation and its structural N and c:

    R=(epsilon^2+sum_i |V_i-Vbar|^2)^(1/2), Phi=log R,
    a_i(w)=Phi(V+e_i w)-Phi(V), epsilon>0.

The base single-block kernels K_i(w)=k_i(w)|w|^(-d-sigma) are even and
lambda<=k_i<=Lambda. They may depend on the full predictable configuration.
Let q_i(w)>=0 be arbitrary measurable jump-rate ratios and put

    H(q)=q log q-q+1, H(0)=1,
    E=sum_i int H(q_i(w))K_i(w)dw.

The tilted generator includes precisely the change-of-measure drift, with
no additional imposed drift. Thus, in the usual small-jump compensation
convention, its block drift is int_[|w|<=1] w(q_i-1)K_i, and

    L^q Phi = L Phi + sum_i int a_i(w)(q_i(w)-1)K_i(w)dw.   (CLE1.1)

There are structural theta>0 and c_*>0 such that, whenever E<infinity,
all correction integrals in (CLE1.1) are absolutely convergent and

    L^q Phi >= c_* lambda N R^(-sigma)-theta^(-1) E.       (CLE1.2)

The same assertion holds for kernels retained to |w|<=J on the region
R<=sqrt(1-1/N)J/2. Entropy and tilted drift then use that retained kernel.
There is no lower-ellipticity assertion on killed/dead histories.

## CLE2. Uniform exponential logarithmic remainder

Write a_N=sqrt(1-1/N), t=a_N|w|/R. The triangle inequality in the centered
configuration space, including the fixed epsilon coordinate, gives

    |1-t| <= exp(a_i(w)) <= 1+t.                         (CLE2.1)

Fix theta_0=min(1/2,sigma/2). Uniformly in the configuration, epsilon,
block and 0<theta<=theta_0,

    int a_i(w)^2 exp(theta_0 |a_i(w)|) K_i(w)dw
       <= C(d,sigma) Lambda R^(-sigma).                 (CLE2.2)

Here is a radial majorant proving the claimed uniformity. For t<=1/2,
|a_i|<=C t. For 1/2<=t<=2, its positive part is <=log 3 and its negative
part is <=[-log|1-t|]_+. The resulting majorant is bounded by a constant
times 1+log^2|1-t| |1-t|^(-theta_0), which is integrable since theta_0<1.
For t>=2, the negative part is zero and |a_i|<=log(1+t), giving the
integrable tail log^2(1+t)(1+t)^(theta_0)t^(-1-sigma), since theta_0<sigma.
Near zero the stable radial integral is int t^(1-sigma)dt. Scaling and
1/sqrt(2)<=a_N<=1 prove (CLE2.2).

Taylor's formula therefore gives

    int [exp(-theta a_i)-1+theta a_i]K_i
       <= C Lambda theta^2 R^(-sigma).                 (CLE2.3)

The analogous bound with +theta a_i also holds. This two-sided estimate
is used only to justify absolute convergence; the lower estimate needs
the displayed negative exponential remainder.

## CLE3. Fenchel inequality and compensation

The convex conjugate of H on q>=0 is exp(z)-1. Subtracting the linear
term in q yields, for every real a,

    theta a(q-1) >= -H(q)-[exp(-theta a)-1+theta a].      (CLE3.1)

The two choices of sign also show

    theta |a(q-1)| <= H(q)
       +[exp(theta a)-1-theta a]
       +[exp(-theta a)-1+theta a].                      (CLE3.2)

Thus (CLE2.2) and finite E prove absolute convergence of the correction.
The compensated small-jump drift is well defined by the same argument
with the bounded linear test w on |w|<=1; finite entropy and the finite
base small-jump second moment suffice. Inserting that drift into the
compensated tilted generator cancels its linear compensation difference
and proves (CLE1.1). In particular a nonsymmetric Doob kernel is not
silently treated as even or as having zero drift.

Sum (CLE3.1), integrate, and use the MLS base lower bound to obtain

    L^q Phi >= [c lambda-C Lambda theta]N R^(-sigma)
                    -theta^(-1)E.

Choose theta<=theta_0 with C Lambda theta<=c lambda/2. Then (CLE1.2)
holds with c_*=c/2. For retained jumps, (CLE2.2) only improves and MLS4
supplies the same base lower bound on its stated small-spread region.

## CLE4. Actual-law entropy interface and exact remaining obligations

For a genuine Doob change of law Q associated to a future event of
probability p>0, the predictable jump ratios satisfy the usual entropy
budget

    E_Q int E_t dt <= log(1/p),

with possible initial-information or other nonnegative entropy terms
only reducing the available jump budget. Fixed finite terminal labels
have the weighted total budget sum p_i log(1/p_i). The underlying jump
reference measure must retain the full configuration/mark information;
conditionalization may reduce the entropy by convexity. None of these
identities introduces independent copies after conditioning.

On a stopping/localization interval where Dynkin's identity and integrable
logarithmic endpoints are justified, CLE1.2 consequently gives

    c_* lambda N E_Q int R_t^(-sigma)dt
       <= E_Q[Phi(V_end)-Phi(V_start)]
                         +theta^(-1) E_Q int E_t dt.   (CLE4.1)

For retained jumps restrict the interval to R<=a_N J/2. Formula (CLE4.1)
is a conditional consequence with its endpoint hypotheses stated, not an
unconditional occupation theorem. Starting with coincident velocities
leaves Phi_start=log epsilon, whose negative value diverges as epsilon
vanishes. Relabeling copies by current spatial ranks also creates
transport/rearrangement terms not present in the velocity jump generator.
Neither the endpoint problem nor those rank-selection terms is paid by
this note. Its new conclusion is precisely that arbitrary finite-entropy
Doob tilting preserves positive many-copy spread production up to its
ordinary relative-entropy cost, without an independent inverse-spread
assumption and without suppressing the induced drift.
