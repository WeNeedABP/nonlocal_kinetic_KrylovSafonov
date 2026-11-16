# Shifted receiver-label moments close actual spatial columns at every strict reserve

Date: 2026-11-16 UTC. Author: `/root/fourier_contrast`.
Identifier: **RLM26**, version 1.
Status: complete scoped endpoint estimate; independent audit required.

This retains the initial product receiver in the exact frequency words.
A finite moment of the velocity-frequency shift seen at that INITIAL
TIME pays a genuine all-order spatial column norm, with no smallness
of the Fourier activity ratio beyond strict reserve. Spatial labels
may be arbitrarily dense and unbounded. The extra shifted-label
moment is a proper-class premise, not a consequence of ellipticity
or of FMP's unweighted total variation bound.

## 1. The initial time and the exact additional premise

Fix an initial physical time S and a finite horizon T>S. Use FMP's
actual deterministic timewise Fourier-measure class

    q(r,z,w)=a0+epsilon Re int b(r,w;n,m)
                              exp(i[n.x+m.v])Gamma_(r,w)(dn,dm),

with a0>epsilon>=0, |b|<=1, nonnegative Gamma of mass at most one,
and the literal physical-mark evenness required there. Put
`rho=epsilon/a0<1`. The full stable measure and both tails remain.

For one moment order l>0 assume the finite structural bound

    sup_(S<=r<=T,w!=0)
       int |m+(r-S)n|^l Gamma_(r,w)(dn,dm) <= L_l.       (RLM1)

An essential supremum in the deterministic time/mark variables is
enough. Using |b|Gamma in RLM1 would also suffice. The stronger
displayed form is convenient and unambiguous.

Start the ACTUAL law from the product measure

    mu_X(dx) eta(v)dv,
    ||mu_X||_TV<=M,

where eta is a fixed probability receiver and

    A_l=sup_zeta [(1+|zeta|)^l |etahat(zeta)|] <infinity. (RLM2)

Positive mu_X gives an actual positive law; finite signed mu_X is
handled by linearity. No spatial density or spatial moment of mu_X
is required.

## 2. The exact receiver factor at a general birth time

Consider the K-interaction word for the spatial characteristic at
time t>S and frequency xi. If an interaction at physical time r_i
adds signed coefficient frequency `(n_i,m_i)`, free transport to
the initial time gives

    initial spatial frequency = xi+sum_i n_i,
    initial velocity frequency
       =(t-S)xi+sum_i [m_i+(r_i-S)n_i].                 (RLM3)

Signs may be included in `(n_i,m_i)` because the real-part recording
uses the two conjugate frequencies. Define

    Z_K=sum_i [m_i+(r_i-S)n_i].

The literal initial factor in every word is therefore

    muhat_X(xi+sum_i n_i) etahat((t-S)xi+Z_K).           (RLM4)

This identity is independent of all waiting ages after the labels
and physical interaction times have been recorded. It does not
assert independence of those labels, times or clocks.

In the fixed outgoing notation `m_i(r)=zeta_i-r n_i`, it becomes

    Z_K=sum_i(zeta_i-S n_i).                            (RLM5)

Thus a bound on the unshifted zeta_i alone is sufficient only at
S=0, or after a justified recentering of the whole coefficient
class. The initial time cannot be silently changed.

## 3. The geometric history budget pays polynomial label moments

Let W_K be the nonnegative absolute word measure from the exact
FMP expansion, including its true waiting-age simplex and final
stable survival factor. Its mass is at most rho^K. This follows
from the FULL stable next-clock normalization and the coefficient
measure mass bound, with the actual remaining-horizon restriction
retained. The zero affine clock has no next event and causes no
exception to this subprobability estimate.

At any one accepted interaction, the full clock and RLM1 give an
unnormalized l-th shifted-label moment at most rho L_l. The other
K-1 stages each have mass at most rho, uniformly in the complete
incoming frequency history. Hence for each i,

    int |m_i+(r_i-S)n_i|^l dW_K <= rho^K L_l.

This is a sequential conditional bound. It does not put a supremum
over spatial frequencies inside an uncontrolled mark sum, and it
does not declare the true waiting ages independent.

The elementary sum inequality gives, for K>=1,

    |Z_K|^l <= K^((l-1)_+)sum_i|m_i+(r_i-S)n_i|^l,

so

    int |Z_K|^l dW_K
                  <=rho^K L_l K^(max(1,l)).             (RLM6)

Consequently every fixed polynomial moment is summable at EVERY
strict ratio rho<1:

    sum_(K>=1) int |Z_K|^l dW_K
        <=L_l sum_(K>=1)rho^K K^(max(1,l))<infinity.     (RLM7)

There is no factorial loss and no requirement rho L_l<1. The
moment is inserted at one interaction at a time, rather than
multiplied at every interaction. This distinction is what makes
the elementary endpoint norm useful.

## 4. Actual spatial columns

For any a>=0 and vector Z,

    (1+|a xi|)^l |etahat(a xi+Z)|
       <=C_l[A_l+|Z|^l],                               (RLM8)

using `1+|a xi|<=1+|a xi+Z|+|Z|`, the power sum inequality,
RLM2 and |etahat|<=1. Insert RLM4 into the exact actual series,
bound the spatial input factor by M, and use RLM6--8. One obtains

    |Phihat(t;xi,0)|
      <=C_l M (1+(t-S)|xi|)^(-l)
        [ A_l/(1-rho)
                   +L_l sum_(K>=1)rho^K K^(max(1,l)) ]. (RLM9)

The displayed geometric constant is a convenient upper bound;
no optimal constant is claimed. All limits are legitimate by
Tonelli for the absolute word measures and the summable moment
bound. FMP already identifies that full-activity series with the
actual conservative law.

In particular, if l>d/2, the actual spatial measure has an L2
density at every t>S. On each positive-age strip t-S>=h its
full spatial Fourier square sum/integral is uniformly finite.
More precisely it has H^u spatial density for every

    0<=u<l-d/2.

The conclusion is on R^d by real Fourier Plancherel; the analogous
discrete Fourier estimate holds on a spatial torus. If l>d, the
transform is integrable and gives a bounded continuous spatial
density. No spatial-label support restriction enters these bounds.

For a fixed Student receiver, RLM2 holds for every l: its derivatives
of every fixed order are integrable, and integration by parts gives
the corresponding polynomial Fourier decay. The constants retain
that receiver's fixed shape and scale.

## 5. An exponential version

Suppose instead, for some 0<gamma<=1 and a>0,

    sup_(r,w) int exp(a|m+(r-S)n|^gamma)Gamma_(r,w)<=B<infinity,
    |etahat(zeta)|<=A exp(-b|zeta|^gamma),  b>0.          (RLM10)

For 0<theta<=a, convexity gives a uniform one-label bound

    B_theta<=1+(theta/a)(B-1).

Choose theta<=b sufficiently small that rho B_theta<1. The
subadditivity of |.|^gamma and the same full-clock conditioning
give

    int exp(theta|Z_K|^gamma)dW_K
                                      <=(rho B_theta)^K.

Since `|(t-S)xi|^gamma<=|(t-S)xi+Z_K|^gamma+|Z_K|^gamma`,
the actual series now yields

    |Phihat(t;xi,0)|
      <= M A exp[-theta(t-S)^gamma|xi|^gamma]
                                      /(1-rho B_theta). (RLM11)

Thus bounded shifted velocity labels give genuine rapid spatial
smoothing from a receiver with the corresponding Fourier decay,
at any strict reserve. A Student receiver has exponential Fourier
decay: its positive Gaussian/gamma representation contains
`exp[-s-|zeta|^2/(4s)]`, and splitting that exponent in two leaves
`exp[-|zeta|/2]` times an integrable gamma factor. Hence gamma=1
is available for that fixed receiver when the shifted label
moment is exponential.

## 6. Scope of the constructive endpoint mechanism

The new input is an actual shifted-label moment at the true birth
time. For fixed outgoing labels at S=0, RLM1 reads a uniform moment
of zeta, while n can be dense and unbounded. It contains the simple
common-focus zeta=0 calibration, for which the receiver factor is
identical in every word. That common-focus regime is already part
of the repository's closed focal classes; no new target theorem
is claimed for it.

For a mixture of genuine source times S, the SAME argument works
only if the shifted moments of `m+(r-S)n` are uniform over those
source times and if the receiver norms are uniform. The unnormalized
finite birth masses may then be integrated. Without that additional
uniform premise, a fixed-initial-time theorem cannot be transplanted
to the continuous native source. For example outgoing zeta=0 and
unbounded n have shifted label `-S n` at a later birth S>0.

FMP's unweighted variation bound alone supplies no finite RLM1.
The RPF/LPF/SBO rows deliberately allow the relevant shifted labels
to become arbitrarily large as the physical mark decreases. Those
constructions therefore do not contradict RLM9--11.

This is a concrete sufficient column norm with the initial product
factor retained. It does not resolve arbitrary-contrast columns
for unbounded shifted labels, supply the native source/current
inequality, or prove the unrestricted classical Hölder target.

## Provenance and audit request

The exact pre-shift-symbol word and product initial factor come from
DWG, `b3c885b1c7139248ccd5c09a50dadd30cf8cbd82`, and the general
timewise actual characteristic equation from FMP,
`f61c863c3375a4b1fafcf8c65dceda872340ddc6`, audit
`0b02deaf61f031ad5797c7af79dff6864a9435e5`. The true full-clock
normalization is the same one audited in FHR26. The common-focus,
sparse-spectrum and Wiener-input results have separate inherited
premises and are not relabeled as this conclusion.

The independent review should check the S-dependent initial factor,
the order of integration in RLM6, and the fact that polynomial
moments cost polynomial K rather than a product L_l^K. No exhaustive
novelty claim over the historical corpus is made.
