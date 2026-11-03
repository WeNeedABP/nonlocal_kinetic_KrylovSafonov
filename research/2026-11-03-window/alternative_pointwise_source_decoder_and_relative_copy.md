# Relative focal kernels and a pointwise actual posterior decoder floor

Date: 2026-11-03. Author: `/root/alternative_mechanism`.
Status: new complete auxiliary candidate; independent audit requested.

A heavy spatial copy admits a pointwise absolute generator estimate.
This strengthens MSD's global L1 comparison to a relative comparison
and pays the terminal velocity excursion and repeated-source counts
in the SAME observed density. The resulting posterior clipped-loss
floor holds pointwise. The exact stable spatial copy is included.

The physical full row and every actual POSTfuture remain unchanged.
No conditional-on-output row is asserted to be even. The proof uses
original-law weighted Dynkin identities instead.

## PSD1. Kernel class and original-law setting

Retain MSD1's original predictable increment-even kinetic law, in any
dimension d and at any order 0<sigma<2, with full stable upper bound
and positive lower floor on |w|<=1. Velocity is pure jump, with no
continuous martingale and zero symmetric-truncation drift. Initial
phase/history is arbitrary; no velocity moment is assumed.

Let g be a positive C2 probability density, with 0<beta<=sigma, such
that, for j=1,2,

 c(1+|z|)^(-d-beta) <=g(z)<=C(1+|z|)^(-d-beta),
 |D^j g(z)|<=C_j(1+|z|)^(-d-beta-j).                 (PSD1)

The explicit Student density c_(d,beta)(1+|z|^2)^(-(d+beta)/2)
satisfies these assumptions. The unit isotropic sigma-stable density
also satisfies them with beta=sigma; the derivative verification is
recorded in DNT and the independent DNT audit cited below.

Put g_ell(z)=ell^(-d)g(z/ell) and observe Q=X_t+ell G, with G independent
of the entire original path and auxiliary source markings. Let p_t(y)
be the ordinary output density. It is positive everywhere.

For 0<ell<=ell_0 and t>=ell^(sigma/(1+sigma)), the conclusion is:
for every Borel output direction e(y) in S^(d-1), center b(y), and
radius ell^(1/(1+sigma))<=r<=1,

 E[1_(|e(Q) dot V_t-b(Q)|>c_1 r) | Q=y]
                  >=c_2 ell r^(-1-sigma)             (PSD2)

for p_t(y)dy-almost every y. Constants are structural, including
PSD1. The conclusion also holds conditionally on any genuine incoming
history with the required future interval available.

With the ordinary posterior robust dispersion

 D(y)=inf_(|e|=1,a in R) E[min(1,|e dot V_t-a|^2)|Q=y],

MSD's layer cake now gives the POINTWISE lower bound

                   D(y)>=c Psi_sigma(ell),           (PSD3)

where Psi_sigma is ell for sigma<1, ell log(1/ell) for sigma=1, and
ell^(2/(1+sigma)) for sigma>1. Therefore all inverse powers satisfy

              int p_t(y) D(y)^(-q)dy
                         <=C_q Psi_sigma(ell)^(-q),  q>0. (PSD4)

For every Borel E and the same arbitrary decoder,

 E[1_(Q in E) min(1,|e(Q) dot V_t-b(Q)|^2)]
                    >=c Psi_sigma(ell)P(Q in E).     (PSD5)

This linear output-mass estimate is stronger than MSD's mass-square
estimate, but it uses the explicit relative-kernel assumptions PSD1.
It does not admit an arbitrary future-selected population weight.

## PSD2. Pointwise absolute stable generator bound

The key elementary estimate is

 int |g(z+w)+g(z-w)-2g(z)| |w|^(-d-sigma)dw<=C g(z).   (PSD6)

If |z|<=2, split |w|<=1 and |w|>1; the bounded Hessian pays the first
part, and boundedness/integrability of g pays the second. On this
compact g has a positive lower bound.

For R=|z|>2, split at |w|=R/2. In the inner part, Taylor's formula
and PSD1 give

 |delta_w^2g(z)|<=C |w|^2 R^(-2)g(z).

Its integral is at most C R^(-sigma)g(z). In the outer part the
unshifted term has the same bound, whereas each shifted term is
at most

 C R^(-d-sigma)int g <=C R^(-d-beta)<=C g(z).

The inequality beta<=sigma is used exactly here. This proves PSD6,
including the matched endpoint beta=sigma.

Scaling gives, for a>=0,

 int |delta_(a w)^2 g_ell(z)| |w|^(-d-sigma)dw
                 <=C a^sigma ell^(-sigma)g_ell(z).   (PSD7)

Also PSD1 implies the global logarithmic-gradient bound

 |grad log g_ell|<=C/ell,
 exp(-C|z'|/ell)<=g_ell(z+z')/g_ell(z)
                                      <=exp(C|z'|/ell). (PSD8)

The stronger Hessian tail in PSD1 is needed for PSD6's far-base
argument; a bare W^(2,1) hypothesis would not imply this estimate.

## PSD3. Relative actual focal Dynkin comparison

For fixed terminal t and fixed y, write

 Y_s^t=X_s+(t-s)V_s,
 f_s=g_ell(y-Y_s^t),
 c_s=C(t-s)^sigma ell^(-sigma).

The original physical transport cancels in Y^t. Evenness and PSD7
give the pointwise inequality

                         -c_s f_s<=L_s f_s<=c_s f_s. (PSD9)

Conditional bounded-test Dynkin/Gronwall therefore yields, at every
genuine starting POSThistory at s<t,

 e^(-A_u)g_ell(y-X_s-uV_s)
 <= E[g_ell(y-X_t)|F_s]
 <= e^(A_u)g_ell(y-X_s-uV_s),
 A_u=C u^(1+sigma)ell^(-sigma),  u=t-s.               (PSD10)

This is a density comparison AFTER the independent observation.
It is not a terminal physical density assertion. The bounded smooth
kernel and the bounded time-integrated generator justify localization
removal without a velocity moment. Conditional versions can be fixed
on a countable dense y set and extended by continuity; alternatively
all following statements are inequalities of observed measures.

## PSD4. A genuinely weighted terminal velocity excursion estimate

Fix a true starting POSTvelocity v_0 at s, a radius r, and suppose
u r/ell<=epsilon<=1, where u=t-s. Choose smooth 0<=chi<=1, zero near
zero and equal to one on |z|>=c_1, with bounded first two derivatives.
For a current time a in [s,t], put

 F_a=chi((V_a-v_0)/r)g_ell(y-Y_a^t).

There is a pointwise bound, uniform in the current phase,

                        |L_a F_a|<=C r^(-sigma)f_a.  (PSD11)

To verify it, split marks at |w|=r. For small marks, Taylor's formula
in the simultaneous increment (w,(t-a)w), PSD8, and
(t-a)r/ell<=epsilon give a second derivative bound
C r^(-2)g_ell(y-Y_a^t). Integrating |w|^2 against the upper stable
row gives C r^(-sigma)f_a.

For |w|>r use 0<=chi<=1. The absolute second difference is bounded
by f(z+(t-a)w)+f(z-(t-a)w)+2f(z). Its integral is at most

 C[r^(-sigma)+(t-a)^sigma ell^(-sigma)]f(z)
                                                <=C r^(-sigma)f(z),

by PSD7 and the finite tail intensity. This proves PSD11. No
unweighted excursion probability has been multiplied by a density.

Since F_s=0, integrate the upper generator bound and use PSD10:

 E[1_(|V_t-v_0|>=c_1 r)g_ell(y-X_t)|F_s]
                  <=C u r^(-sigma)e^(A_u)
                                  g_ell(y-X_s-u v_0). (PSD12)

The true terminal velocity may have additional source or residual
jumps. All are included in PSD11--12. A maximum-before-terminal
estimate is not required.

## PSD5. Each genuine source has a pointwise uncertain terminal mark

Use MSD's unchanged-row even source

 Gamma_r(dw)=1_(|w|<=r)dw/(|B_1|r^d),
 nu_r=(lambda |B_1|/4)r^(-sigma).                    (PSD13)

At a source time s, condition on its PREhistory and denote its mark
by W. Its true POSTvelocity is V_pre+W. Set

 z=y-X_s-u V_pre,  u=t-s.

Choose c_1 so small that, uniformly in a scalar center and direction,

 Gamma_r{|e dot W-a|<=2c_1 r}<=1/4.                 (PSD14)

For every fixed output y, e(y),b(y) are fixed parameters. The actual
conditional output density for each mark W is at least

                      e^(-A_u)g_ell(z-uW)
                      >=e^(-A_u-Cur/ell)g_ell(z).   (PSD15)

Consequently the density where
|e(y) dot(V_pre+W)-b(y)|>2c_1 r is at least
(3/4)e^(-A_u-Cur/ell)g_ell(z). The density of the bad terminal
increment |V_t-V_pre-W|>=c_1 r is, by PSD12 and PSD8, at most

                  C u r^(-sigma)e^(A_u+Cur/ell)g_ell(z). (PSD16)

Take h=epsilon ell/r and r>=ell^(1/(1+sigma)). For u<=h,

    u r/ell<=epsilon,
    A_u<=C epsilon^(1+sigma),
    u r^(-sigma)<=epsilon.

Choose structural epsilon sufficiently small. Subtracting PSD16
from PSD15's uncertain-mark contribution shows that the genuine
source cohort's output density on the terminal decoder miss is at
least c g_ell(z), uniformly in PREhistory.

Average over its TRUE PREhistory marginal. Constant-rate source
compensation makes this the ordinary history law at deterministic
s. The ordinary upper bound in PSD10 gives

 source-cohort decoder-miss density at y >=c p_t(y),  t-h<s<t.
                                                               (PSD17)

This calculation never assigns independence of W and Q to the actual
future. Independence is used only in PSD14's original mark law, before
multiplying by the pointwise conditional output lower bound.

## PSD6. Repeated sources are paid in the same output density

Let J=(t-h,t], h=epsilon ell/r, and let n_a count the marked sources
in (t-h,a]. The generator of f_a satisfies PSD9. At a source, its
POSTvalue obeys f_POST<=exp(Cepsilon)f_PRE by PSD8. Exact product
rules, retaining simultaneous POSTsource values, therefore imply

 d E[n_a f_a] <=c_a E[n_a f_a]da+C nu_r E[f_a]da,

 d E[n_a(n_a-1)f_a]
       <=c_a E[n_a(n_a-1)f_a]da+C nu_r E[n_a f_a]da. (PSD18)

The second source increment is 2n_PRE, with its true POST f. The
physical generator terms are n_PRE Lf and n_PRE(n_PRE-1)Lf. No
averaged or altered physical row is substituted.

Starting at n_(t-h)=0, conditional Gronwall and PSD10 give

 E[n_t(n_t-1)g_ell(y-X_t)|F_(t-h)]
                  <=C(nu_r h)^2 e^(A_h) f_(t-h).

The lower bound in PSD10 then gives, after averaging the incoming
history,

 E[N_J(N_J-1)g_ell(y-X_t)]<=C(nu_r h)^2 p_t(y).      (PSD19)

Finite count moments and bounded f justify the product localizations.
This is the required WEIGHTED factorial-count bound. The ordinary
unweighted identity alone would not suffice for a pointwise conclusion.

On the other hand, summing PSD17 over the actual source event measure
shows that the density of E[N_J 1_decoder-miss 1_(Q in dy)] is at least
c nu_r h p_t(y). Since

 N_J 1_decoder-miss<=1_decoder-miss+N_J(N_J-1),

PSD19 implies that the ordinary decoder-miss density is at least

                [c nu_r h-C(nu_r h)^2]p_t(y).        (PSD20)

Here nu_r h=(lambda |B_1|/4)epsilon ell/r^(1+sigma) is at most a
structural multiple of epsilon. Shrinking epsilon once absorbs the
second term. This proves PSD2.

The source marking may be chosen separately for each r. Its only
role is to prove an inequality about the same original endpoint law.
The all-radius layer cake is therefore legitimate. Integration gives
PSD3--5 exactly as in MSD, now with output mass exponent one. Borel
approximate minimizers over a countable dense set of directions and
centers justify the robust posterior infimum.

## PSD7. All-dimensional relative source-age likelihood at a fixed copy

The same relative focal bound also improves OAL's old real-kernel
restriction. Let a fixed genuine EVEN source have deterministic rate
nu, marks Gamma supported in |w|<=B, and b2=int|w|^2Gamma(dw). Keep
an immutable initial color i. For a true source lag u<=T, centered
Taylor and PSD8 give

 |int g_ell(z-uW)Gamma(dW)-g_ell(z)|
               <=C b2 u^2 ell^(-2)e^(CBu/ell)g_ell(z).

Using PSD10 for both the true source POSTfuture and the ordinary
future with the SAME PREhistory yields

 |p_cohort^i(t,y)-p_t^i(y)|
 <=C[b2 u^2/ell^2+u^(1+sigma)/ell^sigma]
       exp(C[Bu/ell+u^(1+sigma)/ell^sigma]) p_t^i(y). (PSD21)

The colored comparison is legitimate because i is retained in the
common PREhistory; it is not an arbitrary future tag.

For the seeded normalized linear age q_eta, average the true lags
against eta^(-1)e^(-u/eta)du. Since u<=T,

 u^(1+sigma)/ell^sigma <=(T^sigma/ell^sigma)u.

If

 eta C[B/ell+T^sigma/ell^sigma]<=1/2,                 (PSD22)

the exponential is absorbed by half of the age decay. Thus

 |q_eta^i(t,y)-p_t^i(y)|
   <=epsilon_(eta,ell) p_t^i(y),
 epsilon_(eta,ell)=C[b2 eta^2/ell^2
                           +eta^(1+sigma)/ell^sigma], t<=T. (PSD23)

The exact seed has zero discrepancy. This holds in ALL dimensions
and at ALL orders, without any initial velocity moment. The copy
kernel can be the EXACT stable spatial marginal. The constants and
the fixed-copy age restriction PSD22 are explicit. This does not
remove the fine-copy diagonal by itself; BCM/ACT already address
different integrated-current questions.

OAL's algebraic risk-weighted refit conclusions may now be applied
under PSD23 in this wider kernel/order scope. No new information
current identity for an incompatible copy is imported. For the
matched stable copy, the existing CST/EWR identity is the relevant
one and still retains its copy-velocity term and all four faces.

## PSD8. Scope and remaining mathematical gate

The new result is an actual positive-observation posterior statement
for unrestricted even full rows. It supplies all inverse powers of
ordinary clipped-loss dispersion for this heavy observation family,
and a uniform relative source-age likelihood at each fixed copy.
Neither statement is an unobserved transition density or a full-phase
absolute-continuity theorem.

A terminal velocity cap or arbitrary future selection can remove the
rare marked events used in PSD2. Such selections require their own
retained price; MSD's buffered cap theorem remains a valid general
alternative. A finite conditional covariance, when it exists, dominates
the clipped-loss dispersion, but global second moments are not assumed.
The physical velocity in PSD2 is not the copy-regression velocity of
the full EWR current.

Every floor still vanishes as ell->0. The exact-position Borel decoder
has no supplied approximation rate at noisy positions. Thus this does
not exclude a hypothetical unblurred graph, prove actual same-clock
communication, or assign a favorable EWR sign. Those original-law
interfaces remain the substantive target obligations.

## Checked dependencies

- MSD: `alternative_multiscale_source_noisy_decoder_floor.md`,
  9ba5e94d20e64697489b1058f03ea1f9798b6150; independently audited in
  `pairing_audit_multiscale_source_decoder.md`,
  0979b2acb86ef62ef215b87ad118473b1ff12983.
- CST: `alternative_centered_source_age_spatial_current_transfer.md`,
  884c5052649665bcac71244547ff76267aeabbb1, for focal chronology and
  exact stable-copy normalization.
- DNT: `root_all_dimensional_source_tail_necessity.md`,
  b03474f06ad209e237b2ab54cdbfab64bd58df4a, and independent audit
  `alternative_audit_all_dimensional_source_tail_necessity.md`,
  7d1085860b95ff6316ad27584d09d6550811680f. Their Gaussian-subordinator
  dimension-shift argument and the checked primary whole-space stable
  bounds give PSD1 for the isotropic stable density: radial first and
  second derivatives have the extra one and two powers in the tail.
- OAL: `alternative_observed_age_likelihood_and_risk_refits.md`,
  530a226f46ec24772b35c84ff53b5ed40071585d. PSD23 is a new relative
  generator route beyond its old real-kernel moment restriction.
