# A sharp source-tail criterion for fixed-copy linear-age current transfer

Date: 3 November 2026. Author: /root.
Status: new auxiliary theorem and actual-law necessity test; audit requested.
This classifies one source-age/original-current interface. It is not an
absolute current bound or a resolution of the Holder target.

## STT1. Actual scope and the criterion

Fix a conservative pure-jump kinetic law X'=V with the full even stable
bounds of order sigma in (0,2), zero symmetric-truncation drift and no
continuous velocity martingale. Keep a genuine finite source with
deterministic compensator lambda_0 dt Gamma(dw), where Gamma is an EVEN
probability density and lambda_0 Gamma is bounded by the original stable
upper row. In particular E_Gamma |W|^beta is finite for every beta<sigma.

Use the seeded LINEAR age of CST/SFE, the same immutable initial binary
label I, the exact independent EWR spatial stable copy, and one FIXED
positive-copy rectangle

    [0,T] times [tau0,H], 0<tau0<H, T>0,
    w(t,tau)=exp[-a(t+tau)], a>0.

Bounded initial velocity is assumed to realize the genuine signed
currents through weighted LVM. Denote their complete weighted values by
W_w and W_(eta,w). Every time and copy face is retained.

The source-tail condition is

    r Gamma{|W|>r} ->0 as r->infinity.                    (STT1)

Under STT1, W_(eta,w)->lambda_0 W_w as eta->0, uniformly over the
actual predictable original-row laws and labels with fixed structural,
source and copy-rectangle data. No finite first source moment is needed.

The condition is sharp for this UNIVERSAL interface. In scalar dimension,
any nontrivial even source density dominated by a constant stable row
admits the additive two-anchor calibration in STT4--7. There,

    c lambda_0 A_eta/eta
       <=lambda_0 W_w-W_(eta,w)<=C lambda_0 A_eta/eta,    (STT2)

for all sufficiently small eta, where A_eta is defined below. Its current
transfer holds if and only if STT1 holds. This is an actual kinetic law,
not an abstract posterior model or a target counterexample.

## STT2. Exact tail equivalence

Let S be unit exponential, independent of W~Gamma, and put

    A_eta=E min(eta^2 S^2 |W|^2,1),
    B_eta=E min(eta^2 |W|^2,1),
    q(r)=r Gamma{|W|>r}.

Restricting S to [1,2], and using
min(s^2 z^2,1)<=max(1,s^2)min(z^2,1), respectively, give absolute constants

    c B_eta<=A_eta<=C B_eta.                              (STT3)

The layer-cake identity is exactly

    B_eta=2eta^2 integral_0^(1/eta) r Gamma{|W|>r}dr,
    B_eta/eta=2eta integral_0^(1/eta) q(r)dr.              (STT4)

If q(r)->0, Cesaro averaging sends STT4 to zero. Conversely,
B_eta/eta>=eta^(-1)Gamma{|W|>1/eta}=q(1/eta). Thus

    STT1  if and only if  A_eta/eta ->0.                  (STT5)

Changing the fixed length unit inside the minimum changes only constants.

Finite E|W| implies STT1, but is stronger. For example an even scalar
density comparable to |w|^(-2)/log|w| for |w|>=e^2, and bounded near zero,
has infinite first moment and r Gamma{|W|>r}->0. After reducing its fixed
source rate, it lies below every stable lower floor with sigma<=1.
This example specifies a genuine finite channel, not a changed row.

## STT3. Sufficiency on the original actual law

The exact fixed-copy density g_ell has a structural W^(2,1) norm, so

    ||g_ell(.+z)+g_ell(.-z)-2g_ell||_1
                              <=C min(|z|^2/ell^2,1).

CST's focal conditional Dynkin estimate is uniform in the true incoming
and POSTsource velocity. As in SFE5, the actual source cohort of lag u
differs from the ordinary endpoint convolved by the exact displacement
uW by at most C u^(1+sigma)ell^(-sigma) in JOINT observed variation,
with I retained. The proof uses actual PREhistories and unchanged
futures and requires no source moment.

Average this comparison against the exponential lag and add the seed.
For p_i=mu_t^i*g_ell and N_i=n_(eta,t)^i*g_ell,

    delta_eta(t,ell):=sum_i ||N_i-lambda_0 p_i||_1
      <=C lambda_0[A_(eta,ell)+eta^(1+sigma)ell^(-sigma)],
    A_(eta,ell)=E min(eta^2 S^2|W|^2/ell^2,1).             (STT6)

The difference at t=0 is exactly zero. On the FIXED copy rectangle,
ell ranges in a compact subset of (0,infinity), so A_(eta,ell)<=C A_eta.

Write d_eta=E_eta-lambda_0 E and R_eta=int p(b_eta-b)^2 for the binary
perspectives and the original-weighted mismatch. CST's exact estimates
give |d_eta|<=delta_eta and lambda_0 R_eta<=2delta_eta. Its full identity is

    W_(eta,w)-lambda_0 W_w
       =B_w(d_eta)+eta^(-1)int_rectangle w d_eta
                       +lambda_0 eta^(-1)int_rectangle w R_eta. (STT7)

B_w is the SAME four-face functional as CST15/SFE19. Since the rectangle
is fixed, for eta<=1,

    |W_(eta,w)-lambda_0 W_w|
                    <=C lambda_0[A_eta/eta+eta^sigma].           (STT8)

STT5 proves sufficiency.

The signed currents are genuine. Weighted LVM uses
max(0,sigma-1)<beta<sigma/2, the original maximal 2beta moment and the
Poisson count's second moment. Its simultaneous source term contains
psi_beta(V_POST), whose compensation needs only E_Gamma|W|^beta<infinity.
This follows from source domination. Remove the output cutoff at each
fixed eta before comparison; its possibly large constant is not inserted
in STT8. No first source moment or altered future has been assumed.

If sigma>1, every such finite source automatically satisfies STT1:
its tail is O(r^-sigma). The even second-difference calculation also
gives A_eta<=C eta^sigma, hence the coarse uniform fixed-copy rate
O(eta^(sigma-1)). For sigma<=1 the criterion is substantive.

## STT4. Exact additive calibration

Take d=1 and the constant full original row a_0|w|^(-1-sigma), with
lambda_0 Gamma below it. Start V0=0, let X0 equal -b or b with equal
probability for fixed b>0, and let I identify the b anchor. This is an
actual full-stable kinetic law with bounded initial phase.

At time t and copy horizon tau the colored spatial densities are

    p_0=(1/2)g_(ell(t,tau))(x+b),
    p_1=(1/2)g_(ell(t,tau))(x-b),
    ell(t,tau)^sigma
       =c_sigma[a_0 t^(1+sigma)+A tau^(1+sigma)]/(1+sigma).

The scale stays in a compact positive interval on the chosen rectangle.
Put p=p_0+p_1 and b_*=p_1/p.

Actual Poisson source compensation/Mecke for this additive law gives
the EXACT weighted cohort convolution

    N_i=lambda_0 p_i*K_(eta,t),
    K_(eta,t)=e^(-t/eta)delta_0
             +int_0^t eta^(-1)e^(-u/eta)Gamma_u du,              (STT9)

where Gamma_u is the law of uW. One genuine distinguished source adds
uW to terminal X; every other original increment retains its law.
K_(eta,t) is an EVEN probability. This is an identity on the original
process, not an invented Palm continuation.

Let A_eta(t)=int min(z^2,1)K_(eta,t)(dz). It is at most A_eta. For
eta<T/4 and t in [T/2,T], restrict the lag integral to [eta,2eta].
By STT3,

    A_eta(t)>=c A_eta.                                      (STT10)

## STT5. Information sensitivity is comparable to the displacement statistic

For this fixed-copy family set

    D_(t,tau)(z)=int p(x)|b_*(x+z)-b_*(x)|^2 dx.

Uniformly over the compact rectangle there are constants 0<c<C with

    c min(z^2,1)<=D_(t,tau)(z)<=C min(z^2,1).                 (STT11)

Here is a check not requiring a pointwise stable-tail asymptotic.
The centered scalar stable density is a mixture of centered Gaussians
with strictly positive variances, by the subordination construction
in root_audit_centered_age_fan_and_forecasts.md. It is symmetric and
strictly decreasing in |x|. Consequently b_*(x)>1/2 for x>0 and
b_*(x)<1/2 for x<0.

The upper bound follows from the uniform relative derivative bounds:
b_* is bounded with uniformly bounded first derivative. For small z,
D(z)/z^2 converges uniformly to int p|partial_x b_*|^2. This is positive:
at x=0 the two translate derivatives have opposite strict signs.
It varies continuously over the compact scale interval and has a
positive minimum. Uniform second derivative bounds justify the passage.

For all sufficiently large positive z, restrict x to one fixed compact
negative interval. There b_*<=1/2-epsilon uniformly in scale, whereas
b_*(x+z)>1/2. This gives a uniform positive lower bound. For negative z
use a positive x interval. On any intervening compact z annulus,
D(z)>0 because b_* has opposite sides of 1/2 on x in (-z,0) when z>0
(and the reflected interval when z<0). Continuity and compactness finish
STT11. In particular no assumption of a regularly varying SOURCE is used.

Define D_K(t,tau)=int D_(t,tau)(z)K_(eta,t)(dz). Then

    c A_eta(t)<=D_K(t,tau)<=C A_eta(t).                       (STT12)

## STT6. Relative L-infinity times L1 pays the refitting remainder

Source domination gives Gamma_u(z)<=C u^sigma|z|^(-1-sigma).
The absolute second-difference relative estimate for the stable copy,
with its constant stable exponent sigma, gives

    |p_i*K_(eta,t)-p_i|<=C eta^sigma p_i.                     (STT13)

For completeness, small |z| are paid by |delta_z^2 g(x)|<=C|z|^2g(x).
For |z|>1, int g(x+z)|z|^(-1-sigma)dz<=Cg(x): at large x split at
|z|=|x|/2, using g(x+z)<=Cg(x) on the first part and the stable upper
and lower tails on the second. Bounded x is immediate. This proves the
relative bound even at equality of the copy and increment exponents.
All constants are uniform over the compact positive scale interval.

For small eta put P_bar=p*K>=p/2, Q_bar=p_1*K, b_bar=Q_bar/P_bar, and

    e=Q_bar-b_* P_bar
       =(p_1*K-p_1)-b_*(p*K-p).

STT13 gives |e|<=C eta^sigma p. SEPARATELY, the uniform W^(2,1) norms
and the EVEN kernel give

    int |e|<=C A_eta(t).                                     (STT14)

Thus

    R_bar=int P_bar(b_bar-b_*)^2=int e^2/P_bar
                       <=C eta^sigma A_eta(t),
    R_orig=int p(b_bar-b_*)^2<=2R_bar.                        (STT15)

This is small RELATIVE to D_K at every sigma>0. An isolated estimate
O(eta^(2sigma)) would not suffice when sigma<=1/2 or for irregular tails.

Self-adjointness of convolution by K and the exact quadratic-perspective
tangent identity now give

    d_eta=-lambda_0 D_K+lambda_0 R_bar.                       (STT16)

There is no extra factor two: D_K uses the full squared increment.
For sufficiently small eta, STT12 and STT15 imply

    c lambda_0 A_eta(t)<=-d_eta<=C lambda_0 A_eta(t),
    lambda_0 R_eta<=C lambda_0 eta^sigma A_eta(t).             (STT17)

The R_eta of STT7 is exactly R_orig, since lambda_0 cancels in the
binary age posterior.

## STT7. Necessity with all four faces

Use the exact complete identity, without discarding a face:

    lambda_0 W_w-W_(eta,w)
       =-B_w(d_eta)-eta^(-1)int_rectangle w d_eta
                       -lambda_0 eta^(-1)int_rectangle w R_eta. (STT18)

Every face value of |d_eta| is bounded by C lambda_0 A_eta; the initial
one is exactly zero. Thus |B_w(d_eta)|<=C lambda_0 A_eta. On the fixed
subrectangle [T/2,T] times [tau0,H], the weight is bounded below and
STT10--17 give a reaction debit at least c lambda_0 A_eta/eta.
Its refitting subtraction is at most C lambda_0 eta^sigma A_eta/eta.
The corresponding upper bound holds over the whole rectangle.
Absorbing these face and refitting errors proves

    c lambda_0 A_eta/eta
       <=lambda_0 W_w-W_(eta,w)
       <=C lambda_0 A_eta/eta,                              (STT19)

as claimed in STT2. By STT5 its vanishing is equivalent to STT1.
If STT1 fails, universal transfer fails along a sequence. If A_eta/eta
tends to infinity, the actual age current tends to minus infinity on
this fixed rectangle. No regular variation or Cauchy formula is needed.

The point anchors suffice for necessity. They can be replaced by two
disjoint translates of one even unimodal compact smooth spatial bump,
and a common even unimodal compact smooth velocity bump. The common
observed density remains symmetric and strictly unimodal: convolving
a strictly unimodal stable density with such a bump preserves this,
as follows by expressing the bump as a positive mixture of centered
interval indicators. The common bounded initial velocity contributes
another centered unimodal convolution at each time. Uniform derivative
and tail bounds persist on the fixed rectangle, so the sign, small-z
and compactness argument in STT5 remains valid. The actual source
identity STT9 is unchanged. Thus the necessity can also be realized
from one fixed smooth compactly supported phase initial density.

## STT8. Implication and exact remaining obligation

CST's bounded-source assumption can be weakened to STT1 for a fixed
positive-copy rectangle. SFE's gamma>1 channels satisfy it. HSA's
Cauchy and heavier channels illustrate the borderline and divergence;
STT19 gives the general scalar necessity statement.

The criterion concerns TRANSFER, not an absolute favorable sign for
the original W_w. It identifies no nonlinear psi-age population.
Its constants may depend on the fixed lower copy horizon; removing
that horizon requires a priced diagonal. It supplies no classical
solution violating the target.

## Supporting versions

CST: alternative_centered_source_age_spatial_current_transfer.md,
884c5052649665bcac71244547ff76267aeabbb1.
SFE: alternative_signed_fractional_source_age_current.md,
6bfbe0aa1e39929c97734233957dd037f3a72a4e; read completely.
HSA: alternative_heavy_source_current_anomaly.md,
5499314ecec49b676bad986455ff3de0764fca42; its scope refinement motivated
the general source-tail test.
The independent stable copy's derivative/tail bounds were checked
directly in Hou--Zhang arXiv:2410.18614v2, Theorem 1.1 and Lemma 1.5;
see root_audit_linear_age_fidelity_and_stable_entropy.md,
5735d99e8dfff61a37b265b52ceca7fecffb3658.

The exact tail equivalence and the relative-Linfinity times L1 refitting
estimate are derived above. They establish necessity without a special
source tail formula and retain every actual current face.
