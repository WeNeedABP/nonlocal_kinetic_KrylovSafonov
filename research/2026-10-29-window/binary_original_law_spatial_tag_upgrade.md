# A sharp failure family retains its spatial tag on the original law

Date: 2026-10-29. Author: `/root/binary_current`.

**Status:** written actual-law strengthening of LSP; author reconstructed;
independent review requested. The exact unrestricted target remains open.

The new point is a capped-count receiver estimate. One marks a fixed
finite channel and records only its first n jumps, without stopping or
changing the physical process. Optional sampling of the ORIGINAL
unclipped martingale costs O(n alpha); the unrecorded population is
paid by the count tail. This recovers a nontrivial spatial tag on a
limit of the original laws with the ORIGINAL stable constants lambda,
Lambda. No finite-channel suppression or likelihood is used.

## OLU1. Hypotheses and the stopped-count receiver identity

Use the sharp family and all hypotheses in ORT1: the exact original
square-integrable martingale M_t=u_alpha(-t,Z_t), retained initial
binary I, clipped field b_alpha, O(alpha) clipped deficit, O(alpha^2)
squared overshoot, sharp 1+O(alpha) spatial modulus, and one uniform
phase beta moment with 0<beta<min(1,sigma). Both tag masses are
at least p_*>0. The physical multiplier remains in [lambda,Lambda].

Mark ORT1's fixed globally positive even finite channel

    J(w)=j0(1+|w|)^(-d-sigma),       q=integral J<infinity,

and let N_t count its selected jumps. The original law is unchanged.
For an integer n>=1 record only the first n selected jumps. The
unclipped linear deficit d_t^u=I+(1-2I)M_t is a true martingale.
Optional sampling at those stopping times gives

    E sum_(j<=n,tau_j<=T) d_(tau_j)^u
                          =E[(N_T wedge n)d_T^u].     (OLU1.1)

The clipped terminal deficit is bounded and has expectation O(alpha).
Since N_T wedge n<=n, its contribution is at most C n alpha.
The terminal overshoot contribution is at most C alpha by Cauchy--
Schwarz and the uniform second moment of N_T. The positive sum of
receiver overshoots is at most the uncapped O(alpha) sum proved
in ORT3.2. Consequently compensation gives

    E integral_0^T 1_(N_(t-)<n) integral J(w)
       |b_alpha(t,X_t,V_t+w)-I|dw dt
                              <=C(n+1)alpha.          (OLU1.2)

This cap concerns recording only. The phase process and its future
generator continue unchanged after the nth selected jump. In
particular (OLU1.2) is not an estimate under a survival-normalized law.

## OLU2. Original-law spatial classification with a fixed-s rate

Let p=1+sigma and

    m_alpha(t,x)=|B1|^(-1)integral_B1 b_alpha(t,x,a)da.

For |V_t|<=R, J(a-V_t)>=c(2+R)^(-d-sigma) on B1. Binary
absolute averaging and (OLU1.2) therefore give

    E integral_0^T 1_(N_(t-)<n,|V_t|<=R)
               |m_alpha(t,X_t)-I|dt
                     <=C(1+R)^(d+sigma)(n+1)alpha.   (OLU2.1)

The same spatial modulus as in LSP/ORT holds for m_alpha. For
spatial Gaussian observation X_t+exp(-s)G, choose
epsilon=alpha s/(16p), with S0<=s and alpha s<=p. The two level
sets m_alpha<=epsilon and m_alpha>=1-epsilon are separated by
at least exp(-pC1-s/4). The nearest-level-set classifier, which
does NOT observe N, has averaged error bounded by

    C{(1+R)^(d+sigma)(n+1)/s+R^(-beta)+exp(-3s/4)}
                                         +P(N_T>=n). (OLU2.2)

The last term simply pays the discarded count-tail event. The
velocity tail uses the original uniform beta moment. No conditioning
on a rare count event has entered a posterior or changed a law.

The count exponential bound gives, for n>qT,

    P(N_T>=n)<=(e qT/n)^n.

Define

    ell(s)=1+log(2+s)/log(e+log(2+s)).

Choose an integer n(s)<=C_q ell(s) large enough that
P(N_T>=n(s))<=C_q(2+s)^(-2). Such a choice follows from the
displayed Chernoff bound: n log(n/(e qT)) is at least 2 log s
for a sufficiently large fixed multiple of log s/log log s,
once s exceeds a structural threshold. Enlarge constants on the
remaining bounded interval. Optimize
R=(s/(n(s)+1))^(1/(d+sigma+beta)) in (OLU2.2). With

    theta0=beta/(d+sigma+beta)>0,

the result is the ORIGINAL-law risk bound

    R_alpha(exp(-s))
      :=(1/T)integral_0^T E Var(I|t,X_t+exp(-s)G)dt
      <=C[ell(s)/s]^theta0,
      s>=S0,       alpha s<=p.                      (OLU2.3)

The right side tends to zero as s tends to infinity and contains
no growing alpha-dependent factor. For each fixed s, the recording
cap n(s) is fixed before alpha tends to zero. This order is the
essential improvement over ORT's uncapped-count estimate.

## OLU3. Original tagged path/control compactness

For completeness, retain the following joint variables from the
ORIGINAL laws, not from a no-selected-jump reweighting:

    (I_alpha, X^alpha, V^alpha, eta_alpha),
    eta_alpha(dt,dk)=dt delta_(k_t^alpha)(dk).

The control space is

    U={k in L_infinity(m):lambda<=k<=Lambda, k(w)=k(-w)},
    m(dw)=(1 wedge |w|^2)|w|^(-d-sigma)dw.

This is compact metrizable in the weak-star topology because m is
finite and L1(m) is separable. The control-measure space with fixed
time marginal dt is compact. The marker coins and counts need not
be retained: they established the deterministic risk bound on the
original tagged phase law and do not change that law.

The original stable bounds give compact containment from the beta
moment and the stopping-time velocity increment estimate
P(|V_(tau+delta)-V_tau|>r)<=C delta r^(-sigma). They imply
Aldous tightness, and the positions are the continuous transport
integrals. Take a subsequential joint path/control limit with label I.
The initial tag masses and the prescribed common-receiver two-anchor
initial laws are retained; DSC/LSP7 give their positive spatial
separation in the sharp-failure application.

For a compact smooth phase test phi, the controlled generator is

    A^k phi=v.grad_x phi
            +(1/2)integral delta_w^2 phi k(w)nu(dw),

with the reflected transport sign if that convention is used.
It is bounded and jointly continuous in phase and weak-star control.
The normalized second difference is continuous in phase in L1(m).
Under a Skorokhod representation, phase convergence at almost every
time and the atomless control time marginal pass its integrated
generator. Bounded past tests retaining I and the past control
measure pass the martingale identity, as in MRP4. Disintegration
and predictable left-time averages give an actual even barycenter
control in the SAME interval [lambda,Lambda].

Localized coordinate/jump tests identify X'=V, zero symmetric
velocity drift, and the stable compensator. There is no continuous
velocity covariance: the small-jump second-moment rate below r is
bounded by C r^(2-sigma), uniformly in the sequence. These bounds
also exclude fixed deterministic jumps. No uniqueness theorem or
Markov selection is invoked.

## OLU4. Position-only risk passes to the original-law limit

Fix r>0. Let gamma_r be the spatial Gaussian density and define

    p_(alpha,i)(t,y)=E[1_(I_alpha=i)gamma_r(y-X_t^alpha)],
    p_i(t,y)=E[1_(I=i)gamma_r(y-X_t)].

The continuous position coordinates converge under the joint path
limit. Thus the tagged Gaussian densities converge pointwise for
each t,y; equivalently use uniform position-path convergence and
L1 continuity of Gaussian translations. Their total masses over
[0,T] times space converge. Scheffe's lemma gives L1 convergence
of each tagged density on that space.

The exact binary risk is the integral of

    H(p0,p1)=p0 p1/(p0+p1),       H(0,0)=0.

Its two partial derivatives lie in [0,1], so H is Lipschitz in
the sum norm on the nonnegative quadrant. Therefore the risk
converges at every fixed r>0. This uses path compactness; weak
occupation convergence alone would not control temporal oscillation
when time is observed exactly.

For each fixed s the range alpha s<=p eventually holds. Passing
to the limit in (OLU2.3) gives

    R(exp(-s))<=C[ell(s)/s]^theta0 ->0.              (OLU4.1)

Let U be independent uniform time. Adding Gaussian noise is a
Markov channel, while bounded continuous functions are dense in
L2 of the law of (U,X_U). Approximation of E[I|U,X_U] by those
functions proves that the zero-noise risk equals the limit of
the positive-noise risks. Hence E Var(I|U,X_U)=0. A Borel version
of the conditional mean is binary almost everywhere, giving

    I=chi(t,X_t)       for dt times P-almost every point. (OLU4.2)

The tagged spatial occupation measures are consequently mutually
singular and both have positive mass. Their conditional spatial
marginals are singular for almost every fixed time. No assertion
at every exceptional time or selected stopping time is inserted.

## OLU5. One common state coefficient with the original bounds

Let rho_t be the limiting phase marginal. Form the finite measure
on (t,z,w) obtained by averaging k_t(w)m(dw)dt at z=Z_t. Relative
to dt rho_t(dz)m(dw), its density abar(t,z,w) lies in
[lambda,Lambda]. A joint Borel Radon--Nikodym version exists.
Symmetrize in w and extend by any admissible even multiplier on
null base sections.

Since I is already a function of (t,X_t) on occupation measure,
the tagged flux measures are simply 1_(chi(t,x)=i) times that
same uncolored flux. Thus for each smooth compact phase test phi,

    d/dt integral phi d rho_(i,t)
      =integral [v.grad_x phi+L_abar phi]d rho_(i,t),
    rho_(i,t)=1_(chi(t,x)=i)rho_t       for almost every t. (OLU5.1)

Both tagged marginals solve the SAME weak forward equation, with
their respective initial laws and the ORIGINAL ellipticity interval.
This is only a one-time forward-equation statement. The actual
controls may retain history; no common Markov transition semigroup
or uniqueness is claimed.

## OLU6. Scope reconciliation and the remaining target obligation

NBM3 already established an original-law FULL-PHASE noisy risk
bound C/s for the sharp near-binary family. It already made a
finite-copy trace cutoff affordable for the earlier reveal
rectangle. The full-phase trace corollary in ORT is valid but is
not a new removal of that old obstruction.

What is new here is the original-law LINEAR RECEIVER estimate with
a count cap, the POSITION-ONLY fixed-s rate (OLU2.3), and the
resulting original-law spatial-tag compactness conclusion. Earlier
LSP obtained spatial readability after a bounded no-J likelihood,
with lower stable bound lambda/2. This note preserves the original
laws and lambda throughout, at the cost of the logarithmic factor
ell(s) in the spatial risk rate.

The target still requires exclusion of this actual original-law
moving spatial partition, or a quantitative bound on its mixed
positive-age current. Full support alone does not exclude mutually
singular tags, and the common forward coefficient does not by
itself supply a uniqueness or communication theorem.

## Exact dependencies

- `binary_original_receiver_count_trace.md`, blob
  `6f4bb53e0c99b94fac3487e471218befbbbdd5ee`, ORT1--3:
  unclipped optional sampling, overshoot and count estimates.
- `../../sharp_profile_relaxed_martingale_realization_20261027a.md`,
  blob `24bf43568433987c8b6f000bae1ca60d227d8b25`, MRP1--7.
- `../../limiting_spatial_label_partition_20261027a.md`, blob
  `fc5d60fc9df3e06617f88ccbd0804a31ef7549d0`, LSP3--7:
  classifier geometry, information-continuous path compactness,
  readable-tag state averaging and original anchor identification.
- `../../near_binary_uniform_microscopic_copy_budget_20261027a.md`,
  blob `fb6d9edbeccc4dc30efbe578a274903e74ef5add`, NBM2--3 and
  NBM5, for the scope distinction about the already paid phase trace.

All new changes occur in the original-law receiver/count argument.
The exact authoritative mathematical target is unchanged.
