# The full live response is paid on original Campbell source-age diagonals

Date: 2026-10-29. Author: /root/binary_current.
Status: proved original-law source extension; independent audit requested.
The remaining fresh-cohort coefficient-revelation current is retained
explicitly. This does not propagate the finite birth curvature edge into
a uniform interior-current upper bound and does not resolve the target.

Frozen inputs read completely:

- DJC, binary_full_diagonal_posterior_cross.md,
  bde5624368089bbfe6ccb7cc8af8fc031482a42b;
- EBD, coupling_exponential_bracket_diagonal_response.md,
  de2d30dfb8d0cb24d6e3c2110d5c013fa37af877;
- FSR, binary_first_source_sharp_age_rate.md,
  6fb7eaad472123708ea8e09d8c73de2dd1147381;
- OLU, binary_original_law_spatial_tag_upgrade.md,
  dff516979027fa63cb85d0d789f7e5fd17514f06;
- MRP, ../../sharp_profile_relaxed_martingale_realization_20261027a.md,
  24bf43568433987c8b6f000bae1ca60d227d8b25;
- SFC, ../../standard_unrevealed_future_copy_balance_20261027a.md,
  e408d5a447d86aa2e26fb8b807dcd2c12fbe1967.

## CDR1. The original cohort measure and the exact posterior

Fix the original sharp martingale M_t=U_alpha(t,Z_t), initial bit I,
F=clip_[0,1]U_alpha, and a deterministic terminal physical time T.
Record at most n stopping times S_1,...,S_n from finite original jump
channels, where n is fixed. Retain only births S_j<=S_0<T. The future
after each recorded receiver follows the FULL original process through
T. No selected channel is suppressed, no survival likelihood is used,
and the generally non-even recorded receiving channel is not subtracted
from the even physical generator.

Write beta_j(ds)=P(S_j in ds, S_j<=S_0). Its mass is at most one.
For beta_j-almost every s, disintegrate the original future given
S_j=s and retain I and its original past in the martingale filtration.
Optional sampling proves the shifted martingale and compensator
identities before disintegration, and then for almost every s.
The conditioning is on a past stopping time, not on a future survival
event. A jointly measurable version of these conditional laws can be
chosen on the standard path space.

At age a>=0 let Z^s_a=Z_(s+a), and observe

    O_(j,s,a,h)=Z^s_a+G_h,
    m_(j,s,a,h)(o)=E[F(s+a,Z^s_a) | S_j=s, O=o].

This is the posterior of the LIVE field with the BIRTH CLOCK observed.
It is not the original unconditioned posterior and is not asserted to
decrease under conditioning. The copy is SFC's standard unrevealed
stable copy. The original predictable physical coefficient is retained
under the conditional future law.

All integrals below are with respect to the finite cohort measure

    sum_(j<=n) beta_j(ds) P(d future | S_j=s).

Its total mass is at most n; no lower bound on that mass is needed for
the response estimate.

## CDR2. Prior-free random-bracket bounds survive the birth disintegration

For every conditional prior, DJC2--3 give, with h=T-s-a,

    B_(j,s,a)<=C/h,
    E[B_(j,s,a) | S_j=s]<=C h^(-1+2 alpha kappa/sigma),
    kappa=sigma/[2(d+sigma)].

The second bound uses only the global sharp Holder comparison estimator
for the live field. It needs no pointwise-in-s near-bit error estimate,
initial density, or conditional moment bound. The constants are uniform
in the remaining horizon 0<T-s<=T.

Repeating EBD2 with that remaining horizon proves for all p>=1

    ||A_(j,s)||_p<=C_T p/alpha,
    E[exp(c alpha A_(j,s)) | S_j=s]<=2,               (CDR2.1)

where A_(j,s)=int_0^(T-s) B_(j,s,a)da. The constant is independent of
j,s,p and alpha in its admitted range.

Mark every subsequent ORIGINAL physical jump with an independent copy
sample g of law q_(T-t), using n independent marks if several recorded
cohorts are active. For the j-th cohort start at its RECEIVER S_j and use
the compensated integrand

    1_(S_j<t, S_j<=S_0) sign(Delta_w U_alpha(t,Z_(t-)))
            |Delta_w m_(j,S_j,t-S_j,T-t)(Z_(t-)+g)|.

It is predictable; the observed birth clock is already known after
birth. The original tagged phase law is unchanged by this independent
marking. Its compensated martingale N^j has jumps bounded by one, and
under the conditional future its bracket is A_(j,s). EBD3 therefore
gives, uniformly in the birth clock,

    E[exp(c sqrt(alpha)|N_T^j|) | S_j=s]<=C,
    E[(N_T^j)^2 | S_j=s]<=C/alpha.                   (CDR2.2)

There is no jump-transform contribution at the birth jump itself:
that jump supplies the cohort's initial RECEIVING boundary. All later
jumps, including later occurrences of the recorded channel, remain.

## CDR3. Terminal rare-error pairing on a finite cohort measure

Let chi_T=|F(T,Z_T)-I| and O_T=|M_T-F(T,Z_T)|. Since every original
path contributes at most n births,

    sum_j int beta_j(ds) E[chi_T | S_j=s]<=n E chi_T<=C n alpha,
    sum_j int beta_j(ds) E[O_T^2 | S_j=s]<=C n alpha^2. (CDR3.1)

No uniform conditional near-bit estimate in s has been inferred from
these averaged inequalities.

For clarity, the entropy estimate used here also works on this finite
measure. If its total mass is m<=n and d=int chi_T<=C n alpha, normalize
by m when m>0. CDR2.2 and 0<=chi_T<=1 give

    int chi_T |N_T|
       <=d/[c sqrt(alpha)] log(C m/d)
       <=C_n sqrt(alpha) log(e/alpha).                (CDR3.2)

The zero-mass and zero-d cases are immediate. The bound on the right
uses m<=n and the upper bound on d, not a positive lower bound on d or
on either conditional tag mass. Cauchy--Schwarz with CDR2.2--3.1 pays
the overshoot term by C_n sqrt(alpha).

The true original martingale product, applied after each stopping time,
is exactly

    E[(M_T-I)N_T^j]
      =E int_(S_j)^T 1_(S_j<=S_0) int k_t(w)|Delta_w U_alpha|
           int q_(T-t)(g)|Delta_w m_(j,S_j,t-S_j,T-t)(Z_(t-)+g)|
                                                       dg nu(dw)dt.

The initial term vanishes by conditioning at S_j; I is retained there.
Absolute integrability follows from the original square-integrable M
and the finite aggregate bracket. Its possible continuous martingale
part has zero covariation with these purely discontinuous transforms.

Sum the identities, use CDR3.2 and the overshoot estimate, and replace
|Delta U_alpha| by its smaller clipped increment. The COMPLETE original
source-age diagonal response obeys

    sum_j int beta_j(ds) E[int_0^(T-s) int k_(s+a)(w)
       |Delta_w F(s+a,Z^s_(a-))|
       int q_(T-s-a)(g)|Delta_w m_(j,s,a,T-s-a)(Z^s_(a-)+g)|
                                            dg nu(dw)da | S_j=s]
                     <=C_n sqrt(alpha) log(e/alpha).   (CDR3.3)

This includes every mark, every positive remaining copy horizon, and
all orders 0<sigma<2. It is the full endpoint extension of a Campbell
cross estimate, not a finite copy-horizon rectangle estimate.

## CDR4. Exact fresh-cohort coefficient-current identity

Let E^F_(j,s)(a,h)=int p m_(j,s,a,h)^2 for the conditional prior, and
let T^F_(j,s),res be SFC's residual coefficient current for the original
row minus its fixed additive copy baseline. Under each conditional
future, SFC reads

    (partial_a-partial_h)E^F_(j,s)
         =T^F_(j,s),res+2 C^F_(j,s),K+2 S^F_(j,s).

The clipping BV source costs at most C n alpha after summing births:
the future source variation on any one original path is counted at
most n times. This keeps MRP's continuous predictable BV convention;
no bounded source density is assumed.

For each fixed alpha, DJC6's absolute-integrability bound applies to
each conditional prior uniformly: the covariance part is bounded by
C h^(-1)sqrt(R) and the readout part by C h^(-1)R^kappa, with
R<=C h^(2alpha/sigma). Thus these currents are integrable to the
terminal corner, also after the finite birth measure is integrated.
The terminal corner is E[F(T,Z_T)^2 | S_j=s] for almost every s.

Let D^I_(j,s)(0,h) be the birth posterior variance of I with the SAME
copy and observed birth clock. The recorded receiver error satisfies

    sum_j E[1_(S_j<=S_0)|F(S_j,Z_(S_j))-I|]<=C_n alpha.

For OLU/FSR records this is their capped optional-sampling estimate.
It also follows by applying the original true-martingale stopping
identity separately at these finitely many times and paying the
uniform maximal overshoot. Copy contraction then allows the initial
live squared posterior to be replaced by the initial tag squared
posterior with O(n alpha) error. The same terminal replacement follows
from CDR3.1.

Integrating the directed identity therefore gives

    sum_j int beta_j(ds) int_0^(T-s)
                         T^F_(j,s),res(a,T-s-a) da
       =sum_j int beta_j(ds) D^I_(j,s)(0,T-s)
                        +O_n(sqrt(alpha) log(e/alpha)). (CDR4.1)

Every term uses the SAME original future laws and original coefficients.
The source is the recorded receiver, not a newly realized product-law
process and not a conditional no-further-jump law.

## CDR5. The exact first fresh receiver forces a positive current

Use FSR's first fresh receiving channel, choose S_0<=T/2, and set n=1.
Its birth density r_s lies in [q p_*,q], both normalized conditional
tag masses are at least p_*/2, and its phase beta moments are uniformly
bounded. Its exact birth law is a tagged spatial measure times the
same fixed fresh velocity density r_ell.

Choose a compact phase ball containing a fixed positive part of BOTH
conditional tag masses, uniformly in birth time. For h=T-s in [T/2,T],
the stable copy density has a uniform positive lower bound on compact
differences. Both tagged observation densities consequently have a
common positive lower bound on a fixed observation ball. Thus

    D^I_(1,s)(0,T-s)>=c>0

uniformly for almost every s in [0,S_0]. Since r_s>=q p_*, CDR4.1 yields

    int_0^(S_0) r_s ds int_0^(T-s)
                             T^F_(1,s),res(a,T-s-a)da
                    >=c_0-C sqrt(alpha) log(e/alpha),  (CDR5.1)

with c_0>0 independent of alpha. This isolates an order-one interior
coefficient current emanating from an exact fresh product source, after
the ENTIRE live cross and clipping source have been paid on its diagonal.

FSR already supplied positive triangle and diverging normalized-strip
lower bounds. Those remain valid and are not claimed as new here. The
new payment is CDR3.3's full source-age terminal diagonal response and
its resulting live-field identity CDR4.1. The missing step is still an
upper bound on the actual coefficient current after positive age; the
finite curvature edge at birth alone does not give it.
