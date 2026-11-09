# Probability normalization of mark labels retains a critical action

Date: 2026-11-09 UTC. Author: /root/coefficient_potential.
Abbreviation: PMN.
Status: **exact normalization derivative and scoped auxiliary diagnostic**.

This tests the parent's finite-potential proposal
\(d\pi_\tau\propto\tau\min(|w|^2/\tau^{2/\sigma},1)\nu(dw)\).
The proposed normalization does make a bounded quadratic label
potential finite. Its moving-measure derivative is a real signed
term, however, and the inherited dyadic-label example makes its
positive integrated action arbitrarily large. This does not exclude
a potential that uses actual tag covariance, native physical-time
information, or a signed physical-current cancellation.

## 1. Exact derivative of the probability on marks

For \(\nu(dw)=|w|^{-d-\sigma}dw\), \(0<\sigma<2\), put
\[
r=\tau^{1/\sigma},\qquad
Z_{d,\sigma}=|S^{d-1}|\left(\frac1{2-\sigma}+\frac1\sigma\right),
\quad
d\pi_\tau(w)=Z_{d,\sigma}^{-1}\tau
     \min(|w|^2/r^2,1)\nu(dw).                              \tag{PMN1}
\]
Polar integration proves that \(\pi_\tau\) is a probability and
\[
\pi_\tau\{|w|<r\}=\sigma/2,
\qquad \pi_\tau\{|w|>r\}=(2-\sigma)/2.                       \tag{PMN2}
\]
The radial weight is continuous across \(|w|=r\), so its weak
derivative has no boundary atom. Almost everywhere in \(w\),
\[
\tau\partial_\tau(d\pi_\tau)
=\left[1-\frac2\sigma1_{|w|<r}\right]d\pi_\tau.               \tag{PMN3}
\]
Its total mass is zero, consistently with PMN2.

Let \(V_w(\tau)\) be any differentiable label functional, where
\(\partial_\tau^{\rm obs}\) holds the physical mark label fixed.
For \(V(\tau)=\int V_w(\tau)d\pi_\tau(w)\), the full derivative is
\[
V'=\int\partial_\tau^{\rm obs}V_w\,d\pi_\tau+\mathcal B(\tau),
\quad
\mathcal B(\tau)=\frac1\tau
\left[V_{\rm large}(\tau)-\frac{2-\sigma}{\sigma}
                                    V_{\rm small}(\tau)\right].
                                                                    \tag{PMN4}
\]
Thus replacing a fixed-label negative observation derivative by
\(-V'\) adds \(+\mathcal B\), not a uniformly favorable damping.
For a correction \(Q=C E-V\), the constant-label part integrates
against a probability and its moving-measure derivative cancels;
the same signed \(\mathcal B\) remains, with the corresponding
algebraic sign. A density term cannot be differentiated as though
the normalization mass were changing.

## 2. A finite exact dyadic test

Use the inherited DO setting: normalized Haar measure on the velocity
circle, real increment marks, and the stable convolution multiplier
\(e^{-\kappa\tau|n|^\sigma}\). This is an auxiliary posterior test,
not an asserted physical forward law. Take two independent equal
colors, so \(P_0=P_1=1/2\) at every auxiliary scale. For the
monomial exponents \(a_0,a_1>0\), \(p=a_0+a_1<1\), the integrated
overlap is the constant \(E=2^{-p}\).

Fix \(\ell<L\), \(m=(\ell+L)/2\),
\(\varepsilon=(L-\ell)/2\), and, for \(1\le j\le N\), put
\[
n_j=2^j,\quad I_j=\{2^{-j}\le|w|<2^{1-j}\},\quad
q_N(v,w)=m+\varepsilon\cos(n_jv)\quad(w\in I_j),              \tag{PMN5}
\]
with \(q_N=m\) outside these shells. The row is bounded,
increment-even and smooth periodic in its source velocity. The
coefficient posteriors for either color are exactly
\[
A_{i,w}(\tau,v)=m+\varepsilon
           e^{-\kappa\tau n_j^\sigma}\cos(n_jv),\quad w\in I_j.
                                                                    \tag{PMN6}
\]
For the proposed quadratic magnitude potential,
\[
V_w(\tau)=\int R\sum_i a_i A_{i,w}^2
=pE\left[m^2+\frac{\varepsilon^2}{2}
                         e^{-2\kappa\tau n_j^\sigma}\right]
\quad(w\in I_j),                                           \tag{PMN7}
\]
and \(V_w=pEm^2\) elsewhere. Therefore
\[
pEm^2\le V(\tau)\le pE(m^2+\varepsilon^2/2)                 \tag{PMN8}
\]
uniformly in \(N\), while its fixed-label dissipation is
\[
\mathcal D_N(\tau)
:=-\int\partial_\tau^{\rm obs}V_w\,d\pi_\tau
=pE\varepsilon^2\kappa
\sum_{j=1}^N n_j^\sigma e^{-2\kappa\tau n_j^\sigma}
                                      \pi_\tau(I_j).         \tag{PMN9}
\]

For \(2^{-j\sigma}\le\tau\le2^{-(j-1)\sigma}\),
\(1\le\tau n_j^\sigma\le2^\sigma\). Changing variables
\(w=\tau^{1/\sigma}u\) shows
\(\pi_\tau(I_j)\ge c_\sigma>0\): the positive radial integrand
is integrated over an interval \([a,2a]\) with \(1/2\le a\le1\).
Consequently
\[
\mathcal D_N(\tau)\ge
\frac{c(\sigma,\kappa)pE\varepsilon^2}{\tau},
\quad 2^{-N\sigma}\le\tau\le1,
\]
\[
\int_{2^{-N\sigma}}^1\mathcal D_N(\tau)d\tau
\ge c(\sigma,\kappa)pE\varepsilon^2 N.                      \tag{PMN10}
\]
Every sum is finite; no exchange with an infinite shell family is
needed.

PMN4 reads \(V'=-\mathcal D_N+\mathcal B_N\). Using the bounded
range PMN8 therefore gives
\[
\int_{2^{-N\sigma}}^1\mathcal B_N(\tau)d\tau
\ge c pE\varepsilon^2N-\frac12pE\varepsilon^2.               \tag{PMN11}
\]
In particular the positive variation of the moving-mark term cannot
have a structural bound. Probability normalization has not converted
this diagonal family into the dissipation of a bounded fixed-label
potential.

## 3. What the example does and does not test

The two colors in PMN5--7 have identical coefficient posteriors.
Thus their actual tag covariance with the coefficient is zero, and
the corresponding signed binary coefficient current is zero. This
is deliberate scope information: PMN diagnoses an estimate that
charges the separate coefficient-label magnitudes or their positive
energies. It does not diagnose every functional built from
\(\operatorname{Cov}(I,q_w\mid O)\), and it does not show that a
full signed native current has a large positive integral.

The Haar prior is not asserted to solve the physical adjoint equation
under \(q_N\). A physical-time identity could cancel PMN11. Nor is
the periodic auxiliary example a bounded classical solution of the
target problem. The fixed tuple, all-exponent and native-profile
requirements for a target refutation are entirely untouched.

The exact remaining task for the normalized-mark proposal is therefore
to pay PMN4's moving measure term using the SAME physical signed
current or a genuinely tag-dependent native functional. It cannot
be dropped on the ground that \(\pi_\tau\) has mass one.

## Provenance

- Parent's probability-mark proposal in the current research window.
- `research/legacy-root/notes/undated/dyadic_obstruction.md`, exact
  retrieved blob `654519725300a4b2f78293feefec3067c0b01134`.
- Its direct independent reconstruction in
  `research/legacy-root/notes/undated/scalar_audit.md`, exact retrieved
  blob `95f956170395bc256ae1b9e1e54cdbbb662a7bf3`.
- The new content is the exact probability normalization derivative,
  normalized shell-mass calculation, and PMN10--11 for that proposed
  finite potential. This does not relabel the inherited DO example as
  a newly discovered counterexample.
