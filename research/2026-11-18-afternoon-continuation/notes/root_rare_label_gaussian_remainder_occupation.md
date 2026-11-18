# GMR30 — A logarithmic rare-label Gaussian bridge and actual-law remainder norm

Date: 2026-11-18. Author: /root.
**Complete auxiliary theorem; independent audit requested.**

This refines GHR30 (`7568d58d1b17c1d1cb00f7ad35dca6bf70ead9d2`).
It replaces a deterministic decaying coefficient envelope by an exact
second moment on the original evolving law, with the logarithmic loss
needed for rare Gaussian labels. It does not derive the resulting norm
from the unrestricted kernel assumptions or from the folded height work.

The occupation proof uses HAO v2 and HBP v2, exactly as GHR does.
The native coefficient is always the actual full elliptic row. No law
transfer or coefficient regularization is used in the estimates below.

## 1. A finite-displacement estimate for a bounded rare label

Let mu be an arbitrary latent probability law, m(z) its observation
center in R^n, Q a positive definite covariance parameter, and G_Q the
Gaussian with covariance 2Q. Let f be a real latent label with
|f|<=E_0, E_0>0. Set

  p(y)=integral G_Q(y-m(z))mu(dz),
  A(y)=E[f|Y=y],   M=E[f^2],
  ell(M)=1+log(E_0^2/M) when M>0.

When M=0 the posterior is zero and every statement is read as zero.
For every displacement delta,

  J_delta:=integral min(p(y),p(y+delta))
                           |A(y)-A(y+delta)|^2 dy
   <= C M min{1, (delta^T Q^(-1)delta) ell(M)}.             (1)

The constant is numerical and does not depend on the latent law,
its moments, the feature rarity, or the phase dimension. In particular,
the false estimate with M but no logarithm is not asserted.

## 2. Exact posterior variance gap for a deterministic shift

For a density p and bounded posterior A, write

  V(p,pA)=integral p A^2.

Let P_s be Gaussian convolution along a unit direction e, with variance
2s in that direction, and put p_s=P_sp, A_s=P_s(pA)/p_s. Conditional
variance gives the exact identity

  V(p,pA)-V(p_s,p_s A_s)
   =integral dx dy p(x)G_s(y-x)|A(x)-A_s(y)|^2.            (2)

All integrals are on perpendicular fibers for this rank-one Gaussian.
For delta=h e, the common-overlap mass

  alpha_s(h)=integral min(G_s(u),G_s(u-h))du

is independent of the endpoint x. Insert A_s(y) between A(x) and
A(x+delta), use the squared triangle inequality, and bound the two
minimum weights by their corresponding endpoint weights. Integration
gives

  alpha_s(h) J_delta
        <=4[V(p,pA)-V(p_s,p_s A_s)].                     (3)

This is an exact deterministic-shift inequality. It does not replace
that shift by an averaged jump without keeping the overlap factor.
At s=h^2, alpha_s(h) is one fixed positive numerical constant.
The case delta=0 is immediate.

## 3. The Gaussian posterior Fisher estimate with its necessary logarithm

Because p already comes from G_Q, after the additional directional
heat smoothing the total covariance parameter is Q_s=Q+s ee^T.
Let S_s be the conditional-noise score in direction e:

  S_s=-e^T Q_s^(-1)(Y-m(z))/2,
  v_s=E[S_s^2|z]=(1/2)e^T Q_s^(-1)e.

Its centered Gaussian law and variance do not depend on the latent
center. Differentiating the actual conditional expectation gives

  partial_e A_s = Cov(f,S_s|Y).

Conditional Cauchy--Schwarz therefore implies

  |partial_e A_s|^2
       <=E[f^2|Y] E[S_s^2|Y].                           (4)

Define a probability density relative to p_s by

  dPi_s/dp_s=E[f^2|Y]/M.

This ratio is at most E_0^2/M, and consequently its relative entropy
is at most log(E_0^2/M). Conditional Jensen and the Gaussian moment
formula give

  integral p_s exp(E[S_s^2|Y]/(4v_s))
    <=E exp(S_s^2/(4v_s))=sqrt(2).

The elementary entropy variational inequality now yields

  integral Pi_s E[S_s^2|Y]
       <=4v_s[log(E_0^2/M)+(1/2)log 2].

After (4), this proves

  integral p_s |partial_e A_s|^2
       <= C M v_s ell(M)
       <= C M (e^T Q^(-1)e) ell(M).                     (5)

This is the exact place where a rare-label logarithm enters. It is
not obtained by replacing a conditional product by a joint moment.
All moments used here are Gaussian-noise moments, not latent moments.

The posterior variance heat identity is

  -d_s V(p_s,p_s A_s)=2 integral p_s |partial_e A_s|^2.

For bounded labels and a positive initial Gaussian covariance it
follows by the usual heat product rule; cutoff and integration by
parts are justified by (5), or first by finite regularizations and
then the nonnegative identity. Integrate (5) from 0 to h^2 and use
(3). This gives the second bound in (1). The other bound follows
directly from conditional Jensen:

  J_delta<=2 integral p A^2+2 integral p_delta A_delta^2<=4M.

Together these bounds prove (1).

## 4. The resulting actual coefficient theorem

Use the actual law and Hilbert/angular coefficient decomposition (1)
of GHR, but now assume only the uniform error bound

  |e_t(w)|<=E_0.

Set M_t(w)=E|e_t(w)|^2 on THIS law and define its logarithm as above.
Let

  D=d(1+2/sigma),
  xi_kappa=sigma(1-kappa)/2,

and, for a chosen kappa_0 in (0,1), assume the actual quantity

  A_{kappa_0}(T)
   :=integral_0^T integral M_t(w)
        min{1, [|w|^2 ell(M_t(w))]^[xi_{kappa_0}]}
                                        nu_sigma(dw)dt < infinity.  (6)

The zero-M integrand is defined as zero. Then there are gamma>1 and
C, depending only on the structural row/feature data and kappa_0,
with kappa=D(gamma-1)<=min(kappa_0,1/2), such that, for 0<T<=1,

  integral_0^T integral rho_t^gamma
       <= C T^(1-kappa)+C A_{kappa_0}(T).                (7)

Again the initial law is any probability law. The occupation measure
and the remainder norm in (6) belong to the SAME actual evolution.

**Proof.** At each time and mark, apply (1) to its actual remainder
label and the actual Gaussian observation with Q=theta Gamma_r and
delta=D_r w. Multiply by the Gaussian maximum to convert min p to
min p^gamma, just as in GHR. The remainder debit is at most

  C theta^[-d(gamma-1)] r^(-kappa) M_t(w)
        min{1, C|w|^2 ell(M_t(w))/(theta r^(2/sigma))}.

The exact two-regime age integral gives

  integral_0^T r^(-kappa) M
      min{1, C|w|^2 ell(M)/(theta r^(2/sigma))}dr
   <= C M min{T^(1-kappa),
                   theta^(-xi_kappa)[|w|^2 ell(M)]^xi_kappa}
   <= C theta^(-xi_kappa) M
                   min{1,[|w|^2 ell(M)]^xi_kappa}.       (8)

Use theta<=1 and T<=1 in the second step. The capped expression on
the right is nondecreasing in kappa, so kappa<=kappa_0 bounds it by
the norm in (6), with the actual time integration retained.

The true-copy amplitude cascade is unchanged. Its weights dominate
theta_n^[-d(gamma-1)-xi_kappa]. The Hilbert feature debit is absorbed
into the identical fine face by choosing gamma−1 sufficiently small.
The remainder is the additive paid term (6); the initial face is
C T^(1-kappa). The moment-free chain rule and density limit in HAO
complete (7). No actual law or receiving state has been replaced.

## 5. Interpretation and limitations

An actual mean-square power bound M_t(w)<=L^2|w|^(2beta) on small
marks, beta>0, gives finiteness of (6) for sufficiently small positive
kappa_0, since the radial integrand has the power

  |w|^(2beta-sigma kappa_0)

relative to logarithmic radial measure, with only a harmless logarithmic
factor. To justify this even when M is much smaller than its bound,
note that M[1+log(E_0^2/M)]^xi is increasing on (0,E_0^2] for
0<xi<1. The case M near E_0^2 is bounded separately. Thus the theorem
allows rare actual coefficient errors without a deterministic decaying
pointwise envelope.

One may also subtract the deterministic mean of the actual error at
each time/mark into q_0. The endpoint difference is unchanged. Applying
the theorem to that centered error replaces M by its variance and
E_0 by 2E_0. This is an algebraic decomposition on the same actual law,
not a change of its generator.

Neither bounded ellipticity nor a small ordinary height-curvature work
budget has been shown to imply (6) for the selected folded law.
The norm still diverges for independent nonvanishing radial coefficient
fluctuations at all scales. The static ZHS/RPC tests and the actual
future-law restrictions remain relevant. No unrestricted occupation,
communication, or Holder resolution is asserted.
