# Slowly modulated spatial codes retain the original receiving obstruction

Date: 2026-10-27. Author: `/root/direct_hitting`.
Status: complete auxiliary theorem, author checked; independent review
requested. It enlarges a specified dynamic decoder class. It is not
an unrestricted same-clock occupation theorem.

Inputs: SR0/SR8 in `shell_response_20261026.md`
(`83949794a42407a05b5837b323d3658507410629`), read with its reviews;
PRD in `periodic_receiving_decoder_separation_20261027a.md`
(`e4942ea97e49c1a5f5b07fee391809fd09fe7ddd`), with its separate review
(`5f9de01b2012f0ae593b010f766fc2fa7cb97012`); and CSO4--5.
No new external regularity theorem is used below.

## SPM1. Smooth spatial localization of the actual Fourier bound

Let an actual SR0 process be stopped at zeta<=T. Suppose its alive
position lies in the fixed ball B_L. Choose once and for all an
exponent

\[
             0<\eta<\min\{\eta_{\rm SR},d,1\}.
\]

The slightly reduced exponent avoids a singular-integral endpoint.
For every nonzero frequency kappa,

\[
 \int_0^T\left|\mathbb E[
       \mathbf1_{t<\zeta}e^{i\kappa\cdot X_t}]\right|dt
                                  \le C|\kappa|^{-\eta}.    \tag{SPM1.1}
\]

The trivial bound T supplies its low-frequency part. Constants below
depend on the same structural data, T, the initial velocity bound and L.

Let chi be a fixed smooth compactly supported function and put
chi_(delta,z)(x)=chi((x-z)/delta), where 0<delta<=1. Whenever
|kappa|delta>=1,

\[
 \int_0^T\left|\mathbb E[\mathbf1_{t<\zeta}
       \chi_{\delta,z}(X_t)e^{i\kappa\cdot X_t}]\right|dt
                                \le C_\chi|\kappa|^{-\eta}. \tag{SPM1.2}
\]

In particular the constant is independent of delta and z under the
stated product condition.

To prove it, Fourier inversion and Tonelli bound the left side by

\[
 C\int|\widehat\chi_{\delta,z}(y)|
                        |\kappa+y|^{-\eta}dy
 =C\delta^\eta\int|\widehat\chi(r)|
                        |\delta\kappa+r|^{-\eta}dr.        \tag{SPM1.3}
\]

For |a|>=1, the last convolution with a=delta kappa is at most
C|a|^(-eta). On |r|<=|a|/2 this follows from the integrability of
hat chi. On the complement use its Schwartz decay; the possible
singularity at r=-a is integrable because eta<d. For example, split
further into |r+a|<=|a|/2 and its complement, and take a Schwartz
decay exponent larger than d. This proves SPM1.2 exactly.

The multiplier chi is a deterministic spatial test. No arbitrary
path-dependent subrecord has been inserted into SR0.

## SPM2. The decoder and its phase mean

Fix a carrier xi in R^d with K=|xi|>=2. For each (t,u), let B_(t,u)
be a union of at most J circular intervals in the 2pi-periodic phase
variable, with measurable endpoints. The endpoints may move or switch
arbitrarily in (t,u). Let

\[
 p(t,u)={|B_{t,u}|\over2\pi},\qquad
 g(t,x,u)=\mathbf1_{B_{t,u}}
                   (\xi\cdot x+\phi(t,x,u)\pmod{2\pi}).    \tag{SPM2.1}
\]

The deterministic phase correction phi is jointly Borel and obeys

\[
 |\phi(t,x,u)-\phi(t,y,u)|\le A|x-y|                     \tag{SPM2.2}
\]

on a fixed neighborhood of B_L, uniformly in t,u. Its size, time
variation and receiving-velocity variation are unrestricted. Only
its spatial Lipschitz constant A is used. The phase mean p may vary
arbitrarily in t,u but does not independently depend on x.

Let H be a fixed receiving probability density and 0<=w(t)<=1 a
deterministic measurable weight. Put S(t)=P(t<zeta) and
bar p(t)=integral H(u)p(t,u)du. Then for every 1/K<=delta<=1,

\[
 \left|\mathbb E\int_0^\zeta w(t)\int H(u)g(t,X_t,u)du\,dt
         -\int_0^T w(t)S(t)\bar p(t)dt\right|
       \le C J\{A\delta+\delta^{-d}K^{-\eta}\}.             \tag{SPM2.3}
\]

Here and below J>=1; the empty decoder is trivial. A convenient
all-A consequence is

\[
 \left|B_g-\int_0^T wS\bar p\right|
   \le C J\min\left\{1,
        (1+A)^{d/(d+1)}K^{-\eta/(d+1)}\right\}.             \tag{SPM2.4}
\]

Thus even a spatially modulated code has the same receiving phase
mean asymptotically when J is fixed and (1+A)^d=o(K^eta).

### Proof of the localization estimate

Use a smooth nonnegative partition of unity on B_L by scaled
translates chi_j(x)=chi(x/delta-j), with at most C_L delta^(-d)
relevant indices and supports of diameter C_d delta. Such a profile
is obtained by dividing one compact bump by the positive periodic sum
of its integer translates. Therefore every piece has the uniform
Fourier bound SPM1.2 and the pieces sum exactly to one on alive paths.

Choose a center x_j for each relevant support. By (SPM2.2), throughout
that support the difference between phi(t,x,u) and phi(t,x_j,u) is
at most h=C_d A delta. Enlarge each circular interval by h to obtain
B^+_(t,u), or take the complement of the h-enlargement of the complement
to obtain B^-_(t,u). Then pointwise on the support,

\[
 \mathbf1_{B^-_{t,u}}(\xi\cdot x+\phi(t,x_j,u))
       \le g(t,x,u)
       \le\mathbf1_{B^+_{t,u}}(\xi\cdot x+\phi(t,x_j,u)).  \tag{SPM2.5}
\]

The two phase means differ from p by at most C J h, with this bound
automatically valid even if an enlargement fills the circle. Both
sets have at most J circular components. Continuous trapezoidal
majorants/minorants, followed by the same limit as in PRD1, give
Fourier coefficient bounds C J/|n| for their nonconstant modes.

Fix u and j. Each mode has the deterministic measurable phase
n phi(t,x_j,u). Apply SPM1.2 with frequency n xi and multiplier chi_j,
then sum

\[
           C J\sum_{n\ne0}|n|^{-1}|n\xi|^{-\eta}
                                      \le C J K^{-\eta}.  \tag{SPM2.6}
\]

The condition |n xi|delta>=1 holds. The constant mode is the respective
phase mean times E[alive chi_j(X_t)]. Integrate H and w, sum the
C_L delta^(-d) partition pieces, and use sum chi_j=1. The main-term
mean debit is at most C J A delta times a bounded occupation mass;
the oscillatory debit is C J delta^(-d)K^(-eta). This proves SPM2.3.
All Fourier sums and limiting steps use the summable majorant in
SPM2.6, so no endpoint-avoidance assumption is needed.

For SPM2.4, write D=1+A. If D^d<=K^eta, take
delta=(K^(-eta)/D)^(1/(d+1)). It is at most one, and
K delta>=K^(1-eta/d)>=1. Both terms in SPM2.3 are bounded by
C D^(d/(d+1))K^(-eta/(d+1)). If D^d>K^eta, the trivial bounded-integrand
estimate proves the claimed constant bound instead.

## SPM3. The two canonical populations still cannot share this decoder

Use precisely PRD3's same-clock records, receiving errors A_+,A_-,
high/low deficits D_+,D_-, true survival functions S_+,S_-, and the
SAME physical decoder g in (SPM2.1). Suppose both stopped spatial
domains lie in B_L and their SR0 constants are uniform. Repeating
PRD3's scalar mean cancellation with SPM2.4 gives

\[
 A_++A_-\ge\int_0^T w(t)\min(S_+(t),S_-(t))dt
       -D_+-D_- -C J\Theta(K,A),                           \tag{SPM3.1}
\]

where

\[
 \Theta(K,A)=\min\{1,(1+A)^{d/(d+1)}K^{-\eta/(d+1)}\}.
\]

For CSO, S_+,S_->=3/4 on [0,1), w=e^(-q_J t), and D_++D_-<=C alpha.
Consequently if alpha->0 and J Theta(K,A)->0, the summed original
receiving approximation error remains bounded below by a fixed
positive constant. No assumption on the changing phase mean is needed.

One useful literal specialization is a frequency xi(t,u) moving
arbitrarily inside a fixed ball of radius A around a large carrier
xi_0: put phi(t,x,u)=(xi(t,u)-xi_0) dot x plus any Borel phase offset.
Hence arbitrary frequency refreshing inside bandwidth
A=o(|xi_0|^(eta/d)) is covered for fixed J.

General x-dependent code geometry is still excluded. In particular a
phase correction of spatial Lipschitz size comparable to K need not
give a small bound, and an independently x-dependent duty cycle need
not have the same phase-mean reference under the two populations.
No argument here supplies a receiving approximation of arbitrary
solution colors by these codes. The unrestricted target remains open.
