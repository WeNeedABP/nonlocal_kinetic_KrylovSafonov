# Full static carrier derivative and mark-scale cancellation

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: FCD.
Status: **exact finite-channel derivative and construction-specific
parameter gate; independent audit requested**.

FSCAP supplies a finite all-mark carrier and an
\(\epsilon^{4-\sigma}\) positive-current remainder. This note
differentiates the prior-independent FULL carrier. In addition
to copy work it has a signed mark-scale term. That term can
cancel the entire learning derivative, even when the learning
gain is positive. Thus comparing only the powers
\(4-\sigma\) and \(\sigma\) misses an exact part of the action.

## 1. Static experiment and full-carrier notation

Use SCE/FSCAP's fixed latent \((Z,I)\), unchanged common labels
\(0\le q(Z,w)\le M_0\), and both acceptance/rejection flags,
with \(M\ge2M_0\). The latent phase does not move during
learning. The observation is the common copy \(O=C_\tau Z\).
Write
\[
a(\tau)=\epsilon(\tau)\tau^{1/\sigma},\qquad
\alpha_a(w)=\min(1,|w|^2/a^2).
\tag{FCD1}
\]
Here \(\epsilon\) may vary, but is positive and differentiable
on the positive-copy interval being considered.

Let \(Q(s,\tau,a)\) be the Bayes risk after observing every
proposal of the finite Poisson carrier
\(M\alpha_a(w)\nu(dw)\,ds\), and its acceptance/rejection flag.
This is the full channel, without readout-dependent thinning.
It dominates every thinning in FCG's fixed-policy class.

At its current terminal history, let \(G_H(o,w)\) be SCE9's
two-flag incoming gain, computed under that SAME history.
Use expectation over the original output and current history,
and define
\[
A=E_{O,H}\int\alpha_aG_H\,d\nu,\qquad
A_< =E_{O,H}\int_{|w|<a}\alpha_aG_H\,d\nu .
\tag{FCD2}
\]
Both are nonnegative. The exact learning derivative is
\(\partial_sQ=-A\).

## 2. Differentiating a static Poisson experiment

For a signed variation \(\dot\alpha\) with finite
\(\int|\dot\alpha|d\nu\), the derivative at fixed \(s,\tau\) is
\[
\dot Q=-s\,E_{O,H}\int\dot\alpha(w)G_H(o,w)\,\nu(dw).
\tag{FCD3}
\]
One way to check the formula is to add a small independent
Poisson population of proposals. Its one-proposal posterior
risk loss is \(G_H/M\); its proposal intensity is
\(Ms\dot\alpha\,d\nu\). Inserting that proposal at any operational
time is equivalent to inserting it last: conditional on the
static latent phase, the proposal likelihood factors commute.
The usual positive and negative perturbation argument gives the
signed derivative. Finite total carrier mass and bounded losses
justify the limit. This does not differentiate \(q\) in its mark
argument.

The radial weight is continuous at \(|w|=a\), so there is no
moving-boundary atom. Its derivative is
\[
\partial_\tau\alpha_{a(\tau)}
=-2\frac{a'}a\,\alpha_a\,1_{|w|<a}
=-\left(\frac2{\sigma\tau}
             +2\frac{\epsilon'}{\epsilon}\right)
       \alpha_a\,1_{|w|<a}.
\tag{FCD4}
\]
Combining FCD3--4 with the learning derivative gives the full
chain rule
\[
\boxed{
\frac{d}{d\tau}Q(s(\tau),\tau,a(\tau))
=\partial_\tau^{\rm copy}Q-s'A
                  +2s\frac{a'}a A_< .
}
\tag{FCD5}
\]
The last term is positive when the carrier radius increases.
It represents removal of informative small-mark proposals.
The copy derivative is taken with the static channel fixed;
its own posterior populations and full kinetic kernel are
retained. FCD5 does not identify it with an original physical
negative square.

## 3. The two proposed learning-length choices

The carrier mass is
\[
\int\alpha_a\,d\nu=C_{d,\sigma}a^{-\sigma},\qquad
C_{d,\sigma}=|S^{d-1}|
 \left(\frac1{2-\sigma}+\frac1\sigma\right).
\]
Its total expected proposal count is
\(\Lambda=MC_{d,\sigma}s a^{-\sigma}\).

If \(s=\kappa a^\sigma=\kappa\epsilon^\sigma\tau\),
then \(\Lambda=MC_{d,\sigma}\kappa\) is fixed, even for
variable \(\epsilon\), and \(s'/s=\sigma a'/a\). Thus
\[
Q'=\partial_\tau^{\rm copy}Q
       -s'\left(A-\frac2\sigma A_<\right).
\tag{FCD6}
\]
For fixed \(\epsilon\), \(s'=\kappa\epsilon^\sigma\).

If \(s=c\tau\) and \(\epsilon\) is fixed, the same bracket
occurs, but \(s'=c\) and
\(\Lambda=MC_{d,\sigma}c\epsilon^{-\sigma}\).
For variable \(\epsilon\), the additional term is
\[
2c\tau(\epsilon'/\epsilon)A_< .
\tag{FCD7}
\]
These are exact finite-channel identities. The changing mark
distribution is present even when the total count is constant.

## 4. What extracting the original current actually requires

FSCAP3--6, applied to the ORIGINAL posterior, gives
\[
\mathcal T_+
\le \int P(o)\int\alpha_a(w)G_0(o,w)\,\nu(dw)\,do
     +C\epsilon^{4-\sigma}R(\tau)/\tau ,
\tag{FCD8}
\]
where \(\mathcal T_+=\int P\int(T_w)_+d\nu\) and
\(R(\tau)=\operatorname{Risk}(I\mid O)\).
The no-proposal branch of the full history has mass
\(e^{-\Lambda}\) and keeps that original posterior unchanged.
Consequently
\[
\mathcal T_+
\le e^\Lambda A+
       C\epsilon^{4-\sigma}R(\tau)/\tau .
\tag{FCD9}
\]
For either fixed-\(\epsilon\) choice above, if \(s'>0\),
FCD5 therefore yields
\[
\begin{split}
\mathcal T_+
\le\;&\frac{e^\Lambda}{s'}
 \left(\partial_\tau^{\rm copy}Q-Q'\right)
 +\frac{2e^\Lambda}{\sigma}A_<\\
&+C\epsilon^{4-\sigma}R(\tau)/\tau .
\end{split}
\tag{FCD10}
\]
The small-mark gain is an additional positive term; it has not
been converted to the quartic remainder.

For a single proposal, information gain is at most its current
risk. Hence \(G_H\le M U_H\), and
\[
A_<\le
\frac{M|S^{d-1}|}{2-\sigma}\,
a^{-\sigma}Q
\le C\epsilon^{-\sigma}R(\tau)/\tau .
\tag{FCD11}
\]
This generic bound has the opposite small-\(\epsilon\) behavior
to the last term in FCD10. In addition,
\(e^\Lambda/s'\asymp\epsilon^{-\sigma}\) in the fixed-count
choice, while the \(s=c\tau\) choice has the exponential
factor \(e^{C c\epsilon^{-\sigma}}/c\).

An \(\epsilon(D)\) choice can in some situations keep such
scalar prefactors finite relative to a native error \(D\).
It does not remove FCD10's copy work or its \(A_<\) action.
No assertion that every native parameter choice fails is made.
The exact necessary additional estimate for these constructions
must retain those terms, rather than compare only
\(\epsilon^{4-\sigma}\) with \(\epsilon^\sigma\).

## 5. Exact cancellation when the coefficient does not depend on the mark

Suppose \(q(Z,w)=q(Z)\), retaining arbitrary dependence on the
latent phase and tag through that common phase. Conditional on
the observed history, \(G_H(o,w)\) is then independent of \(w\).
Polar integration gives
\[
\frac{\int_{|w|<a}\alpha_a\,d\nu}
     {\int\alpha_a\,d\nu}=\frac{\sigma}{2},
\qquad A_<=(\sigma/2)A.
\tag{FCD12}
\]
Thus the entire learning/carrier contribution in FCD6 vanishes.
This has a direct statistical explanation: the tag experiment
depends only on the proposal count and acceptance flags.
Revealed mark values have a distribution independent of the
latent phase and carry no further information. With
\(s=\kappa a^\sigma\), its total proposal count law is unchanged.
The count/flag experiment is therefore unchanged, although
\(A\) may be strictly positive. Revealed mark values have a
radius-dependent ancillary distribution; the full marked-history
experiments are Blackwell-equivalent, not identical in law.

For example a static two-phase prior with
\(q=q_0\) on one phase and \(q=q_1\ne q_0\) on the other
has positive learning gain whenever both posterior tags have
positive probability. FCD12 still holds exactly. This shows
that discarding the mark-scale term can create a fictitious
negative derivative in a tag-informative experiment whose
count/flag law has not changed.

The statement concerns this static full-carrier construction.
It is not a counterexample to the target, to the inherited
factorized-row theorem, or to every native signed potential.
Adaptive curvature selection reduces irrelevant small-mark
gain, but reintroduces SCE's explicit selector derivative.
That alternative requires its own full joint-likelihood identity.

Frozen sources:

- FSCAP, "all_mark_static_selection_with_finite_proposal_rate.md",
  a2f9c82251cc4c9b50a1e82a15d1ad8b2b947bff.
- SCE, 30d4bf1ccdd13ad233d9881c22319e839360a485.
- FCG, "fixed_policy_learning_cost_and_copy_derivative_gate.md",
  22577e34b82fb959d6f60467ed79b019d7d1d152.
